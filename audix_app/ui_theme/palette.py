"""
palette.py
----------

Paleta oficial de Jalok Audix Notes.

Responsabilidades
-----------------
- Centralizar todos los colores de la interfaz.
- Definir la identidad visual de Audix.
- Evitar colores HEX dispersos por el proyecto.

Reglas
------
- Ningún Builder debe utilizar códigos HEX directamente.
- Todos los colores deben obtenerse desde este módulo.
- Cualquier cambio visual debe realizarse aquí.

Jerarquía
---------
Background
Surface
Panels
Primary
Estados
Texto
Bordes
Timeline
Editor
"""

# ==========================================================
# FONDOS
# ==========================================================

BACKGROUND = "#0F1117"
SURFACE = "#171A21"
PANEL = "#20242D"

# ==========================================================
# COLOR PRINCIPAL (Jalok)
# ==========================================================

PRIMARY = "#8B5CF6"
PRIMARY_HOVER = "#7C3AED"
PRIMARY_LIGHT = "#A78BFA"

ACCENT = PRIMARY

# ==========================================================
# BOTONES
# ==========================================================

BUTTON_PRIMARY = PRIMARY
BUTTON_PRIMARY_HOVER = PRIMARY_HOVER

BUTTON_SECONDARY = "#232936"
BUTTON_SECONDARY_HOVER = "#30384A"

BUTTON_TEXT = "#FFFFFF"

# ==========================================================
# ESTADOS
# ==========================================================

SUCCESS = "#22C55E"
WARNING = "#F59E0B"
ERROR = "#EF4444"
INFO = "#3B82F6"

# ==========================================================
# TEXTO
# ==========================================================

TEXT_PRIMARY = "#F3F4F6"
TEXT_SECONDARY = "#B6BDC9"
TEXT_DISABLED = "#6B7280"

TEXT = TEXT_PRIMARY

# ==========================================================
# BORDES
# ==========================================================

BORDER = "#323844"
DIVIDER = "#2A303B"

# ==========================================================
# TIMELINE
# ==========================================================

TIMELINE_BACKGROUND = "#2A303B"
TIMELINE_PROGRESS = PRIMARY

# ==========================================================
# EDITOR
# ==========================================================

EDITOR_BACKGROUND = "#171A21"
EDITOR_TEXT = TEXT
EDITOR_CURSOR = PRIMARY

# ==========================================================
# ESTADOS DE AUDIX
# ==========================================================

STATUS_IDLE = SUCCESS
STATUS_RECORDING = ERROR
STATUS_PAUSED = WARNING
STATUS_PROCESSING = INFO