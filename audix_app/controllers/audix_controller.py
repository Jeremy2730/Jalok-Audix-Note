"""
audix_controller.py
-------------------

Controller principal de Jalok Audix.

Responsabilidad:
- Conectar la interfaz con el motor de Audix.
- Escuchar los eventos generados por el usuario.
- Actualizar el estado visual del panel.
- Coordinar la comunicación entre la GUI y AudixCore.

No construye widgets.

No contiene lógica de transcripción.

No conoce la implementación interna de Whisper.

Toda la lógica visual se realiza sobre AudixPanel.

Toda la lógica de negocio se delega a AudixCore.
"""

from Audix.core.audix_core import AudixCore


class AudixController:
    """
    Controller principal de la aplicación.

    Actúa como intermediario entre la interfaz gráfica
    y el motor de Audix.
    """

    def __init__(self, panel):
        """
        Inicializa el Controller.

        Args:
            panel: Instancia de AudixPanel.
        """

        self.panel = panel

        # Motor principal
        self.core = AudixCore()

        self._connect_events()

    # ==========================================================
    # EVENTOS
    # ==========================================================


    def _connect_events(self):

        """
        Conecta todos los eventos de la interfaz.
        """

        self.panel.record_button.configure(
            command=self.start_recording
        )

        self.panel.pause_button.configure(
            command=self.pause_recording
        )

        self.panel.stop_button.configure(
            command=self.stop_recording
        )

        self.panel.save_button.configure(
            command=self.save_note
        )

        self.panel.copy_button.configure(
            command=self.copy_transcription
        )

        self.panel.clear_button.configure(
            command=self.clear_editor
        )

        print("✅ AudixController conectado.")


    # ==========================================================
    # ACCIONES
    # ==========================================================


    def start_recording(self):

        self.panel.pause_button.configure(
            text="⏸"
        )

        self.panel.ui.start_new_recording()

        self.core.start_recording()


    def pause_recording(self):

        if not self.panel.timeline.is_running:
            return

        if not self.panel.timeline.is_paused:

            self.panel.timeline.pause()
            self.core.pause_recording()
            self.panel.ui.paused()

            self.panel.pause_button.configure(
                text="▶"
            )

        else:

            self.panel.timeline.resume()
            self.core.resume_recording()
            self.panel.ui.recording()

            self.panel.pause_button.configure(
                text="⏸"
            )


    def stop_recording(self):

        text = self.core.stop_recording()

        self.panel.pause_button.configure(
            text="⏸"
        )

        self.panel.ui.transcription_ready(text)


    def save_note(self): 

        text = self.panel.ui.get_text()

        if not text:
            print("⚠ No hay texto para guardar.")
            return

        self.core.save_note(text)

        self.panel.ui.note_saved()


    # ==========================================================
    # EDITOR
    # ==========================================================


    def copy_transcription(self):

        self.panel.ui.text_copied()


    def clear_editor(self):

        self.panel.pause_button.configure(
            text="⏸"
        )

        self.panel.ui.editor_cleared()

