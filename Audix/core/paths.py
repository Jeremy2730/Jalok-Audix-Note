from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 📦 Datos reales
DATA_DIR = BASE_DIR / "data"
MEMORY_PATH = DATA_DIR / "memory"

# 🗂️ Cache / resultados
CACHE_DIR = BASE_DIR / "cache"
RECALL_CACHE_PATH = CACHE_DIR / "recall"
