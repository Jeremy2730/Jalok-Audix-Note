El .venv pertenece al proyecto raíz (JEREMYGUI/).
La carpeta gui/ debe ser completamente portable.
Copiar gui/ a otro proyecto debe ser suficiente para reutilizar el framework.
El proyecto consumidor es quien instala las dependencias usando requirements.txt.

## D-001

Versión oficial de Python para los proyectos Jeremy:

Estado: Aprobada

Fecha: 2026-07-06

Se utilizará Python 3.11 como versión oficial del framework.

Motivos

Motivo:
- Mayor estabilidad.
- Compatibilidad con librerías.
- Unificación del entorno de desarrollo.
- Evitar diferencias entre entornos.

## D-002

La carpeta gui debe ser completamente portable.

Nunca contendrá:

- .venv
- documentación del proyecto consumidor
- lógica de negocio



## PENDIENTE FASE B

en la Fase B el MenuBar evolucionará para gestionar una colección de menús mediante una API como:

menu_bar.add_menu("Archivo")
menu_bar.add_menu("Herramientas")
menu_bar.add_menu("Editar")

Esa evolución mantendrá el componente abierto a crecer sin tener que reescribirlo, y encaja perfectamente con la filosofía LEGO que estamos construyendo desde el inicio.


## RUTA CONSTRUIDA

La ruta que seguiremos será exactamente esta

Fase A ✅

✔ JalokApp
✔ MainWindow
✔ Shell
✔ Workbench
✔ MenuBar

Fase B

✔ MenuButton (refinar)
➜ PopupMenu
➜ MenuItem
➜ MenuSeparator
➜ Integrar el sistema de menús en MenuBar.

Fase C

Workspace
PDFViewerPanel
Paneles acoplables
Layout flexible.

Fase D

EventBus integrado
Acciones de menú
Comandos.

Fase E

Componentes reutilizables para cualquier aplicación.


# Los métodos privados siempre deben comenzar con un verbo


_create...
_configure...
_build...
_layout...
_initialize...
_destroy...
_register...
_load...
_save...
_show...
_hide...