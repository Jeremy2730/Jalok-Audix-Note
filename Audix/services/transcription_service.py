"""
transcription_service.py

Responsabilidades
-----------------

- Administrar Whisper.
- Convertir audio en texto.
- Configurar el modelo.

No conoce la GUI.

No conoce NotesStorage.

No administra grabaciones.

Expone únicamente una API de transcripción.
"""

from Audix.transcriber.stt_engine import STTEngine


# ==========================================================
# INICIALIZACIÓN
# ==========================================================


class TranscriptionService:

    def __init__(self):

        self.engine = STTEngine()

    # ------------------------------
    # Archivo completo
    # ------------------------------

    def transcribe(self, audio_file):

        return self.engine.transcribe(audio_file)

    # ------------------------------
    # Chunk
    # ------------------------------

    def transcribe_chunk(self, audio):

        return self.engine.transcribe_array(audio)

