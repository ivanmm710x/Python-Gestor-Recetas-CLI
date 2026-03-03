# 👨‍🍳 Gestor de Recetas (Python CLI)

Este es un proyecto de consola interactivo desarrollado para consolidar los fundamentos de programación y la manipulación del sistema de archivos mediante Python. El script permite navegar, crear, leer y eliminar categorías y archivos de texto (`.txt`) simulando una base de datos local.

## 🧰 Inventario de Habilidades Técnicas Aplicadas

En este código fuente se demuestra el dominio práctico de los siguientes conceptos core de Python:

### 1. Manipulación del Sistema Operativo y Rutas
* **`pathlib` (`Path`, `PureWindowsPath`)**: Construcción de rutas relativas y absolutas, escaneo de directorios (`.glob()`), extracción de nombres sin extensión (`.stem`) y validación de existencia (`.exists()`).
* **`os`**: Ejecución de comandos del sistema para UX (`os.system('cls')`), cambio de directorios (`os.chdir()`) y operaciones destructivas controladas (`os.remove()`, `os.mkdir()`, `os.rmdir()`).

### 2. Control de Flujo Avanzado
* **Estructuras de menú (Match/Case)**: Enrutamiento de las opciones del usuario hacia las funciones correspondientes.
* **Bucles `while`**: Mantenimiento del programa en ejecución hasta que el usuario decide salir (banderas booleanas) y validación de inputs (ej. evitar que el usuario avance si elige una categoría inexistente).
* **Condicionales (`if/elif/else`)**: Lógica de validación estricta (ej. comprobación de directorios vacíos antes de permitir el borrado de una categoría).

### 3. Operaciones de Entrada/Salida (I/O)
* **Gestión de Archivos**: Uso de las funciones nativas `open()`, `.read()`, `.write()` y `.close()` para interactuar de forma persistente con los archivos `.txt` en el disco duro.
* **Interacción con el Usuario**: Captura de datos dinámicos mediante `input()` y formateo de respuestas usando `f-strings` para una presentación limpia de los datos.

### 4. Arquitectura del Código
* **Modularidad**: División de la lógica en **13 funciones independientes** (ej. `contar_recetas()`, `elegir_categoria()`, `opcion1()...`) respetando la legibilidad del código y evitando la repetición masiva.

---

## ⚙️ Cómo ejecutarlo

1. Clona el repositorio en tu máquina local.
2. Asegúrate de tener Python instalado.
3. Ejecuta el archivo principal desde tu terminal:
   ```bash
   python main.py
