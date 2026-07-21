"""
Jalok Audix Notes
-----------------

MicListener

Responsabilidades:
- Escuchar el micrófono.
- Capturar audio.
- Generar un archivo temporal WAV.

No realiza transcripciones.
No guarda notas.
No contiene lógica de negocio.
"""

# ==========================================================
# IMPORTACIONES
# ==========================================================

import uuid
import wave

import numpy as np
import sounddevice as sd

from ..config.settings import (
    SAMPLE_RATE,
    AUDIO_CHANNELS,
    AUDIO_DTYPE,
    MIC_DEVICE
)


# ==========================================================
# CLASE
# ==========================================================

class MicListener:

    # ======================================================
    # INICIALIZACIÓN
    # ======================================================


    def __init__(
        self,
        samplerate=SAMPLE_RATE,
        device=MIC_DEVICE
    ):

        self.samplerate = samplerate
        self.device = device

        self.stream = None
        self.frames = []
        self.recording = False
        self.paused = False


    # ======================================================
    # MÉTODOS PÚBLICOS
    # ======================================================

    
    def start(self):

        if self.recording:

            print("⚠ Ya se está grabando.")

            return

        self.frames.clear()

        self.paused = False

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=AUDIO_CHANNELS,
            dtype=AUDIO_DTYPE,
            device=self.device,
            callback=self._audio_callback
        )

        self.stream.start()

        self.recording = True

        print("🔴 Grabando...")


    def pause(self):

        if not self.recording:
            return

        if self.paused:
            return

        self.paused = True

        print("⏸ Grabación pausada.")


    def resume(self):

        if not self.recording:
            return

        if not self.paused:
            return

        self.paused = False

        print("▶ Grabación reanudada.")


    def stop(self):

        if not self.recording:

                print("⚠ No hay ninguna grabación activa.")

                return

        if self.stream is not None:

            self.stream.stop()
            self.stream.close()
            self.stream = None

        self.recording = False
        self.paused = False

        print("⏹ Grabación finalizada.")


    def save(self):

        if not self.frames:

                print("⚠ No hay audio para guardar.")

                return None 

        audio = np.concatenate(self.frames, axis=0)

        audio = audio.astype(np.float32)

        audio = audio / max(
            0.01,
            np.max(np.abs(audio))
        )

        audio = (
            audio * 0.5 * 32767
        ).astype(np.int16)

        filename = f"temp_{uuid.uuid4().hex}.wav"

        with wave.open(filename, "wb") as wav_file:

            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(self.samplerate)
            wav_file.writeframes(audio.tobytes())

        return filename
    
    # ======================================================
    # MÉTODOS PRIVADOS
    # ======================================================

    def _audio_callback(
        self,
        indata,
        frames,
        time,
        status
    ):

        if status:
            print(status)

        if self.paused:
            return

        self.frames.append(indata.copy())


    # ======================================================
    # PROPIEDADES
    # ======================================================


    @property
    def is_recording(self):

        return self.recording


    @property
    def is_paused(self):

        return self.paused


# ==========================================================
# FLUJO DEL MÓDULO
# ==========================================================

"""
                 AudixCore
                     │
             Usuario pulsa G
                     │
                     ▼
          MicListener.start()
                     │
             InputStream abierto
                     │
        Audio recibido continuamente
                     │
             Usuario pulsa G
                     │
                     ▼
          MicListener.stop()
                     │
             InputStream cerrado
                     │
                     ▼
          MicListener.save()
                     │
                     ▼
              temp_audio.wav
                     │
                     ▼
          STTEngine.transcribe()
                     │
                     ▼
              NotesStorage.save()


-------estructura final-------


MicListener
│
├── __init__()
│
├── start()
│      Abre el micrófono
│
├── stop()
│      Cierra el micrófono
│
├── save()
│      Guarda el audio en un WAV
│
└── _audio_callback()
       Recibe bloques de audio
"""