from gui.components.menu.popup_menu import PopupMenu
from gui.components.menu.menu_item import MenuItem
from gui.components.menu.menu_separator import MenuSeparator


class ViewMenu(PopupMenu):

    def __init__(self, master):
        super().__init__(master)

        self.add(MenuItem(self, text="Zoom +"))
        self.add(MenuItem(self, text="Zoom -"))

        self.add(MenuSeparator(self))

        self.add(MenuItem(self, text="Pantalla completa"))