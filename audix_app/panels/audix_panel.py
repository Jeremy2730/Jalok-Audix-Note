"""
audix_panel.py
---------------

Panel principal de Jalok Audix.

Responsabilidad:
- Construir la interfaz principal de Audix.
- Organizar el espacio de trabajo.
- Exponer los componentes visuales al Controller.

No contiene lógica de negocio.

No conoce AudixCore.

No conoce Whisper.

Toda la comunicación con el motor se realiza a través del
AudixController.
"""

from audix_app.panels.facade.audix_facade import AudixFacade
from gui.screens.base_screen import BaseScreen

from audix_app.controllers.audix_controller import AudixController

from audix_app.panels.builders.layout_builder import LayoutBuilder
from audix_app.panels.builders.editor_builder import EditorBuilder
from audix_app.panels.builders.timeline_builder import TimelineBuilder
from audix_app.panels.builders.controls_builder import ControlsBuilder
from audix_app.panels.builders.footer_builder import FooterBuilder


class AudixPanel(BaseScreen):

    NOTIFICATION_TIME = 1500

    def build(self):

        self.layout = LayoutBuilder(self)
        self.layout.build()

        self.editor = EditorBuilder(self)
        self.editor.build()

        self.timeline = TimelineBuilder(self)
        self.timeline.build()

        self.controls = ControlsBuilder(self)
        self.controls.build()

        self.footer = FooterBuilder(self)
        self.footer.build()

        self.ui = AudixFacade(self)
        self.controller = AudixController(self)

