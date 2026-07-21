"""
chunk_transcriber.py

Responsabilidades
-----------------

- Procesar chunks en segundo plano.
- Ejecutar Whisper fuera del callback.
- Notificar cada transcripción.

No conoce la GUI.

No conoce RecorderService.

No conoce NotesStorage.
"""

from queue import Queue
from threading import Thread
import time


class ChunkTranscriber:

    # ==========================================================
    # INICIALIZACIÓN
    # ==========================================================

    def __init__(self, transcriber, on_text=None):

        self._transcriber = transcriber
        self._on_text = on_text

        self._queue = Queue()

        self._running = True

        self._worker = Thread(
            target=self._run,
            daemon=True
        )

        self._worker.start()

    # ==========================================================
    # API
    # ==========================================================


    def add_chunk(self, chunk):

        if not self._running:
            return

        self._queue.put(chunk)

    # ==========================================================
    # API
    # ==========================================================
    

    def stop(self):
        self._running = False


    # ==========================================================
    # LOOP
    # ==========================================================

    def _run(self):

        while self._running or not self._queue.empty():

            chunk = self._queue.get()

            inicio = time.perf_counter()

            text = self._transcriber.transcribe_chunk(chunk)

            fin = time.perf_counter()

            print(f"⏱ {fin - inicio:.2f} s")

            if self._on_text:

                self._on_text(text)

            self._queue.task_done()