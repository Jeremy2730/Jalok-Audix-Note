"""
base_screen.py

Define el contrato mínimo que toda pantalla debe cumplir para ser
compatible con el Navigator del framework.

Responsabilidad única: establecer una interfaz común. No implementa
ningún widget concreto ni conoce lógica de negocio; las pantallas
reales viven en el proyecto que utiliza el framework y heredan de
esta clase.
"""

from abc import ABC, abstractmethod

import customtkinter as ctk


class BaseScreen(ctk.CTkFrame, ABC):
    """Contrato base para cualquier pantalla mostrada por el Navigator.

    Toda pantalla del proyecto debe heredar de esta clase e implementar
    `build()`. Los métodos `on_show()` y `on_hide()` son opcionales de
    sobreescribir y por defecto no hacen nada.

    Args:
        parent: Contenedor CTk donde se dibuja la pantalla (lo entrega
            el Navigator al instanciarla).
        event_bus: Bus de eventos del framework, para que la pantalla
            pueda comunicarse con el proyecto sin acoplarse a él.
    """

    def __init__(self, parent, event_bus=None, **kwargs) -> None:
        super().__init__(parent, **kwargs)
        self.event_bus = event_bus
        self.build()

    @abstractmethod
    def build(self) -> None:
        """Construye el contenido visual de la pantalla.

        Se invoca una única vez, al instanciar la pantalla. Aquí se
        crean y organizan los widgets internos.
        """
        raise NotImplementedError

    def on_show(self) -> None:
        """Hook invocado cada vez que el Navigator muestra esta pantalla.

        Por defecto no hace nada; las subclases pueden sobreescribirlo
        para, por ejemplo, refrescar datos visuales.
        """
        pass

    def on_hide(self) -> None:
        """Hook invocado cada vez que el Navigator oculta esta pantalla.

        Por defecto no hace nada; las subclases pueden sobreescribirlo
        para, por ejemplo, liberar recursos visuales temporales.
        """
        pass
