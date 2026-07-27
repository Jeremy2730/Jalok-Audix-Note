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

from collections import deque

import numpy as np
import sounddevice as sd

from ..config.settings import (
    SAMPLE_RATE,
    AUDIO_CHANNELS,
    AUDIO_DTYPE,
    MIC_DEVICE,
    STREAM_BLOCKSIZE,
    RING_BUFFER_CHUNKS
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

        # Stream del micrófono
        self.stream = None

        # Buffer circular que conserva los últimos
        # fragmentos de audio recibidos.
        self.ring_buffer = deque(maxlen=RING_BUFFER_CHUNKS)

        # Buffer de la grabación actual.
        # Aquí se almacenará el audio que realmente
        # se exportará a Whisper.
        self.recording_buffer = []

        # Estado de la sesión
        self.recording = False
        self.paused = False


    # ======================================================
    # MÉTODOS PÚBLICOS
    # ======================================================

    
    def start(self):

        if self.recording:

            print("⚠ Ya se está grabando.")

            return

        # Limpiamos la grabación anterior
        self.recording_buffer.clear()

        # Copiamos los últimos segundos capturados
        # antes de comenzar la nueva grabación.
        self.recording_buffer.extend(self.ring_buffer)

        self.paused = False

        self.stream = sd.InputStream(
            samplerate=self.samplerate,
            channels=AUDIO_CHANNELS,
            dtype=AUDIO_DTYPE,
            device=self.device,
            blocksize=STREAM_BLOCKSIZE,
            callback=self._audio_callback
        )

        self.stream.start()

        self.recording = True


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

        if not self.recording_buffer:

                print("⚠ No hay audio para guardar.")

                return None 

        audio = np.concatenate(
            self.recording_buffer,
            axis=0
        )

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

        chunk = indata.copy()

        # Siempre actualizar el historial
        self.ring_buffer.append(chunk)

        # Si está pausado no grabamos
        if self.paused:
            return

        # Sólo la grabación activa entra aquí
        self.recording_buffer.append(chunk)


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
                Usuario
                   │
                   ▼
           AudixController
                   │
                   ▼
              MicListener
                   │
         ┌─────────┴─────────┐
         │                   │
         ▼                   ▼
   InputStream         Ring Buffer
         │                   │
         └─────────┬─────────┘
                   │
                   ▼
          Recording Buffer
                   │
         ┌─────────┼──────────┐
         │         │          │
         ▼         ▼          ▼
      Pause     Resume      Stop
         │                    │
         ▼                    ▼
     Segmento WAV      Segmento Final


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