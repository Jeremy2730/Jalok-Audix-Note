"""
screen_utils.py

Funciones utilitarias puramente técnicas relacionadas con la pantalla
física y el posicionamiento de ventanas.

Responsabilidad única: cálculos geométricos y de resolución de rutas
de recursos. No mantiene estado, no conoce widgets ni pantallas.
"""

import os


def center_window(window, width: int, height: int) -> None:
    """Calcula y aplica la geometría necesaria para centrar una ventana
    en la pantalla del usuario.

    Args:
        window: Instancia de ventana (debe exponer winfo_screenwidth
            y winfo_screenheight, como cualquier widget de Tkinter).
        width: Ancho deseado de la ventana en píxeles.
        height: Alto deseado de la ventana en píxeles.
    """
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = (screen_width - width) // 2
    y = (screen_height - height) // 2

    window.geometry(f"{width}x{height}+{x}+{y}")


def resolve_resource_path(*relative_parts: str) -> str:
    """Construye una ruta absoluta hacia un recurso dentro de la carpeta
    `resources/` del framework, independientemente del directorio desde
    el que se ejecute el proyecto que lo utiliza.

    Args:
        *relative_parts: Segmentos de ruta relativos a `gui/resources/`
            (por ejemplo: "icons", "app.ico").

    Returns:
        Ruta absoluta al recurso solicitado.
    """
    utils_dir = os.path.dirname(os.path.abspath(__file__))
    gui_root = os.path.dirname(utils_dir)
    resources_dir = os.path.join(gui_root, "resources")
    return os.path.join(resources_dir, *relative_parts)
