"""
timeline_builder.py

Responsabilidades
-----------------

- Construir el panel Timeline.
- Mostrar la duración de la grabación.
- Mostrar la barra de progreso.
- Administrar el reloj.
- Administrar la animación del Timeline.
- Exponer la API del Timeline.

No conoce AudixCore.

No conoce Whisper.

No procesa audio.

No contiene lógica de negocio.

Expone únicamente una API visual utilizada por
AudixFacade.
"""

import customtkinter as ctk

from audix_app.ui_theme import (
    palette,
    fonts,
    dimensions
)


class TimelineBuilder:

    def __init__(self, panel):

        self.panel = panel

        self._seconds = 0
        self._running = False
        self._paused = False
        self._job = None


    def build(self):

        self._configure_layout()

        self._create_timer_label()

        self._create_progress_bar()


    def start(self):

        if self._running:
            return

        self._seconds = 0

        self._paused = False

        self.set_time("00:00")

        self.set_progress(0)

        self._running = True

        self._tick()


    def pause(self):

        if not self._running:
            return

        self._paused = True


    def stop(self):

        self._running = False
        self._paused = False

        if self._job is not None:

            self.panel.after_cancel(self._job)
            self._job = None


    def resume(self):

        if not self._running:
            return

        if not self._paused:
            return

        self._paused = False

        self._tick()


    def _tick(self):

        if not self._running:
            return

        if self._paused:
            return

        minutes = self._seconds // 60
        seconds = self._seconds % 60

        self.set_time(f"{minutes:02}:{seconds:02}")

        progress = (self._seconds % 60) / 60

        self.set_progress(progress)

        self._seconds += 1

        self._job = self.panel.after(
            1000,
            self._tick
        )


    # ==========================================================
    # PROGRESS BAR
    # ==========================================================


    def _create_progress_bar(self):

        """
        Crea la barra de progreso.
        """

        self.panel.timeline_progress = ctk.CTkProgressBar(
            self.panel.timeline_frame,
            progress_color=palette.ACCENT,
            fg_color=palette.BORDER,
            corner_radius=dimensions.TIMELINE_RADIUS
        )

        self.panel.timeline_progress.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=(
                0,
                dimensions.TIMELINE_PADDING
            ),
            pady=dimensions.TIMELINE_VERTICAL_PADDING
        )

        self.panel.timeline_progress.set(0)


    # ==========================================================
    # LAYOUT
    # ==========================================================

    def _configure_layout(self):

        """
        Configura la distribución del Timeline.
        """

        self.panel.timeline_frame.grid_columnconfigure(
            0,
            weight=0
        )

        self.panel.timeline_frame.grid_columnconfigure(
            1,
            weight=1
        )

        self.panel.timeline_frame.grid_rowconfigure(
            0,
            weight=1
        )


    # ==========================================================
    # TIMER
    # ==========================================================


    def _create_timer_label(self):

        """
        Crea el contador de duración.
        """

        self.panel.timer_label = ctk.CTkLabel(
            self.panel.timeline_frame,
            text="00:00",
            width=dimensions.TIMER_WIDTH,
            anchor="w",
            font=fonts.TIMER,
            text_color=palette.TEXT_PRIMARY
        )

        self.panel.timer_label.grid(
            row=0,
            column=0,
            padx=(
                dimensions.TIMELINE_PADDING,
                dimensions.TIMELINE_PADDING
            ),
            pady=dimensions.TIMELINE_VERTICAL_PADDING,
            sticky="w"
        )


    # ==========================================================
    # API
    # ==========================================================


    def set_time(self, text):

        """
        Actualiza el tiempo mostrado en el Timeline.
        """

        self.panel.timer_label.configure(
            text=text
        )


    def set_progress(self, value):

        """
        Actualiza la barra de progreso.

        value:
            Valor entre 0 y 1.
        """

        self.panel.timeline_progress.set(value)


    def reset(self):

        self.stop()

        self._seconds = 0

        self.set_time("00:00")

        self.set_progress(0)

    
    # ==========================================================
    # PROPIEDADES
    # ==========================================================


    @property
    def is_running(self):

        return self._running


    @property
    def is_paused(self):

        return self._paused