"""
gui

Framework GUI reutilizable basado en CustomTkinter.

Este paquete es completamente independiente de cualquier proyecto que
lo utilice: no importa ni conoce lógica de negocio. Para integrarlo en
un proyecto nuevo basta con copiar esta carpeta completa y utilizar la
API pública expuesta aquí.

API pública:
    GUIApplication  -> punto de entrada del framework.
    BaseScreen      -> clase base que deben heredar las pantallas del proyecto.

Ningún otro símbolo del framework debe considerarse parte de la API
estable; el resto de las clases (MainWindow, ThemeManager, EventBus,
Navigator) son detalles de implementación internos y pueden cambiar
entre versiones sin previo aviso, siempre que esta fachada se mantenga.
"""

from gui.screens.base_screen import BaseScreen
from gui.core.app import GUIApplication

__all__ = ["GUIApplication", "BaseScreen"]

__version__ = "0.1.0"
