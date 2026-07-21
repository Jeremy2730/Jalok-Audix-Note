"""
JeremyGUI
----------

MenuButton

Control reutilizable para la barra de menús.

Responsabilidades:
- Representar un botón de la barra de menús.
- Notificar cuando el usuario hace clic.
- Centralizar el estilo visual.

No contiene lógica de negocio.
"""

import customtkinter as ctk


class MenuButton(ctk.CTkButton):

    def __init__(self, master, text="", command=None, **kwargs):

        kwargs.setdefault("width", 90)
        kwargs.setdefault("height", 30)

        super().__init__(
            master,
            text=text,
            command=command,
            fg_color="transparent",
            hover_color="#D8D8D8",
            text_color="#202020",
            corner_radius=0,
            anchor="w",
            **kwargs
        )


    # ==========================================================
    # EVENTOS
    # ==========================================================

    def _on_click(self):
        print(f"CLICK: {self.cget('text')}")


# ==========================================================
# FLUJO
# ==========================================================

"""
MenuButton

↓

Usuario hace clic

↓

Ejecuta su callback

↓

Finaliza
"""