"""
Navigator

Administrador de pantallas de JALOK GUI.

Responsabilidades:
- Registrar pantallas.
- Mostrar una pantalla.
- Mantener la referencia de la pantalla activa.

No contiene lógica de negocio.
"""

from typing import Dict, Optional, Type

import customtkinter as ctk

from gui.screens.base_screen import BaseScreen


class Navigator:

    """
    Administrador de pantallas del framework.

    Gestiona el registro y la navegación entre
    las diferentes pantallas de la aplicación.
    """

    def __init__(self, container: ctk.CTkBaseClass, event_bus=None) -> None:

        """
        Inicializa el navegador del framework.
        """

        self._container = container
        self._event_bus = event_bus

        self._create_registry()


    # ==========================================================
    # CREACIÓN
    # ==========================================================


    def _create_registry(self) -> None:

        self._registry: Dict[str, Type[BaseScreen]] = {}

        self._active_screen: Optional[BaseScreen] = None

        self._active_name: Optional[str] = None


    # ==========================================================
    # API PÚBLICA
    # ==========================================================

    def register(
        self,
        name: str,
        screen_class: Type[BaseScreen]
    ) -> None:
        """
        Registra una pantalla disponible para la navegación.

        Args:
            name: Nombre único de la pantalla.
            screen_class: Clase derivada de BaseScreen.
        """

        self._registry[name] = screen_class


    def show(self, name: str) -> None:
        """Oculta la pantalla activa (si existe) y muestra la solicitada.

        Args:
            name: Identificador de la pantalla previamente registrada.

        Raises:
            KeyError: Si `name` no fue registrado con `register()`.
        """
        if name not in self._registry:
            raise KeyError(
                f"La pantalla '{name}' no está registrada en el Navigator."
            )

        if self._active_screen is not None:
            self._active_screen.on_hide()
            self._active_screen.pack_forget()
            self._active_screen.destroy()

        screen_class = self._registry[name]

        screen = screen_class(
            self._container,
            event_bus=self._event_bus
        )
        screen.pack(fill="both", expand=True)
        screen.on_show()

        self._active_screen = screen
        self._active_name = name


    # ==========================================================
    # PROPIEDADES
    # ==========================================================


    @property
    def active_screen(self) -> Optional[BaseScreen]:
        """Pantalla actualmente visible."""
        return self._active_screen
    

    @property
    def active_screen_name(self) -> Optional[str]:
        """Devuelve el nombre de la pantalla actualmente activa, o None."""
        return self._active_name
    

    @property
    def registry(self) -> Dict[str, Type[BaseScreen]]:
        """Pantallas registradas en el navegador."""
        return self._registry


    # ==========================================================
    # ARQUITECTURA
    # ==========================================================


    """
    Cabecera

    Clase

    __init__

    CONFIGURACIÓN (si aplica)

    CREACIÓN

    DISTRIBUCIÓN (si aplica)

    API PÚBLICA

    EVENTOS (si aplica)

    PROPIEDADES

    """