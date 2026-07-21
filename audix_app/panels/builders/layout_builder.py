"""
Jalok Audix Notes
-----------------

layout_builder.py

Responsabilidades:
- Construir el layout principal.
- Crear todos los contenedores.
- Configurar el Grid.
- Posicionar los contenedores.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

Expone únicamente los contenedores utilizados
por el resto de Builders.
"""

import customtkinter as ctk


class LayoutBuilder:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================

    def __init__(self, panel):

        self.panel = panel

    # ==========================================================
    # CONSTRUCCIÓN
    # ==========================================================

    def build(self):

        self._configure_grid()

        self._create_frames()

        self._place_frames()

        self._configure_frames()


    # ==========================================================
    # GRID
    # ==========================================================

    def _configure_grid(self):

        """
        Configura el Grid principal del panel.
        """

        self.panel.grid_rowconfigure(0, weight=1)   # Editor
        self.panel.grid_rowconfigure(1, weight=0)   # Timeline
        self.panel.grid_rowconfigure(2, weight=0)   # Controles
        self.panel.grid_rowconfigure(3, weight=0)   # Footer

        self.panel.grid_columnconfigure(
            0,
            weight=1
        )


    # ==========================================================
    # FRAMES
    # ==========================================================

    def _create_frames(self):

        """
        Crea todos los contenedores principales.
        """

        self.panel.transcription_frame = ctk.CTkFrame(
            self.panel
        )

        self.panel.timeline_frame = ctk.CTkFrame(
            self.panel,
            height=45
        )

        self.panel.controls_frame = ctk.CTkFrame(
            self.panel,
            height=70
        )

        self.panel.footer_frame = ctk.CTkFrame(
            self.panel,
            height=30
        )


    # ==========================================================
    # POSICIÓN
    # ==========================================================


    def _place_frames(self):

        """
        Posiciona todos los contenedores del panel.
        """

        self.panel.transcription_frame.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=10,
            pady=5
        )

        self.panel.timeline_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10,
            pady=(0, 5)
        )

        self.panel.controls_frame.grid(
            row=2,
            column=0,
            sticky="ew",
            padx=10,
            pady=(0, 5)
        )

        self.panel.footer_frame.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=10,
            pady=(0, 10)
        )


    # ==========================================================
    # CONFIGURACIÓN
    # ==========================================================

    def _configure_frames(self):

        """
        Configura los contenedores principales.
        """

        self.panel.timeline_frame.grid_propagate(False)

        self.panel.controls_frame.grid_propagate(False)

        self.panel.footer_frame.grid_propagate(False)