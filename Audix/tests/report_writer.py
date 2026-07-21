"""
Jalok Audix Notes
-----------------

ReportWriter

Responsabilidades:
- Crear reportes de pruebas.
- Guardar resultados.
- Registrar observaciones.

No realiza transcripciones.
No captura audio.
No compara resultados.
"""

from datetime import datetime
from pathlib import Path


class ReportWriter:

    def __init__(self):

        self.report_path = Path("tests/reports")
        self.report_path.mkdir(parents=True, exist_ok=True)

    def _today_file(self):

        today = datetime.now().strftime("%Y-%m-%d")
        return self.report_path / f"{today}.txt"

    def save(self, text):

        timestamp = datetime.now().strftime("%H:%M:%S")

        with open(
            self._today_file(),
            "a",
            encoding="utf-8"
        ) as file:

            file.write(f"[{timestamp}] {text}\n")