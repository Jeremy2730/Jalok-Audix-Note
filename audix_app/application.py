"""
AudixApplication

Punto de entrada de la aplicación Jalok Audix Notes.

Responsabilidades:
- Inicializar JeremyGUI.
- Registrar las pantallas propias de Audix.
- Arrancar la aplicación.

No contiene lógica de negocio.
No contiene lógica de interfaz.
No conoce AudixCore.
"""

from gui import GUIApplication

from audix_app.screens.home_screen import HomeScreen


class AudixApplication:

    def __init__(self):

        self.gui = GUIApplication(
            title="Jalok Audix Notes",
            width=720,  # "Aqui se define el tamaño de la ventana"
            height=520
        )

        self.gui.register_screen(
            "home",
            HomeScreen
        )

        self.gui.show_screen("home")


    def run(self):

        self.gui.run()



# ==========================================================
# Flujo
# ==========================================================


"""

main.py
      │
      ▼
AudixApplication
      │
      ▼
GUIApplication
      │
      ▼
Navigator
      │
      ▼
HomeScreen

"""