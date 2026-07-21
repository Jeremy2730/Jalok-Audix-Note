"""
Jalok Audix Notes
-----------------

AudixCore

Responsabilidades:
- Coordinar el flujo principal.
- Solicitar la grabación.
- Solicitar la transcripción.
- Guardar las notas.

No procesa audio.
No realiza transcripciones.
No administra el almacenamiento.
"""


from ..services.notes_service import NotesService
from Audix.services.recorder_service import RecorderService
from ..services.transcription_service import (
    TranscriptionService
)


class AudixCore:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================

    def __init__(self):

        self.notes = NotesService()
        self.transcriber = TranscriptionService()
        self.recorder = RecorderService()


    # ==========================================================
    # API GUI
    # ==========================================================


    def start_recording(self):

        """
        API utilizada por JeremyGUI.

        Inicia una grabación.
        """

        self.recorder.start()


    def pause_recording(self):

        self.recorder.pause()


    def resume_recording(self):

        self.recorder.resume()


    def stop_recording(self):

        audio_file = self.recorder.stop()

        if not audio_file:
            return ""

        text = self.transcriber.transcribe(audio_file)

        self.recorder.cleanup()

        return text
    

    def save_note(self, text):

        """
        Guarda una nota transcrita.
        """

        self.notes.save(text)


    def delete_note(self):

        """
        Elimina el contenido actual.

        La implementación dependerá del flujo
        de la interfaz gráfica.
        """

        pass


# ==========================================================
# FLUJO DEL MÓDULO
# ==========================================================


"""
AudixCore

├── __init__()

├── start_recording()

├── pause_recording()

├── stop_recording()

├── save_note()

└── delete_note()
"""