Fase 1 (la actual)
✅ Menú Archivo
✅ Menú Editar
✅ Menú Ver
✅ Menú Herramientas
⏳ PopupManager controla todos los popups.
⏳ Solo un popup abierto.
⏳ Cambiar de botón cambia automáticamente el popup.
⏳ Cerrar al salir del menú.

Fase 2
Sacar los menús de Shell.
Crear FileMenu.
Crear EditMenu.
Crear ViewMenu.
Crear ToolsMenu.

Fase 3
Temas.
Iconos.
Atajos de teclado.
Submenús.
Animaciones.
Estados habilitado/deshabilitado.


gui
│
└── components
    │
    ├── menu
    │     ├── popup_menu.py
    │     ├── menu_item.py
    │     ├── menu_separator.py
    │     ├── popup_manager.py
    │     │
    │     └── menus
    │            ├── file_menu.py
    │            ├── edit_menu.py
    │            ├── view_menu.py
    │            └── tools_menu.py