"""
footer_builder.py

Responsabilidades
-----------------

- Construir el panel inferior.
- Mostrar información del motor.
- Mostrar información del modelo.
- Mostrar el idioma activo.
- Mostrar el estado inferior.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

Expone únicamente una API visual utilizada por
AudixFacade.
"""

import customtkinter as ctk


class FooterBuilder:

    def __init__(self, panel):

        self.panel = panel


    def build(self):

        self._configure_layout()

        self._create_model_label()

        self._create_language_label()

        self._create_engine_label()

        self._create_status_label()


    # ==========================================================
    # LAYOUT
    # ==========================================================


    def _configure_layout(self):

        """
        Configura la distribución del Footer.
        """

        self.panel.footer_frame.grid_columnconfigure(
            0,
            weight=0
        )

        self.panel.footer_frame.grid_columnconfigure(
            1,
            weight=0
        )

        self.panel.footer_frame.grid_columnconfigure(
            2,
            weight=0
        )

        self.panel.footer_frame.grid_columnconfigure(
            3,
            weight=1
        )


    # ==========================================================
    # MODELO
    # ==========================================================


    def _create_model_label(self):

        self.panel.model_label = ctk.CTkLabel(
            self.panel.footer_frame,
            text="Modelo: Base"
        )

        self.panel.model_label.grid(
            row=0,
            column=0,
            padx=10,
            pady=5,
            sticky="w"
        )


    # ==========================================================
    # IDIOMA
    # ==========================================================


    def _create_language_label(self):

        self.panel.language_label = ctk.CTkLabel(
            self.panel.footer_frame,
            text="Idioma: Español"
        )

        self.panel.language_label.grid(
            row=0,
            column=1,
            padx=10,
            pady=5
        )


    # ==========================================================
    # MOTOR
    # ==========================================================


    def _create_engine_label(self):

        self.panel.engine_label = ctk.CTkLabel(
            self.panel.footer_frame,
            text="Motor: Whisper"
        )

        self.panel.engine_label.grid(
            row=0,
            column=2,
            padx=10,
            pady=5
        )


    # ==========================================================
    # ESTADO
    # ==========================================================
    

    def _create_status_label(self):

        self.panel.footer_status = ctk.CTkLabel(
            self.panel.footer_frame,
            text="Esperando..."
        )

        self.panel.footer_status.grid(
            row=0,
            column=3,
            padx=10,
            pady=5,
            sticky="e"
        )


    # ==========================================================
    # API
    # ==========================================================


    def set_model(self, text):

        self.panel.model_label.configure(
            text=text
        )


    def set_language(self, text):

        self.panel.language_label.configure(
            text=text
        )


    def set_engine(self, text):

        self.panel.engine_label.configure(
            text=text
        )


    def set_status(self, text):

        self.panel.footer_status.configure(
            text=text
        )


    