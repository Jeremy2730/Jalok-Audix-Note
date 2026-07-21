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

import customtkinter as ctk


class AudixPanel(ctk.CTkFrame):
    """
    Panel principal de Audix.
    """

    def __init__(self, parent):

        super().__init__(parent)

        self.build()


    # ==========================================================
    # CONSTRUCCIÓN
    # ==========================================================

    def build(self):
        """
        Construye la interfaz del panel.
        """

        self._build_title()


    
    def _build_title(self):

        title = ctk.CTkLabel(
            self,
            text="Jalok Audix Notes",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(
            pady=40
        )

# ==========================================================
# FLUJO
# ==========================================================

"""

AudixPanel

↓

Título

↓

(Próximamente)

Estado

Botones

Texto

Indicadores

"""