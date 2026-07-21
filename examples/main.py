"""
main.py

Ejemplo mínimo de integración de un proyecto con el framework GUI.
Este archivo es lo único que un proyecto nuevo necesita escribir
para arrancar (además de sus propias pantallas y controladores).
"""

from gui import GUIApplication
from .home_screen import HomeScreen


def on_home_button_clicked(payload):
    """Ejemplo de 'controlador' del proyecto escuchando al EventBus."""
    print(f"[Controlador del proyecto] Evento recibido: {payload}")


def main() -> None:
    app = GUIApplication(title="Ejemplo de integración", width=500, height=300)

    app.event_bus.subscribe("home_button_clicked", on_home_button_clicked)

    app.register_screen("home", HomeScreen)
    app.show_screen("home")
    app.run()


if __name__ == "__main__":
    main()
