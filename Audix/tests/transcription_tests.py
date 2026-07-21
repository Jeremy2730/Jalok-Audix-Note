"""
Jalok Audix Notes
-----------------

TranscriptionTests

Responsabilidades:
- Ejecutar pruebas manuales.
- Comparar frases esperadas y obtenidas.
- Generar reportes de las pruebas.

No captura audio.
No realiza transcripciones.
No modifica Audix.
No altera la configuración.
"""

# ==========================================================
# IMPORTACIONES
# ==========================================================

from pathlib import Path
from datetime import datetime

from .test_phrases import TEST_PHRASES

from ..listener.mic_listener import MicListener
from ..transcriber.stt_engine import STTEngine

import os


# ==========================================================
# CLASE
# ==========================================================

class TranscriptionTests:

    # ======================================================
    # INICIALIZACIÓN
    # ======================================================

    def __init__(self):

        self.listener = MicListener()

        self.stt = STTEngine()

        self.report_path = Path(__file__).parent / "reports"

        self.report_path.mkdir(exist_ok=True)


    # ======================================================
    # MÉTODOS PÚBLICOS
    # ======================================================

    def run(self):

        print("\n==============================")
        print("JALOK AUDIX LABORATORY")
        print("==============================\n")

        for expected in TEST_PHRASES:

            print(f"📄 Frase esperada:\n{expected}")

            input("\nPulsa ENTER y léela en voz alta...")

            self.listener.start()

            input("Pulsa ENTER para finalizar la grabación...")

            self.listener.stop()

            audio_file = self.listener.save()

            if audio_file is None:

                print("\n⚠ No se capturó audio.")

                continue

            result = self.stt.transcribe(audio_file)

            print("\n==============================")
            print("RESULTADO")
            print("==============================")

            print(f"\nEsperado : {expected}")
            print(f"Obtenido : {result}")

            if expected.strip().lower() == result.strip().lower():

                status = "✔ CORRECTO"

            else:

                status = "✘ DIFERENTE"

            print(f"\nEstado: {status}")

            self._save_report(
                expected,
                result,
                status
            )

            if os.path.exists(audio_file):
                os.remove(audio_file)


    # ======================================================
    # MÉTODOS PRIVADOS
    # ======================================================

    def _save_report(
        self,
        expected,
        result,
        status
    ):

        today = datetime.now().strftime("%Y-%m-%d")

        report = self.report_path / f"{today}.txt"

        timestamp = datetime.now().strftime("%H:%M:%S")

        with open(
            report,
            "a",
            encoding="utf-8"
        ) as file:

            file.write("=" * 60 + "\n")
            file.write(f"Hora: {timestamp}\n\n")

            file.write("Esperado:\n")
            file.write(f"{expected}\n\n")

            file.write("Obtenido:\n")
            file.write(f"{result}\n\n")

            file.write(f"Estado: {status}\n")

            file.write("=" * 60 + "\n\n")

            print("📝 Reporte guardado.")