"""
Jalok Audix Notes
-----------------

Configuración global.

Responsabilidades:
- Centralizar la configuración.
- Evitar valores duplicados.
- Facilitar futuras personalizaciones.
"""

# ==========================================================
# WHISPER
# ==========================================================

WHISPER_MODEL = "small"

WHISPER_COMPUTE_TYPE = "int8"

WHISPER_LANGUAGE = "es"

WHISPER_VAD = True

WHISPER_INITIAL_PROMPT = ""

# ==========================================================
# AUDIO
# ==========================================================

SAMPLE_RATE = 16000

AUDIO_CHANNELS = 1

AUDIO_DTYPE = "int16"

MIC_DEVICE = None


# ==========================================================
# STREAMING
# ==========================================================


STREAM_BLOCKSIZE = 1600

RING_BUFFER_CHUNKS = 50