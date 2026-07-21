"""
chunk_manager.py

Responsabilidades
-----------------

- Administrar la creación de chunks.
- Acumular audio.
- Entregar chunks completos.

No conoce Whisper.

No conoce la GUI.

No procesa transcripciones.
"""

from audix_streaming.audio_buffer import AudioBuffer


class ChunkManager:

    CHUNK_DURATION = 5.0      # tamaño de la ventana
    STEP_DURATION = 3.0       # cuánto avanza la ventana

    SAMPLE_RATE = 16000

    CHUNK_SAMPLES = int(
        CHUNK_DURATION * SAMPLE_RATE
    )

    STEP_SAMPLES = int(
        STEP_DURATION * SAMPLE_RATE
    )

    def __init__(self):

        self._buffer = AudioBuffer()


    # ==========================================================
    # API
    # ==========================================================


    def append_audio(self, audio):

        self._buffer.append_audio(audio)


    def has_chunk(self):

        return self._buffer.size() >= self.CHUNK_SAMPLES


    def next_chunk(self):

        if not self.has_chunk():
            return None

        return self._buffer.extract_chunk(
            self.CHUNK_SAMPLES,
            self.STEP_SAMPLES
        )


    def clear(self):

        self._buffer.clear()
