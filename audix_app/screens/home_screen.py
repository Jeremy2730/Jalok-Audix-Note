"""
home_screen.py

Pantalla principal de Jalok Audix Notes.

Responsabilidades:
- Construir la pantalla principal de la aplicación.
- Alojar los paneles visuales propios de Audix.
- No contiene lógica de negocio.

En esta primera fase únicamente verifica la integración con JeremyGUI.
"""

import customtkinter as ctk

from gui import BaseScreen
from gui import BaseScreen
from audix_app.panels.audix_panel import AudixPanel


class HomeScreen(BaseScreen):

    """
    Pantalla principal de Audix.

    Responsabilidades
    -----------------
    - Organizar los paneles de la pantalla.
    - No contiene lógica de negocio.
    """

    def build(self):

        panel = AudixPanel(self)

        panel.pack(
            fill="both",
            expand=True
        )