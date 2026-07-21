"""
PopupLayer

Capa encargada de contener todos los componentes
flotantes del framework.

Responsabilidades:
- Contener los componentes flotantes del framework.
- Permanecer por encima del resto de la interfaz.
- Servir como capa visual para elementos superpuestos.

No administra componentes.
No contiene lógica de negocio.
"""

import customtkinter as ctk


class PopupLayer(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self._configure_layer()


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_layer(self):

        self.configure(
            fg_color="transparent"
        )

        self.lift()




# ==========================================================
# FLUJO
# ==========================================================

"""
PopupLayer

↓

Recibe componentes flotantes

↓

Los mantiene sobre la interfaz

↓

Fin

"""