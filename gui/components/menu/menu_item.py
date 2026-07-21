"""
MenuItem

Representa una opción seleccionable dentro de un PopupMenu.

Responsabilidades:
- Mostrar un texto.
- Ejecutar un callback.
- Exponer una interfaz uniforme.

No contiene lógica de negocio.
"""

import customtkinter as ctk


class MenuItem(ctk.CTkButton):

    def __init__(
        self,
        master,
        text: str,
        command=None,
        **kwargs
    ):
        super().__init__(
            master,
            text=text,
            command=command,
            anchor="w",
            **kwargs
        )

        self._configure_item()


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_item(self):

        self.configure(
            corner_radius=0,
            width=180,
            height=28,
            anchor="w"
        )

# ==========================================================
# FLUJO
# ==========================================================


"""
MenuItem

↓

Mostrar una opción del menú

↓

Ejecutar el callback asociado

↓

Fin
    """