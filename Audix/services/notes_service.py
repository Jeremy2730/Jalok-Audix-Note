"""
notes_service.py

Responsabilidades
-----------------

- Guardar notas.
- Eliminar notas.
- Cargar notas.

No conoce Whisper.

No conoce la GUI.

No administra audio.

Expone únicamente una API de almacenamiento.
"""

from Audix.storage.notes_storage import NotesStorage


# ==========================================================
# INICIALIZACIÓN
# ==========================================================


class NotesService:

    def __init__(self):

        self._storage = NotesStorage()


    # ==========================================================
    # API
    # ==========================================================


    def save(self, text):

        self._storage.save(text)


    