"""
Jalok Audix Notes
-----------------

editor_builder.py

Responsabilidades:
- Construir el editor de transcripción.
- Construir la Toolbar del editor.
- Administrar el TextBox.
- Administrar el Overlay del editor.
- Exponer la API del editor.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

Expone únicamente una API visual utilizada por
AudixPanel.
"""

import customtkinter as ctk


class EditorBuilder:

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

        self._build_toolbar()

        self._create_copy_button()

        self._create_save_button()

        self._create_textbox()

        self._create_overlay()

        self._create_clear_button()


    # ==========================================================
    # LAYOUT
    # ==========================================================


    def _configure_layout(self):

        """
        Configura la distribución del editor.
        """

        self.panel.transcription_frame.grid_rowconfigure(
            1,
            weight=1
        )

        self.panel.transcription_frame.grid_columnconfigure(
            0,
            weight=1
        )

    
    # ==========================================================
    # TOOLBAR
    # ==========================================================


    def _build_toolbar(self):
    
        """
        Construye la barra superior del editor.
        """

        self.panel.editor_toolbar = ctk.CTkFrame(
            self.panel.transcription_frame,
            height=42,
            fg_color="transparent"
        )

        self.panel.editor_toolbar.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=10,
            pady=(10, 5)
        )

        self.panel.editor_toolbar.grid_columnconfigure(
            0,
            weight=1
        )

        self.panel.status_label = ctk.CTkLabel(
            self.panel.editor_toolbar,
            text="Estado: Listo",
            anchor="w",
            font=("Segoe UI", 13),
        )

        self.panel.status_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=(5, 0)
        )


    # ==========================================================
    # TEXTBOX
    # ==========================================================
    

    def _create_textbox(self):

        """
        Crea el área de transcripción.
        """

        self.panel.transcription_box = ctk.CTkTextbox(
            self.panel.transcription_frame,
            font=("Segoe UI", 14)
        )

        self.panel.transcription_box.grid(
            row=1,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(0, 10)
        )


    # ==========================================================
    # OVERLAY
    # ==========================================================


    def _create_overlay(self):

        """
        Crea el contenedor flotante del editor.
        """

        self.panel.editor_overlay = ctk.CTkFrame(
            self.panel.transcription_frame,
            fg_color="transparent"
        )

        self.panel.editor_overlay.place(
            relx=1.0,
            rely=1.0,
            anchor="se",
            x=-12,
            y=-12
        )


    # ==========================================================
    # API PÚBLICA
    # ==========================================================


    def get_transcription(self):

        """
        Devuelve el texto del editor.
        """

        return self.panel.transcription_box.get(
            "1.0",
            "end"
        ).strip()
    

    def set_transcription(self, text):

        """
        Reemplaza completamente la transcripción.
        """

        self.clear_transcription()

        self.panel.transcription_box.insert(
            "1.0",
            text
        )


    def clear_transcription(self):

        """
        Limpia el editor.
        """

        self.panel.transcription_box.delete(
            "1.0",
            "end"
        )


    def copy_transcription(self):

        """
        Copia la transcripción al portapapeles.
        """

        text = self.get_transcription()

        if not text:
            return

        self.panel.clipboard_clear()
        self.panel.clipboard_append(text)
        self.panel.update_idletasks()


    # ==========================================================
    # TOOLBAR BUTTONS
    # ==========================================================


    def _create_copy_button(self):

        self.panel.copy_button = ctk.CTkButton(
            self.panel.editor_toolbar,
            text="📋",
            width=36
        )

        self.panel.copy_button.grid(
            row=0,
            column=1,
            padx=(0, 5),
            pady=5
        )


    def _create_save_button(self):

        self.panel.save_button = ctk.CTkButton(
            self.panel.editor_toolbar,
            text="💾",
            width=36
        )

        self.panel.save_button.grid(
            row=0,
            column=2,
            padx=(0,5),
            pady=5
        )


    # ==========================================================
    # OVERLAY BUTTONS
    # ==========================================================

    
    def _create_clear_button(self):

        """
        Crea el botón Limpiar del editor.
        """

        self.panel.clear_button = ctk.CTkButton(
            self.panel.editor_overlay,
            text="✕",
            width=36,
            height=36
        )

        self.panel.clear_button.pack()