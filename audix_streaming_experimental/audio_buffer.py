"""
audioself._audio_buffer.py

Responsabilidades
-----------------

- Almacenar fragmentos de audio.
- Entregar chunks completos.
- Limpiar el buffer.

No conoce Whisper.

No conoce la GUI.

No procesa audio.

Expone únicamente una API de almacenamiento temporal.
"""

import numpy as np

class AudioBuffer:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================


    def __init__(self):

        self._audio_buffer = np.empty(
            (0, 1),
            dtype=np.float32
        )


    # ==========================================================
    # API
    # ==========================================================


    def append_audio(self, audio_block):

        self._audio_buffer = np.concatenate(
            (
                self._audio_buffer,
                audio_block
            ),
            axis=0
        )


    def has_audio(self):

        return len(self._audio_buffer) > 0


    def extract_chunk(self, chunk_samples, step_samples):

        if len(self._audio_buffer) < chunk_samples:
            return None

        chunk = self._audio_buffer[:chunk_samples]

        self._audio_buffer = self._audio_buffer[step_samples:]

        return chunk


    def size(self):

        return len(self._audio_buffer)
    

    def clear(self):

        self._audio_buffer = np.empty(
            (0, 1),
            dtype=np.float32
        )

