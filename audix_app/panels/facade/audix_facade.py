"""
audix_facade.py
---------------

Fachada visual de Jalok Audix.

Responsabilidades
-----------------
- Coordinar los Builders visuales.
- Exponer una API simple al Controller.
- Ocultar la estructura interna del panel.

No crea widgets.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.
"""


class AudixFacade:

    RED = "#FF3B30"
    ORANGE = "#FF9500"
    GREEN = "#34C759"

    def __init__(self, panel):

        self.panel = panel

    # ==========================================================
    # ESTADOS
    # ==========================================================

    def _set_status(self, text, color):

        self.panel.status_label.configure(
            text=text,
            text_color=color,
            font=("Segoe UI", 13, "bold")
        )


    def recording(self):

        self._set_status(
            "Estado: Grabando...",
            self.RED
        )

        self.panel.controls.set_recording_mode()


    def start_new_recording(self):

        self.clear_text()

        self.panel.timeline.reset()

        self.panel.timeline.start()

        self.recording()


    def processing(self):

        self._set_status(
            "Estado: Procesando...",
            self.ORANGE
        )

        self.panel.timeline.stop()

        self.panel.controls.set_processing_mode()


    def paused(self):

        self._set_status(
            "Estado: Pausado",
            self.ORANGE
        )

        self.panel.controls.set_pause_mode()


    def idle(self):

        self._set_status(
            "Estado: Listo",
            self.GREEN
        )

        self.panel.controls.set_idle_mode()


    # ==========================================================
    # API EDITOR
    # ==========================================================


    def show_text(self, text):

        self.panel.editor.set_transcription(text)


    def get_text(self):

        return self.panel.editor.get_transcription()


    def clear_text(self):

        self.panel.editor.clear_transcription()


    def copy_text(self):

        self.panel.editor.copy_transcription()


    def transcription_ready(self, text):

        self.processing()

        self.show_text(text)

        self.idle()


    # ==========================================================
    # FLUJOS
    # ==========================================================


    def note_saved(self):

        self.idle()


    def note_deleted(self):

        self.clear_text()

        self.panel.timeline.reset()

        self.idle()


    def editor_cleared(self):

        self.clear_text()

        self.panel.timeline.reset()

        self.idle()


    def text_copied(self):

        self.copy_text()

