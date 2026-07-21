"""
JeremyGUI
----------

Shell

El Shell es el ensamblador visual del framework.

Responsabilidades:
- Crear los componentes visuales.
- Organizar el layout principal.
- Exponer los componentes a la aplicación.

No contiene lógica de negocio.
"""

import customtkinter as ctk

from gui.components.bars.menu_bar import MenuBar
from gui.components.panels.workbench import Workbench

from gui.components.menu.menus.file_menu import FileMenu
from gui.components.menu.menus.edit_menu import EditMenu
from gui.components.menu.menus.view_menu import ViewMenu
from gui.components.menu.menus.tools_menu import ToolsMenu
from gui.managers.popup_manager import PopupManager


class Shell(ctk.CTkFrame):

    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self._configure_grid()
        self._create_components()
        self._layout_components()

    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_grid(self):

        self.grid_columnconfigure(0, weight=1)

        self.grid_rowconfigure(1, weight=1)

    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_components(self):

        self._menu_bar = MenuBar(self)

        self._workbench = Workbench(self)

        self._file_menu = FileMenu(self)
        self._edit_menu = EditMenu(self)
        self._view_menu = ViewMenu(self)
        self._tools_menu = ToolsMenu(self)

        self._popup_manager = PopupManager()

        self._popup_manager.register(
            "file",
            self._file_menu
        )

        self._popup_manager.register(
            "edit",
            self._edit_menu
        )

        self._popup_manager.register(
            "view",
            self._view_menu
        )

        self._popup_manager.register(
            "tools",
            self._tools_menu
        )
        

        self._menu_bar.file_button.configure(
            command=lambda: self._popup_manager.open(
                "file",
                self.menu_bar.file_button
            )
        )

        self._menu_bar.edit_button.configure(
            command=lambda: self._popup_manager.open(
                "edit",
                self.menu_bar.edit_button
            )
        )

        self._menu_bar.view_button.configure(
            command=lambda: self._popup_manager.open(
                "view",
                self.menu_bar.view_button
            )
        )

        self._menu_bar.tools_button.configure(
            command=lambda: self._popup_manager.open(
                "tools",
                self.menu_bar.tools_button
            )
        )



    # ==========================================================
    # DISTRIBUCIÓN
    # ==========================================================

    def _layout_components(self):

        self._menu_bar.grid(
            row=0,
            column=0,
            sticky="ew"
        )

        self._workbench.grid(
            row=1,
            column=0,
            sticky="nsew"
        )


    # ==========================================================
    # PROPIEDADES
    # ==========================================================
    
    @property
    def menu_bar(self):
        return self._menu_bar


    @property
    def workbench(self):
        return self._workbench


    @property
    def workspace(self):
        return self._workbench.workspace
    

# ==========================================================
# FLUJO
# ==========================================================


"""

Shell
 │
 ├── crea MenuBar
 ├── crea Workbench
 ├── crea Menús
 ├── registra Menús
 └── conecta botones
          │
          ▼
    PopupManager
          │
          ▼
      abre/cierra menús

"""