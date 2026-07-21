"""
Jalok Audix Notes
-----------------

status_builder.py

Responsabilidades:
- Construir el panel de estado.
- Mostrar el estado actual de Audix.
- Administrar el indicador visual.
- Administrar los modos de la interfaz.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

Expone únicamente una API visual utilizada por
AudixPanel.
"""

import customtkinter as ctk
from audix_app.ui_theme import (
    palette,
    fonts,
    dimensions
)


class StatusBuilder:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================

    def __init__(self, panel):

        """
        Args:
            panel:
                Instancia de AudixPanel.
        """

        self.panel = panel


    # ==========================================================
    # CONSTRUCCIÓN
    # ==========================================================

    def build(self):

        """
        Construye completamente el panel de estado.
        """

        self._configure_layout()

        self._create_indicator()

        self._create_label()


    # ==========================================================
    # LAYOUT
    # ==========================================================


    def _configure_layout(self):

        self.panel.status_frame.grid_columnconfigure(
            1,
            weight=1
        )

        self.panel.status_frame.grid_rowconfigure(
            0,
            weight=1
        )


    def _create_indicator(self):

        self.panel.status_indicator = ctk.CTkFrame(
            self.panel.status_frame,
            width=dimensions.STATUS_INDICATOR_SIZE,
            height=dimensions.STATUS_INDICATOR_SIZE,
            corner_radius=dimensions.STATUS_INDICATOR_RADIUS,
            fg_color=palette.STATUS_IDLE
        )

        self.panel.status_indicator.grid(
            row=0,
            column=0,
            padx=(
                dimensions.SPACING_LG,
                dimensions.SPACING_SM
            ),
            pady=dimensions.SPACING_SM
        )

        self.panel.status_indicator.grid_propagate(False)

    
    def _create_label(self):

        """Crea la etiqueta del estado."""

        self.panel.status_label = ctk.CTkLabel(
            self.panel.status_frame,
            text="Estado: Listo",
            anchor="w",
            font=fonts.STATUS,
            text_color=palette.STATUS_IDLE
        )

        self.panel.status_label.grid(
            row=0,
            column=1,
            sticky="w",
            pady=dimensions.SPACING_SM
        )


    # ==========================================================
    # API ESTADO
    # ==========================================================
    

    def set_status(self, text, color):

        self.panel.status_label.configure(
            text=text,
            text_color=color
        )

        self.panel.status_indicator.configure(
            fg_color=color
        )


    def show_notification(self, text, color):

        self.set_status(text, color)

        self.panel.after(
            self.panel.NOTIFICATION_TIME,
            self._restore_ready_status
        )
    

    def _restore_ready_status(self):

        """
        Restaura únicamente el estado visual.
        """

        self.set_status(
            "Estado: Listo",
            palette.STATUS_IDLE
        )
        