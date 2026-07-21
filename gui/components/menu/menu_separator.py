"""
MenuSeparator

Representa un separador visual dentro de un PopupMenu.

Responsabilidades:
- Separar visualmente grupos de opciones.

No contiene lógica de negocio.
"""

import customtkinter as ctk


class MenuSeparator(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(
            master,
            height=1,
            **kwargs
        )

        self._configure_separator()


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_separator(self):

        self.grid_columnconfigure(0, weight=1)


# ==========================================================
# FLUJO
# ==========================================================

"""
MenuSeparator

↓

Separar grupos de opciones

↓

Fin

"""