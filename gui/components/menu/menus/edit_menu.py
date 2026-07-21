from gui.components.menu.popup_menu import PopupMenu
from gui.components.menu.menu_item import MenuItem
from gui.components.menu.menu_separator import MenuSeparator


class EditMenu(PopupMenu):

    def __init__(self, master):
        super().__init__(master)

        self.add(MenuItem(self, text="Deshacer"))
        self.add(MenuItem(self, text="Rehacer"))

        self.add(MenuSeparator(self))

        self.add(MenuItem(self, text="Copiar"))
        self.add(MenuItem(self, text="Pegar"))
        self.add(MenuItem(self, text="Cortar"))