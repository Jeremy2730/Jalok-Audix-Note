"""
JeremyGUI
----------

MenuBar

Responsabilidades:
- Crear los botones principales de la barra de menús.
- Organizarlos horizontalmente.
- Exponerlos para su configuración externa.

No administra eventos.
No crea PopupMenu.
No contiene lógica de negocio.
"""

import customtkinter as ctk

from gui.components.controls.menu_button import MenuButton


class MenuBar(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self._configure_grid()
        self._create_widgets()
        self._layout_widgets()


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_grid(self):

        self.grid_rowconfigure(0, weight=1)

        self.grid_columnconfigure(0, weight=0)   # Archivo
        self.grid_columnconfigure(1, weight=0)   # Editar
        self.grid_columnconfigure(2, weight=0)   # Ver
        self.grid_columnconfigure(3, weight=0)   # Herramientas
        self.grid_columnconfigure(4, weight=1)

    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_widgets(self):

        self._file_button = MenuButton(
            self,
            text="Archivo",
            width=80
        )

        self._edit_button = MenuButton(
            self,
            text="Editar",
            width=80
        )

        self._view_button = MenuButton(
            self,
            text="Ver",
            width=70
        )

        self._tools_button = MenuButton(
            self,
            text="Herramientas",
            width=120
        )


        
    # ==========================================================
    # DISTRIBUCIÓN
    # ==========================================================

    def _layout_widgets(self):

        self._file_button.grid(
            row=0,
            column=0,
            padx=(8, 4),
            pady=4
        )

        self._edit_button.grid(
            row=0,
            column=1,
            padx=4,
            pady=4
        )

        self._view_button.grid(
            row=0,
            column=2,
            padx=4,
            pady=4
        )

        self._tools_button.grid(
            row=0,
            column=3,
            padx=4,
            pady=4
        )

        
    # ==========================================================
    # PROPIEDADES
    # ==========================================================


    @property
    def file_button(self):
        return self._file_button

    @property
    def edit_button(self):
        return self._edit_button
    
    @property
    def view_button(self):
        return self._view_button
    
    @property
    def tools_button(self):
        return self._tools_button


# ==========================================================
# FLUJO
# ==========================================================


"""
MenuBar

↓

Crear botones

↓

Organizarlos

↓

Exponerlos

↓

Fin
"""