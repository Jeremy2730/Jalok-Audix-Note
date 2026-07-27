"""
dimensions.py
--------------

Sistema oficial de dimensiones de Jalok Audix Notes.

Responsabilidades
-----------------
- Centralizar TODOS los tamaños de la interfaz.
- Centralizar TODOS los radios.
- Centralizar TODOS los márgenes.
- Centralizar TODOS los espaciados.
- Mantener una apariencia consistente.

Reglas
------
✔ Ningún Builder debe utilizar números mágicos.
✔ Todas las dimensiones deben obtenerse desde aquí.
✔ Si se desea cambiar el tamaño de un componente,
  únicamente se modifica este archivo.

Ejemplo
-------
Si se desea aumentar el tamaño de todos los botones
de la Toolbar, solo debe modificarse:

TOOLBAR_BUTTON_SIZE

Todos los Builders se actualizarán automáticamente.
"""

# ==========================================================
# VENTANA
# ==========================================================

# Radio de las esquinas de la ventana principal.
WINDOW_RADIUS = 12


# ==========================================================
# BOTÓN PRINCIPAL
# ==========================================================

# Tamaño del botón principal.
# Ejemplo:
# Botón del micrófono.
PRIMARY_BUTTON_SIZE = 76

# Radio del botón principal.
# Debe ser aproximadamente la mitad del tamaño
# para que sea completamente circular.
PRIMARY_BUTTON_RADIUS = 38


# ==========================================================
# BOTONES SECUNDARIOS
# ==========================================================

# Tamaño de botones secundarios.
# Ejemplo:
# Play
# Pause
# Stop
SECONDARY_BUTTON_SIZE = 54

# Radio de los botones secundarios.
SECONDARY_BUTTON_RADIUS = 16

# Tamaño de botones pequeños.
# Solo utilizar cuando no pertenezcan a la Toolbar.
SMALL_BUTTON = 38


# ==========================================================
# ICONOS
# ==========================================================

# Tamaño estándar de iconos.
ICON_SIZE = 20

# Tamaño de iconos grandes.
# Ejemplo:
# Micrófono
LARGE_ICON = 28


# ==========================================================
# TIMELINE
# ==========================================================

# Altura de la barra de progreso.
TIMELINE_HEIGHT = 18

# Radio de la barra de progreso.
TIMELINE_RADIUS = 8

# Espacio reservado para el reloj.
# Ejemplo:
# 00:00
# 01:25
TIMER_WIDTH = 60

# Espaciado horizontal interno del Timeline.
TIMELINE_PADDING = 12

# Espaciado vertical interno del Timeline.
TIMELINE_VERTICAL_PADDING = 8

# Altura total del panel Timeline.
TIMELINE_FRAME_HEIGHT = 45


# ==========================================================
# EDITOR
# ==========================================================

# Espaciado interno del editor.
EDITOR_PADDING = 12

# Radio del cuadro de texto.
EDITOR_RADIUS = 10

# Grosor del borde del editor.
EDITOR_BORDER_WIDTH = 1


# ==========================================================
# TOOLBAR
# ==========================================================

# Tamaño de botones:
# Copiar
# Guardar
# Limpiar
TOOLBAR_BUTTON_SIZE = 30

# Radio de dichos botones.
TOOLBAR_BUTTON_RADIUS = 8

# Radio del contenedor Toolbar.
TOOLBAR_RADIUS = 8

# Separación del botón flotante
# respecto a la esquina.
OVERLAY_OFFSET = 12

# Separación horizontal utilizada
# junto a Labels.
SPACING_LABEL = 5


# ==========================================================
# ESPACIADOS GENERALES
# ==========================================================

# Muy pequeño.
SPACING_XS = 4

# Pequeño.
SPACING_SM = 8

# Mediano.
SPACING_MD = 12

# Grande.
SPACING_LG = 18

# Muy grande.
SPACING_XL = 24


# ==========================================================
# MÁRGENES GENERALES
# ==========================================================

# Margen estándar.
MARGIN = 12

# Separación entre secciones completas.
SECTION_MARGIN = 18


# ==========================================================
# STATUS
# ==========================================================

# Tamaño del indicador de estado.
# Ejemplo:
# ● Grabando
STATUS_INDICATOR_SIZE = 14

# Radio del indicador.
STATUS_INDICATOR_RADIUS = 7


# ==========================================================
# CONTENEDORES / PANELES
# ==========================================================

# Radio estándar utilizado por
# los paneles principales.
PANEL_RADIUS = 10

# Altura del panel de controles.
CONTROLS_FRAME_HEIGHT = 95

# Altura del Footer.
FOOTER_FRAME_HEIGHT = 45

# ==========================================================
# TARJETAS
# ==========================================================

# Radio estándar para tarjetas
# o componentes tipo Card.
CARD_RADIUS = 12

# Radio genérico para Frames.
FRAME_RADIUS = 12


# ==========================================================
# MÁRGENES ENTRE PANELES
# ==========================================================

# Margen exterior de todos los paneles.
FRAME_MARGIN = 10

# Separación pequeña entre paneles.
FRAME_SPACING_SMALL = 5

# Separación normal entre paneles.
FRAME_SPACING_NORMAL = 10