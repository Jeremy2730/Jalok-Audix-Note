"""
Jalok Audix Notes
-----------------

STTEngine

Responsabilidades:
- Cargar el modelo Whisper.
- Convertir audio en texto.

No captura audio.
No guarda notas.
No contiene lógica de negocio.
"""


# ==========================================================
# IMPORTACIONES
# ==========================================================


from faster_whisper import WhisperModel
from ..config.settings import (
    WHISPER_MODEL, WHISPER_LANGUAGE, WHISPER_VAD,
    WHISPER_INITIAL_PROMPT, WHISPER_COMPUTE_TYPE
)


# ==========================================================
# CLASE
# ==========================================================


class STTEngine:


    # ======================================================
    # INICIALIZACIÓN
    # ======================================================


    def __init__(
        self,
        model_size=WHISPER_MODEL,
        language=WHISPER_LANGUAGE
    ):

        print("🧠 Cargando modelo Whisper...")

        self.language = language
        self.vad_filter = WHISPER_VAD
        self.initial_prompt = WHISPER_INITIAL_PROMPT

        self._model = WhisperModel(
            model_size,
            compute_type=WHISPER_COMPUTE_TYPE
        )

        print("✅ Whisper listo.")


    # ======================================================
    # TRANSCRIPCIÓN
    # ======================================================
    #
    #Configuración actual
    #
    #- Idioma configurable.
    #- Filtro VAD.
    #- Prompt inicial.
    #
    # Estas opciones buscan mejorar la precisión sin
    # modificar la arquitectura del sistema.
    #
    # ======================================================


    def transcribe(self, audio_path):

        segments, info = self._model.transcribe(
            audio_path,
            language=self.language,
            vad_filter=self.vad_filter,
            initial_prompt=self.initial_prompt
        )

        return self._collect_text(segments)


    # ======================================================
    # ARRAY
    # ======================================================


    def transcribe_array(self, audio):
    
        audio = audio.flatten()

        audio = audio.astype("float32")

        audio /= 32768.0

        segments, info = self._model.transcribe(
            audio,
            language=self.language,
            vad_filter=self.vad_filter,
            initial_prompt=self.initial_prompt
        )

        return self._collect_text(segments)


    # ======================================================
    # PRIVADO
    # ======================================================


    def _collect_text(self, segments):

        return " ".join(
            segment.text.strip()
            for segment in segments
        )


# ==========================================================
# FLUJO DEL MÓDULO
# ==========================================================

"""
Controller
      │
      ▼
AudixCore
      │
      ├──────────────┐
      ▼              ▼
RecorderService   NotesService
      │
      ▼
ChunkManager
      │
      ▼
TranscriptionService
      │
      ▼
STTEngine
      │
      ▼
Whisper
"""