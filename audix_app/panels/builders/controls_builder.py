"""
Jalok Audix Notes
-----------------

controls_builder.py

Responsabilidades:
- Construir el panel de controles.
- Construir los botones principales de Audix.
- Administrar la distribución de los controles.
- Exponer la API visual de los controles.

Este Builder es responsable únicamente de la
interfaz de los controles inferiores.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

No responde eventos.

Los eventos son conectados por AudixController.

Expone únicamente los widgets utilizados por
AudixPanel y AudixController.
"""

import customtkinter as ctk

from audix_app.ui_theme import (
    palette,
    fonts,
    dimensions
)


class ControlsBuilder:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================

    def __init__(self, panel):

        self.panel = panel


    # ==========================================================
    # CONSTRUCCIÓN
    # ==========================================================

    def build(self):

        self._configure_layout()

        self._create_record_button()

        self._create_pause_button()

        self._create_stop_button()


    # ==========================================================
    # LAYOUT
    # ==========================================================


    def _configure_layout(self):

        """
        Configura la distribución del panel
        de controles.
        """

        self.panel.controls_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.panel.controls_frame.grid_columnconfigure(
            1,
            weight=0
        )

        self.panel.controls_frame.grid_columnconfigure(
            2,
            weight=0
        )

        self.panel.controls_frame.grid_columnconfigure(
            3,
            weight=0
        )

        self.panel.controls_frame.grid_columnconfigure(
            4,
            weight=1
        )


    # ==========================================================
    # BOTONES
    # ==========================================================


    def _create_pause_button(self):

        """
        Crea el botón de pausa.
        """

        self.panel.pause_button = ctk.CTkButton(
            self.panel.controls_frame,
            text="⏸",
            width=dimensions.SECONDARY_BUTTON_SIZE,
            height=dimensions.SECONDARY_BUTTON_SIZE,
            corner_radius=dimensions.SECONDARY_BUTTON_RADIUS,
            fg_color=palette.BUTTON_SECONDARY,
            hover_color=palette.BUTTON_SECONDARY_HOVER,
            text_color=palette.BUTTON_TEXT,
            font=fonts.BUTTON
        )

        self.panel.pause_button.grid(
            row=0,
            column=1,
            padx=dimensions.SPACING_SM,
            pady=dimensions.SPACING_MD
        )


    def _create_record_button(self):

        """
        Crea el botón de grabación.
        """

        self.panel.record_button = ctk.CTkButton(
            self.panel.controls_frame,
            text="🎤",
            width=dimensions.PRIMARY_BUTTON_SIZE,
            height=dimensions.PRIMARY_BUTTON_SIZE,
            corner_radius=dimensions.PRIMARY_BUTTON_RADIUS,
            fg_color=palette.BUTTON_PRIMARY,
            hover_color=palette.BUTTON_PRIMARY_HOVER,
            text_color=palette.BUTTON_TEXT,
            font=fonts.BUTTON
        )

        self.panel.record_button.grid(
            row=0,
            column=2,
            padx=dimensions.SPACING_SM,
            pady=dimensions.SPACING_MD
        )


    def _create_stop_button(self):

        """
        Crea el botón detener.
        """

        self.panel.stop_button = ctk.CTkButton(
            self.panel.controls_frame,
            text="⏹",
            width=dimensions.SECONDARY_BUTTON_SIZE,
            height=dimensions.SECONDARY_BUTTON_SIZE,
            corner_radius=dimensions.SECONDARY_BUTTON_RADIUS,
            fg_color=palette.BUTTON_SECONDARY,
            hover_color=palette.BUTTON_SECONDARY_HOVER,
            text_color=palette.BUTTON_TEXT,
            font=fonts.BUTTON
        )

        self.panel.stop_button.grid(
            row=0,
            column=3,
            padx=dimensions.SPACING_SM,
            pady=dimensions.SPACING_MD
        )


    # ==========================================================
    # API
    # ==========================================================
    

    def set_idle_mode(self):
        """
        Restaura los botones al estado inicial.
        """

        self.panel.record_button.configure(state="normal")
        self.panel.pause_button.configure(state="disabled")
        self.panel.stop_button.configure(state="disabled")


    def set_recording_mode(self):
        """
        Configura los botones durante la grabación.
        """

        self.panel.record_button.configure(state="disabled")
        self.panel.pause_button.configure(state="normal")
        self.panel.stop_button.configure(state="normal")


    def set_pause_mode(self):
        """
        Configura los botones durante una pausa.
        """

        self.panel.record_button.configure(state="disabled")
        self.panel.pause_button.configure(state="normal")
        self.panel.stop_button.configure(state="normal")


    def set_processing_mode(self):
        """
        Configura los botones mientras Whisper procesa.
        """

        self.panel.record_button.configure(state="disabled")
        self.panel.pause_button.configure(state="disabled")
        self.panel.stop_button.configure(state="disabled")

