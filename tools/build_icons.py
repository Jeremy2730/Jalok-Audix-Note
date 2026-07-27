"""
Jalok Audix Notes
-----------------

build_icons.py

Responsabilidades
-----------------
- Convertir automáticamente SVG a PNG.
- Crear la carpeta icons_png.
- Mantener sincronizados los iconos.
- Preparar los recursos para la interfaz.

No conoce AudixCore.

No conoce Builders.

No conoce Controllers.

Es una herramienta de desarrollo.

python tools/build_icons.py        -----------ejecutar
"""

from pathlib import Path

import cairosvg

class IconBuilder:

    ROOT = Path(__file__).parent.parent

    SVG_FOLDER = ROOT / "audix_app" / "resources" / "icons"

    PNG_FOLDER = ROOT / "audix_app" / "resources" / "icons_png"


    def __init__(self):

        self.PNG_FOLDER.mkdir(
            parents=True,
            exist_ok=True
        )


    # ==========================================================
    # CONVERSIÓN
    # ==========================================================

    def convert_icon(self, svg_file):

        png_file = self.PNG_FOLDER / f"{svg_file.stem}.png"

        if png_file.exists():

            if png_file.stat().st_mtime >= svg_file.stat().st_mtime:

                print(f"⏭ {svg_file.name}")
                return False

        cairosvg.svg2png(
            url=str(svg_file),
            write_to=str(png_file)
        )

        print(f"✔ {svg_file.name}")
        return True


    # ==========================================================
    # BUILD
    # ==========================================================

    def build(self):

        print()
        print("==============================")
        print(" Jalok Icon Builder")
        print("==============================")
        print()

        icons = sorted(self.SVG_FOLDER.glob("*.svg"))

        if not icons:
            print("No se encontraron iconos SVG.")
            return

        converted = 0
        skipped = 0

        for svg in icons:

            if self.convert_icon(svg):
                converted += 1
            else:
                skipped += 1

        print()
        print("==============================")
        print(f"Convertidos : {converted}")
        print(f"Omitidos    : {skipped}")
        print("==============================")
        print()
        print("Conversión finalizada.")


if __name__ == "__main__":

    IconBuilder().build()