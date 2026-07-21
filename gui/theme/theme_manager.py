"""
theme_manager.py

Gestiona la apariencia visual global de la aplicación (modo de
apariencia y paleta de color por defecto de CustomTkinter).

Responsabilidad única: aplicar y mantener el tema activo. No conoce
pantallas, componentes ni lógica de negocio, y puede reemplazarse por
completo (por ejemplo, para soportar otra librería de temas) sin que
el resto del framework se entere.
"""

import customtkinter as ctk


class ThemeManager:
    """Administra el tema visual de la aplicación.

    Ejemplo de uso:
        theme_manager = ThemeManager()
        theme_manager.apply("dark")
    """

    #: Temas de apariencia soportados nativamente por CustomTkinter.
    VALID_APPEARANCE_MODES = ("light", "dark", "system")

    def __init__(self, default_color_theme: str = "blue") -> None:
        """Inicializa el gestor de temas.

        Args:
            default_color_theme: Paleta de color por defecto de
                CustomTkinter ("blue", "green", "dark-blue", o la ruta
                a un archivo .json de tema personalizado).
        """
        self._color_theme = default_color_theme
        self._current_mode = "system"
        ctk.set_default_color_theme(self._color_theme)

    def apply(self, mode: str) -> None:
        """Aplica un modo de apariencia a toda la aplicación.

        Args:
            mode: Uno de "light", "dark" o "system".

        Raises:
            ValueError: Si `mode` no es un valor soportado.
        """
        if mode not in self.VALID_APPEARANCE_MODES:
            raise ValueError(
                f"Modo de apariencia inválido: '{mode}'. "
                f"Debe ser uno de {self.VALID_APPEARANCE_MODES}."
            )
        ctk.set_appearance_mode(mode)
        self._current_mode = mode

    @property
    def current_mode(self) -> str:
        """Devuelve el modo de apariencia actualmente aplicado."""
        return self._current_mode
