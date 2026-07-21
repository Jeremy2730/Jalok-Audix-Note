"""
JeremyGUI
----------

FileMenu

Menú Archivo del framework.

Responsabilidades:
- Construir el PopupMenu de Archivo.
- Crear sus MenuItem.
- Exponer un PopupMenu completamente configurado.

No contiene lógica de negocio.
"""

from gui.components.menu.popup_menu import PopupMenu
from gui.components.menu.menu_item import MenuItem
from gui.components.menu.menu_separator import MenuSeparator


class FileMenu(PopupMenu):

    def __init__(self, master):

        super().__init__(master)

        self._create_items()


    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_items(self):

        self.add(MenuItem(self, text="Nuevo"))

        self.add(MenuItem(self, text="Abrir"))

        self.add(MenuItem(self, text="Guardar"))

        self.add(MenuItem(self, text="Guardar como..."))

        self.add(MenuSeparator(self))

        self.add(MenuItem(self, text="Salir"))