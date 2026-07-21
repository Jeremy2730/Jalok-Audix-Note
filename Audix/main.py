"""
Jalok Audix Notes
-----------------

Punto de entrada de la aplicación.

Responsabilidades:
- Crear la aplicación.
- Iniciar el flujo principal.

No contiene lógica de negocio.
"""

# ==========================================================
# IMPORTACIONES
# ==========================================================

from audix_app.application import AudixApplication


# ==========================================================
# FUNCIÓN PRINCIPAL
# ==========================================================


def main():
    app = AudixApplication()
    app.run()


# ==========================================================
# PUNTO DE ENTRADA
# ==========================================================

if __name__ == "__main__":
    main()