"""
app.py

Fachada principal de GUIApplication.

Coordina la inicialización de los subsistemas del framework
(ventana, temas, eventos y navegación) y expone una API pública
simple para las aplicaciones que utilizan GUIApplication.

No contiene lógica visual ni lógica de negocio.
"""

from typing import Optional, Type

from gui.screens.base_screen import BaseScreen
from gui.core.window import MainWindow
from gui.events.event_bus import EventBus
from gui.navigation.navigator import Navigator
from gui.theme.theme_manager import ThemeManager


class GUIApplication:
    """
    Fachada principal de GUIApplication.

    Es el único objeto que una aplicación necesita
    instanciar para utilizar el framework.

    Internamente coordina la creación y conexión
    de los principales subsistemas del framework,
    manteniendo una API pública simple y estable.
    """

    def __init__(
        self,
        title: str,
        width: int,
        height: int,
        icon_path: Optional[str] = None,
        theme_mode: str = "system",
        color_theme: str = "blue",
    ) -> None:
    
        """Inicializa todos los subsistemas del framework.

        Args:
            title: Título de la ventana principal.
            width: Ancho inicial de la ventana.
            height: Alto inicial de la ventana.
            icon_path: Ruta a un icono .ico (opcional).
            theme_mode: Modo de apariencia inicial ("light", "dark", "system").
            color_theme: Paleta de color de CustomTkinter.
        """

        self._create_event_bus()

        self._create_theme_manager(
            theme_mode,
            color_theme
        )

        self._initialize_window(
            title,
            width,
            height,
            icon_path
        )

        self._create_navigator() 


    # ==========================================================
    # CREACIÓN
    # ==========================================================


    def _create_event_bus(self) -> None:

        self._event_bus = EventBus()


    def _create_theme_manager(
        self,
        theme_mode: str,
        color_theme: str,
    ) -> None:

        self._theme_manager = ThemeManager(
            default_color_theme=color_theme
        )

        self._theme_manager.apply(theme_mode)


    def _initialize_window(
        self,
        title: str,
        width: int,
        height: int,
        icon_path: Optional[str],
    ) -> None:

        self._window = MainWindow(
            title=title,
            width=width,
            height=height,
            icon_path=icon_path
        )

        self._window.set_on_close(
            self._on_close
        )


    def _create_navigator(self) -> None:

        self._navigator = Navigator(
            container=self._window.workspace,
            event_bus=self._event_bus
        )


    # ==========================================================
    # API PÚBLICA
    # ==========================================================


    def register_screen(self, name: str, screen_class: Type[BaseScreen]) -> None:
        """Registra una pantalla del proyecto en el framework.

        Args:
            name: Nombre único de la pantalla.
            screen_class: Clase derivada de BaseScreen. 
        """

        self._navigator.register(name, screen_class)


    def show_screen(self, name: str) -> None:
        """Muestra una pantalla previamente registrada.

        Args:
            name: Identificador de la pantalla a mostrar.
        """
        self._navigator.show(name)


    def run(self) -> None:
        """Inicia el bucle principal de la aplicación.

        Debe llamarse una única vez, después de registrar y mostrar
        al menos una pantalla.
        """
        self._window.mainloop()


    # ==========================================================
    # EVENTOS
    # ==========================================================

    def _on_close(self) -> None:
        """Callback interno invocado al cerrar la ventana desde el SO.

        Publica un evento estándar del framework antes de cerrar, para
        que el proyecto pueda reaccionar (por ejemplo, guardando datos)
        sin que JalokApp conozca qué debe hacer.
        """
        self._event_bus.publish("app_closing", None)
        self._window.close()


    # ==========================================================
    # PROPIEDADES
    # ==========================================================    


    @property
    def window(self) -> MainWindow:
        """Ventana principal del framework."""
        return self._window
    

    @property
    def shell(self):
        """Shell principal del framework."""
        return self._window.shell
    

    @property
    def navigator(self) -> Navigator:
        """Administrador de pantallas del framework."""
        return self._navigator
    

    @property
    def theme_manager(self) -> ThemeManager:
        """Administrador de temas."""
        return self._theme_manager
    

    @property
    def event_bus(self) -> EventBus:
        """Bus de eventos del framework, punto único de comunicación
        entre la GUI y la lógica del proyecto."""
        return self._event_bus


    @property
    def workspace(self):
        """Área principal donde se renderizan las pantallas."""
        return self._window.shell.workspace
    

    # ==========================================================
    # columna vertebral del framework
    # ==========================================================   

    """
    JalokApp
        │
        ▼
    MainWindow
        │
        ▼
        Shell
        │
        ├───────────────┐
        ▼               ▼
    MenuBar         Workbench
                        │
                    Navigator
                        │
                    BaseScreen

    """