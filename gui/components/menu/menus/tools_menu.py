from gui.components.menu.popup_menu import PopupMenu
from gui.components.menu.menu_item import MenuItem


class ToolsMenu(PopupMenu):

    def __init__(self, master):
        super().__init__(master)

        self.add(MenuItem(self, text="Opciones"))
        self.add(MenuItem(self, text="Preferencias"))