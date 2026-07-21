"""
fonts.py
---------

Sistema tipográfico oficial de Jalok Audix Notes.

Responsabilidades
-----------------
- Centralizar todas las fuentes de la interfaz.
- Mantener consistencia visual.
- Evitar fuentes repetidas en los Builders.

Reglas
------
- Ningún Builder debe declarar fuentes manualmente.
- Todas las fuentes deben obtenerse desde este módulo.
"""

# ==========================================================
# FAMILIA TIPOGRÁFICA
# ==========================================================

FONT_FAMILY = "Segoe UI"

# ==========================================================
# TÍTULOS
# ==========================================================

TITLE = (FONT_FAMILY, 24, "bold")

SUBTITLE = (FONT_FAMILY, 18, "bold")

SECTION = (FONT_FAMILY, 16, "bold")

# ==========================================================
# TEXTO GENERAL
# ==========================================================

BODY = (FONT_FAMILY, 14)

BODY_BOLD = (FONT_FAMILY, 14, "bold")

SMALL = (FONT_FAMILY, 12)

SMALL_BOLD = (FONT_FAMILY, 12, "bold")

# ==========================================================
# ESTADOS
# ==========================================================

STATUS = (FONT_FAMILY, 13, "bold")

# ==========================================================
# EDITOR
# ==========================================================

EDITOR = (FONT_FAMILY, 14)

EDITOR_BOLD = (FONT_FAMILY, 14, "bold")

# ==========================================================
# TIMELINE
# ==========================================================

TIMER = (FONT_FAMILY, 13, "bold")

# ==========================================================
# BOTONES
# ==========================================================

BUTTON = (FONT_FAMILY, 14, "bold")

BUTTON_SMALL = (FONT_FAMILY, 12, "bold")