"""
recorder_service.py

Responsabilidades
-----------------

- Administrar la grabación.
- Iniciar la grabación.
- Pausar la grabación.
- Reanudar la grabación.
- Finalizar la grabación.

No conoce Whisper.

No conoce la GUI.

No guarda notas.

Expone únicamente una API de grabación.
"""

import os
from Audix.listener.mic_listener import MicListener


class RecorderService:


    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================


    def __init__(self):
        
        self._listener = MicListener()

        self._audio_file = None


    # ==========================================================
    # API
    # ==========================================================


    def start(self):

        self._listener.start()


    def pause(self):
        self._listener.pause()
        

    def resume(self):
        self._listener.resume()


    def stop(self):

        self._listener.stop()

        self._audio_file = self._listener.save()

        return self._audio_file


    def cleanup(self):

        if self._audio_file and os.path.exists(self._audio_file):

            os.remove(self._audio_file)

        self._audio_file = None

