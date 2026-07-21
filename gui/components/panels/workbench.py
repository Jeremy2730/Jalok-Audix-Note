"""
JeremyGUI
----------

Workbench

Representa el área central de trabajo de la aplicación.

Responsabilidades:
- Proporcionar el espacio donde se renderiza el contenido principal.
- Servir como contenedor para las pantallas administradas por el Navigator.

No contiene lógica de negocio.
No conoce otros componentes del framework.
"""

import customtkinter as ctk


class Workbench(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self._configure_grid()
        self._create_workspace()

    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_grid(self):

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_workspace(self):

        ctk.CTkLabel(
            self,
            text="Workbench"
        ).place(relx=0.5, rely=0.5, anchor="center")

    # ==========================================================
    # PROPIEDADES
    # ==========================================================
    
    @property
    def workspace(self):
        return self
    
