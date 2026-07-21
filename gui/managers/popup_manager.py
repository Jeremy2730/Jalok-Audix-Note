"""
PopupManager

Administrador de todos los PopupMenu del framework.

Responsabilidades:
- Registrar PopupMenu.
- Administrar los PopupMenu registrados.
- Controlar el PopupMenu activo.
- Coordinar la apertura y cierre de PopupMenu.

No contiene componentes visuales.
"""


class PopupManager:

    def __init__(self):

        self._popups = {}

        self._active_popup = None

    # ==========================================================
    # API PÚBLICA
    # ==========================================================

    def register(self, name: str, popup):

        """
        Registra un PopupMenu.
        """

        self._popups[name] = popup


    def get(self, name: str):

        """
        Devuelve un PopupMenu registrado.
        """

        return self._popups.get(name)


    def open(self, name, button):

        popup = self.get(name)

        if popup is None:
            return

        if self._active_popup == popup:
            self.hide()
            return

        self.hide()

        x = button.winfo_x()
        y = button.winfo_y() + button.winfo_height()

        popup.show(x, y)

        self._active_popup = popup


    def hide(self):

        if self._active_popup is None:
            return

        self._active_popup.hide()

        self._active_popup = None


    # ==========================================================
    # PROPIEDADES
    # ==========================================================

    @property
    def popups(self):

        return self._popups


    @property
    def active_popup(self):

        return self._active_popup


# ==========================================================
# FLUJO
# ==========================================================


"""
Usuario

↓

MenuButton

↓

PopupManager

↓

¿Hay uno abierto?

↓

Sí

↓

Cerrar

↓

Buscar el solicitado

↓

Abrir

"""