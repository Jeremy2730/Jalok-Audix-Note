"""
Jalok Audix Notes
-----------------

AudixDoctor

Responsabilidades:
- Verificar el entorno.
- Revisar dependencias.
- Diagnosticar la configuración.
- Mostrar el estado del sistema.

No graba audio.
No realiza transcripciones.
No modifica archivos.
No instala dependencias.
"""

# ==========================================================
# IMPORTACIONES
# ==========================================================

import platform
import importlib.util

import sounddevice as sd
import time

from pathlib import Path
from ..config.settings import (
    WHISPER_MODEL,
    WHISPER_LANGUAGE,
    SAMPLE_RATE,
    AUDIO_CHANNELS
)


# ==========================================================
# CONFIGURACIÓN
# ==========================================================

DEBUG = False


# ==========================================================
# CLASE
# ==========================================================

class AudixDoctor:

    # ======================================================
    # INICIALIZACIÓN
    # ======================================================

    def __init__(self):

        self.results = []

    # ======================================================
    # MÉTODOS PÚBLICOS
    # ======================================================


    def run(self):

        print("\n==============================")
        print("JALOK AUDIX DOCTOR")
        print("==============================")

        tests = [

            ("Python", self._check_python),
            ("Dependencias", self._check_dependencies),
            ("Micrófono", self._check_microphone),
            ("Storage", self._check_storage),
            ("Settings", self._check_settings),
            ("Escritura", self._check_write_permissions)

        ]

        total_start = time.perf_counter()

        for name, test in tests:

            start = time.perf_counter()

            test()

            end = time.perf_counter()

            if DEBUG:

                print(f"{name:<15}: {end-start:.3f} s")

        self._print_report()

        if DEBUG:

            total = time.perf_counter() - total_start

            print(f"\nTiempo total: {total:.3f} s")

    # ======================================================
    # MÉTODOS PRIVADOS
    # ======================================================

    def _check_python(self):

        version = platform.python_version()

        self.results.append(
            ("Python", True, version)
        )


    def _check_dependencies(self):

        packages = [
            "numpy",
            "sounddevice",
            "faster_whisper"
        ]

        for package in packages:

            if importlib.util.find_spec(package):

                self.results.append(
                    (package, True, "Instalado")
                )

            else:

                self.results.append(
                    (package, False, "No instalado")
                )



    def _check_microphone(self):

        try:

            devices = sd.query_devices()

            inputs = [
                device
                for device in devices
                if device["max_input_channels"] > 0
            ]

            if inputs:

                self.results.append(
                    ("Micrófono", True, f"{len(inputs)} dispositivo(s)")
                )

            else:

                self.results.append(
                    ("Micrófono", False, "No encontrado")
                )

        except Exception as error:

            self.results.append(
                ("Micrófono", False, str(error))
            )



    def _check_storage(self):

        folders = [
            "notes",
            "tests/reports"
        ]

        for folder in folders:

            path = Path(folder)

            path.mkdir(
                parents=True,
                exist_ok=True
            )

            self.results.append(
                (
                    folder,
                    True,
                    "Disponible"
                )
            )


    
    def _check_settings(self):

        self.results.append(
            ("Modelo Whisper", True, WHISPER_MODEL)
        )

        self.results.append(
            ("Idioma", True, WHISPER_LANGUAGE)
        )

        self.results.append(
            ("Sample Rate", True, str(SAMPLE_RATE))
        )

        self.results.append(
            ("Canales", True, str(AUDIO_CHANNELS))
        )



    def _print_report(self):

        print()

        for name, status, message in self.results:

            icon = "✔" if status else "✘"

            print(f"{icon} {name:<22} {message}")

        print("\nDiagnóstico finalizado.\n")



    def _check_write_permissions(self):

        try:

            test = Path("notes") / "__doctor_test__.tmp"

            test.write_text(
                "ok",
                encoding="utf-8"
            )

            test.unlink()

            self.results.append(
                (
                    "Escritura",
                    True,
                    "Correcta"
                )
            )

        except Exception as error:

            self.results.append(
                (
                    "Escritura",
                    False,
                    str(error)
                )
            )


if __name__ == "__main__":

    doctor = AudixDoctor()

    doctor.run()



"""
----flujo de trabajo-----


                    Audix Doctor
                    │
                    ▼
            Revisar Python
                    │
                    ▼
        Revisar dependencias
                    │
                    ▼
        Revisar configuración
                    │
                    ▼
        Revisar micrófono
                    │
                    ▼
        Revisar directorios
                    │
                    ▼
        Revisar escritura
                    │
                    ▼
        Mostrar reporte


-----arquitectura----

AudixDoctor
│
├── run()
│
├── _check_python()
│
├── _check_dependencies()
│
├── _check_microphone()
│
├── _check_storage()
│
├── _check_settings()
│
├── _check_write_permissions()
│
└── _print_report()


python -m Audix.doctor.audix_doctor   ----- ejecutar

    """