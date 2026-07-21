"""
PopupMenu

Contenedor para los menús desplegables.

Responsabilidades:
- Contener componentes del menú.
- Organizar los componentes verticalmente.
- Mostrar y ocultar el menú.

No contiene lógica de negocio.
"""

import tkinter as tk


class PopupMenu(tk.Frame):

    def __init__(self, master, **kwargs):
        
        super().__init__(
            master,
            bg="white",
            width=140,
            highlightthickness=1,
            highlightbackground="#909090"
        )

        #self.bind("<Leave>", self._on_leave)

        self._create_components()


    # ==========================================================
    # CREACIÓN
    # ==========================================================

    def _create_components(self):

        self._components = []

        self.place_forget()


    # ==========================================================
    # API PÚBLICA
    # ==========================================================


    def add(self, component):

        """
        Agrega un componente al menú.

        El componente puede ser un MenuItem,
        un MenuSeparator o cualquier otro
        widget compatible.
        """

        row = len(self._components)

        self._components.append(component)

        component.grid(
            row=row,
            column=0,
            sticky="ew"
        )


    def clear(self):

        for component in self._components:
            component.destroy()

        self._components.clear()


    def show(self, x, y):

        self.place(
            x=x,
            y=y
        )

        self.lift()

    def hide(self):

        self.place_forget()



    # ==========================================================
    #METODO      
    # ==========================================================

    #def _on_leave(self, event):

        #self.hide()


    # ==========================================================
    # PROPIEDADES
    # ==========================================================

    @property
    def components(self):
        return self._components

    
    @property
    def visible(self):
        return self.winfo_ismapped()
    


