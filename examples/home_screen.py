"""
home_screen.py

Pantalla de ejemplo perteneciente a un proyecto que CONSUME el
framework. Vive fuera de la carpeta gui/ y hereda BaseScreen para
ser compatible con el Navigator.
"""

import customtkinter as ctk

from gui import BaseScreen


class HomeScreen(BaseScreen):
    """Pantalla de bienvenida de ejemplo."""

    def build(self) -> None:
        label = ctk.CTkLabel(self, text="Hola desde HomeScreen")
        label.pack(pady=40)

        button = ctk.CTkButton(
            self, text="Publicar evento", command=self._on_button_click
        )
        button.pack(pady=10)

    def _on_button_click(self) -> None:
        if self.event_bus:
            self.event_bus.publish("home_button_clicked", {"origen": "HomeScreen"})

    def on_show(self) -> None:
        print("HomeScreen visible")

    def on_hide(self) -> None:
        print("HomeScreen oculta")
