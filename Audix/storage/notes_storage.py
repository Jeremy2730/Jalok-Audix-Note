"""
Jalok Audix Notes
-----------------

NotesStorage

Responsabilidades:
- Crear el directorio de notas.
- Guardar transcripciones.
- Organizar las notas por fecha.

No procesa audio.
No realiza transcripciones.
No contiene lógica de negocio.
"""

# ==========================================================
# IMPORTACIONES
# ==========================================================

from datetime import datetime
from pathlib import Path


# ==========================================================
# CLASE
# ==========================================================

class NotesStorage:

    # ======================================================
    # INICIALIZACIÓN
    # ======================================================

    def __init__(self):

        self.notes_path = Path("notes")
        self.notes_path.mkdir(exist_ok=True)

    # ======================================================
    # MÉTODOS PRIVADOS
    # ======================================================

    def _today_file(self):

        today = datetime.now().strftime("%Y-%m-%d")
        return self.notes_path / f"{today}.txt"

    # ======================================================
    # MÉTODOS PÚBLICOS
    # ======================================================

    def save(self, text):

        file_path = self._today_file()

        timestamp = datetime.now().strftime("%H:%M:%S")

        try:

            with open(file_path, "a", encoding="utf-8") as file:

                file.write(f"[{timestamp}] {text}\n")

            print("✔ Nota guardada.")

        except Exception as error:

            print("❌ Error al guardar la nota.")
            print(error)
