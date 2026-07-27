(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned)

.\.venv\Scripts\Activate.ps1            ---activar venv


python -m venv .venv

.\.venv\Scripts\Activate.ps1

python main.py
# ejecutar
python -m examples.main

# mostrar contenido del script
Get-Content gui\components\panels\workbench.py    ----- esto es un ejemplo


# refresca requirements

python -m pip install ...
python -m pip freeze
python -m pip uninstall ...


pip install customtkinter

pip freeze > requirements.txt

where python                                       ----verificar si el entorno esta activo
python -c "import sys; print(sys.executable)"      ----Verifica el ejecutable de Python

pip list                               ----Verifica todas las dependencias
pip freeze

where pip                              ----Comprueba que pip también pertenece al .venv

py -3.11 -m venv .venv

python --version     

python -m pip install --upgrade pip      --- actualizar dependencias

# Permitir scripts solo para tu usuario

Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser




Jalok_Audix/
│
├── gui/          ← Framework (no sabe que Audix existe)
│
├── Audix/        ← Motor (no sabe que JeremyGUI existe)
│
├── app/          ← Integración entre ambos
│
├── assets/       ← Recursos propios de la aplicación
│
├── notes/        ← Datos generados por el usuario
│
└── main.py       ← Punto de entrada del producto

# estructura 

main.py
    │
    ▼
app
    │
 ┌──┴────────────┐
 ▼               ▼
gui          Audix



┌────────────────────────────────────────────┐
│ Estado                                     │
├────────────────────────────────────────────┤
│ Transcripción                          📋  │
├────────────────────────────────────────────┤
│                                            │
│                                            │
│                                            │
│              TextBox                       │
│                                            │
│                                            │
│                                   💾    X  │
├────────────────────────────────────────────┤
│ Timeline                                   │
├────────────────────────────────────────────┤
│       ⏸          🎤          ⏹           │
├────────────────────────────────────────────┤
│ Footer                                     │
└────────────────────────────────────────────┘



tools/
│
├── build_icons.py        # Convierte SVG → PNG
├── build_release.py      # Genera versión distribuible
├── clean_project.py      # Limpia cachés y temporales
├── generate_docs.py      # Genera documentación
└── backup_notes.py       # Respaldo de notas