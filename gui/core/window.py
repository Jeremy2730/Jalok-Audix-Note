"""
window.py

Encapsula por completo la ventana raíz de CustomTkinter (ctk.CTk).

Responsabilidad única: crear y configurar la ventana física (título,
tamaño, icono, comportamiento de cierre). Ningún otro módulo del
framework debe instanciar o manipular ctk.CTk directamente; si en el
futuro se reemplaza CustomTkinter por otra librería, este es el único
archivo que debería cambiar.
"""

from typing import Callable, Optional
import customtkinter as ctk
from gui.core.shell import Shell
from gui.utils.screen_utils import center_window


class MainWindow:
    """Wrapper sobre la ventana raíz de CustomTkinter.

    Ejemplo de uso:
        window = MainWindow(title="Mi App", width=900, height=600)
        window.set_on_close(mi_callback_de_cierre)
        window.mainloop()
    """

    def __init__(
        self,
        title: str,
        width: int,
        height: int,
        icon_path: Optional[str] = None,
        resizable: bool = True,
    ) -> None:
        
        """Crea y configura la ventana raíz.

        Args:
            title: Texto mostrado en la barra de título.
            width: Ancho inicial de la ventana en píxeles.
            height: Alto inicial de la ventana en píxeles.
            icon_path: Ruta a un archivo .ico para la ventana (opcional).
            resizable: Si la ventana puede redimensionarse.
        """

        self._root = ctk.CTk()

        self._configure_window(
            title,
            width,
            height,
            icon_path,
            resizable,
        )

        self._create_shell()

        self._layout_shell()


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_window(
        self,
        title: str,
        width: int,
        height: int,
        icon_path: Optional[str],
        resizable: bool,
    ) -> None:

        self._root.title(title)

        center_window(
            self._root,
            width,
            height
        )

        self._root.resizable(
            resizable,
            resizable
        )

        # Color de fondo de la ventana principal
        self._root.configure(
            fg_color="#171A20"
        )

        if icon_path:
            try:
                self._root.iconbitmap(icon_path)
            except Exception:
                # Un icono inválido o no soportado por el SO no debe
                # impedir que la aplicación arranque.
                pass


    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_shell(self):

        self._shell = Shell(self._root)


    # ==========================================================
    # DISTRIBUCIÓN
    # ==========================================================

    def _layout_shell(self):

        self._shell.pack(
            fill="both",
            expand=True
        )

    # ==========================================================
    # API PÚBLICA
    # ==========================================================

    def set_on_close(self, callback: Callable[[], None]) -> None:
        """Define qué función se ejecuta al intentar cerrar la ventana.

        Args:
            callback: Función sin argumentos invocada al cerrar.
        """
        self._root.protocol("WM_DELETE_WINDOW", callback)


    def mainloop(self) -> None:
        """Inicia el bucle principal de eventos de la ventana."""
        self._root.mainloop()


    def close(self) -> None:
        """Destruye la ventana y finaliza el bucle principal."""
        self._root.destroy()

    # ==========================================================
    # PROPIEDADES
    # ==========================================================

    @property
    def shell(self) -> Shell:
        return self._shell
    
    @property
    def root(self) -> ctk.CTk:
        """Expone la instancia raíz de CTk para los módulos internos del
        framework que la necesiten directamente (por ejemplo Navigator).

        No debe ser utilizada por el proyecto que consume el framework.
        """
        return self._root
    
    @property
    def workspace(self):
        """
        Área principal de trabajo de la aplicación.

        Actúa como fachada para evitar que las capas superiores
        conozcan la estructura interna Shell → Workbench.
        """
        return self._shell.workspace
