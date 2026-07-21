# JeremyGUI - Guía de ensamblaje

Objetivo:
JeremyGUI es un framework visual. La lógica de negocio vive en la aplicación que lo utiliza.

Arquitectura:
GUIApplication -> MainWindow -> Shell -> Componentes

Flujo de inicio:
1. GUIApplication crea MainWindow.
2. MainWindow crea Shell.
3. Shell crea MenuBar, Workbench y los managers.
4. Shell crea los menús (FileMenu, EditMenu, etc.).
5. Shell registra los menús en PopupManager.
6. MenuBar expone botones.
7. Los botones llaman a PopupManager.
8. PopupManager abre/cierra el PopupMenu correspondiente.

Responsabilidades:
- GUIApplication: punto de entrada.
- MainWindow: ventana principal.
- Shell: ensamblador.
- MenuBar: barra superior.
- MenuButton: botón reutilizable.
- PopupMenu: contenedor visual.
- FileMenu/EditMenu/...: contenido de cada menú.
- PopupManager: coordina todos los popups.
- Workbench: área de trabajo donde vive la aplicación.

Cómo integrar un proyecto:
1. Crear una aplicación usando GUIApplication.
2. Obtener shell.workspace.
3. Crear el panel principal del proyecto.
4. Insertarlo dentro de workspace.
5. Conectar acciones de los MenuItem con la lógica del proyecto.

Reglas:
- Shell no contiene lógica de negocio.
- Cada menú vive en su propio archivo.
- Los componentes visuales no conocen la aplicación.
- Los managers coordinan comportamiento compartido.
- Toda nueva funcionalidad debe respetar responsabilidades.

Orden recomendado para trabajar:
GUIApplication -> MainWindow -> Shell -> Managers -> Barras -> Menús -> Workbench -> Aplicación.
