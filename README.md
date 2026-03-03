# 👨‍🍳 Gestor de Recetas CLI

Una aplicación interactiva de consola (CLI) desarrollada en Python para administrar un recetario local. Permite al usuario navegar, leer, crear y eliminar tanto categorías como recetas directamente en el sistema de archivos.

## 🚀 Características Principales (CRUD)

* **Lectura Inteligente:** Escaneo dinámico de directorios para mostrar categorías y leer el contenido de los archivos `.txt`.
* **Creación Segura:** Generación de nuevas carpetas y recetas con validación para evitar duplicados.
* **Borrado Protegido:** Lógica de validación que impide eliminar categorías si aún contienen recetas dentro (prevención de `WinError 145`).
* **Interfaz de Consola:** Menú interactivo con limpieza de pantalla automática para una experiencia de usuario fluida.

## 🛠️ Tecnologías y Librerías Utilizadas

* **Python 3**
* `pathlib`: Para el manejo multiplataforma y seguro de rutas relativas y absolutas.
* `os`: Para la ejecución de comandos del sistema y manipulación de directorios.
* Uso avanzado de control de flujo (`match` / `case`, bucles `while`).
