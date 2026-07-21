import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel
import tempfile
import scipy.io.wavfile as wav

SAMPLE_RATE = 16000
DURATION = 4
DEVICE_ID = 1
MODEL_SIZE = "small"

print("🟢 Audix escuchando... habla ahora")

audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    device=DEVICE_ID
)
sd.wait()

print("✅ Audio capturado")

# 🔧 Normalizar audio
audio = audio.astype(np.float32)
audio = audio / max(0.01, np.max(np.abs(audio)))
audio = (audio * 0.5 * 32767).astype(np.int16)


print("🔊 Nivel máximo:", np.max(np.abs(audio)))

with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
    wav.write(f.name, SAMPLE_RATE, audio)
    audio_path = f.name

print("🧠 Transcribiendo...")

model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
segments, info = model.transcribe(
    audio_path,
    language="es",
    vad_filter=True,
    initial_prompt="El asistente se llama Audix."
)



print("📄 Texto detectado:")
for segment in segments:
    print("➡️", segment.text)
