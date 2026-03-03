from pathlib import Path, PureWindowsPath
import os
from unittest import case

Carpeta_Recetas = Path('C:/DEV/Proyectos/Gestor_de_Recetas/Recetas')
Carpeta_Recetas = PureWindowsPath(Carpeta_Recetas)


def iniciar():
    os.system('cls')
    print('\n' + '*' * 50 + '\n')
    print("Bienvenido a tu Recetario!")
    print(f"La ruta de acceso al directorio de nuestra carpeta de recetas es: {Carpeta_Recetas}")
    print(f"Hay un total de {contar_recetas()} recetas")

def indice():
    print('\n' + '*' * 50 + '\n')
    print("1. Consultar receta")
    print("2. Crear receta")
    print("3. Crear categoria")
    print("4. Eliminar receta")
    print("5. Eliminar categoria")
    print("6. Salir del Recetario")
    print('\n' + '*' * 50 + '\n')
    opcion = input('Elige una de las opciones de tu recetario: ')
    print('\n' + '*' * 50 + '\n')
    match opcion:
        case "1":
            opcion1()
            return False
        case "2":
            opcion2()
            return False
        case "3":
            opcion3()
            return False
        case "4":
            opcion4()
            return False
        case "5":
            opcion5()
            return False
        case "6":
            opcion6()
            print("Programa finalizado")
            return True
        case _:
            print("No existe esa opcion")
            return False


def contar_recetas():
    contador = 0
    for receta in Path(Carpeta_Recetas).glob("**/*.txt"):
        contador += 1
    return contador

def elegir_categoria():
    elegir = False
    while not elegir:
        print('\n' + '*' * 20 + '\n')
        for cat in Path(Carpeta_Recetas).glob("*"):
            print('-' + cat.stem)
        print('\n' + '*' * 20 + '\n')
        categoria = input('Escribe la categoria que quieres elegir: ')
        print('\n' + '*' * 20 + '\n')
        categoria = Path(Carpeta_Recetas / categoria)
        if not categoria.exists():
            print("No existe esa categoria")
        else:
            elegir = True
    return categoria

def hay_recetas(ruta):
    recetas = 0
    for receta in Path(ruta).glob("**/*.txt"):
        recetas += 1
    if recetas > 0:
        return True
    else:
        return False

def mostrar_recetas():
    ruta = os.getcwd()
    ruta = Path(ruta)
    for receta in ruta.glob("**/*"):
        print("-" + receta.stem)
    return True

def mostrar_categorias():
    print('\n' + '*' * 20 + '\n')
    for cat in Path(Carpeta_Recetas).glob("*"):
        print('-' + cat.stem)
    print('\n' + '*' * 20 + '\n')


def leer_recetas():  # Meterle un Bucle
    leido = False
    while not leido:
        print('\n' + '*' * 20 + '\n')
        receta = input('Escribe la receta que quieras leer: ') + '.txt'
        print('\n' + '*' * 20 + '\n')
        receta = Path() / receta
        print(receta)
        print('\n' + '*' * 20 + '\n')
        if receta.exists():
            archivo = open(receta)
            print(archivo.read())
            print('\n' + '*' * 20 + '\n')
            archivo.close()
            leido = True
        else:
            print("No existe esa receta")

def volver_al_inicio():
    tecla = input('Pulsa una tecla para volver al inicio: ')
    iniciar()


# 1. Elegir Categoria y preguntar que receta quiere leer
def opcion1():
    ruta = elegir_categoria()
    ruta = Path(ruta)
    os.chdir(ruta)
    if hay_recetas(ruta):
        mostrar_recetas()
        leer_recetas()
    else:
        print("Todavia no hay recetas para esta categoria")

    volver_al_inicio()

# Crear recetas
def opcion2():
    ruta = elegir_categoria()
    duplicado = False
    while not duplicado:
        nombre = input('Escribe el nombre de la receta que quieres crear: ')
        nombre_txt = nombre + ".txt"
        ruta_final = Path(ruta / nombre_txt)
        if ruta_final.exists():
            print("Esta receta ya existe. Por favor, elige otro nombre.")
        else:
            contenido = input('Escribe el contenido de la receta: ')
            archivo = open(ruta_final, "w")
            archivo.write(contenido)
            archivo.close()
            print('\n' + '*' * 20 + '\n')
            print(f"Receta de {nombre} creada con exito!")
            print('\n' + '*' * 20 + '\n')
            duplicado = True
    volver_al_inicio()

# Crear Carpeta
def opcion3():
    os.chdir('C:/DEV/Proyectos/Gestor_de_Recetas/Recetas')
    crear_categoria = False
    while not crear_categoria:
        categoria_nueva = input('Escribe la nueva categoria que quieras crear: ')
        ruta_nueva = Path(Carpeta_Recetas / categoria_nueva)
        if ruta_nueva.exists():
            print("Esta categoria ya existe")
        else:
            print(f"Creando categoria {categoria_nueva}...")
            os.mkdir(categoria_nueva)
            crear_categoria = True
    volver_al_inicio()

# Eliminar Receta
def opcion4():
    ruta = elegir_categoria()
    os.chdir(ruta)
    ruta = Path(ruta)
    if mostrar_recetas():
        print('\n' + '*' * 20 + '\n')
        receta = input('Escribe la receta que quieres eliminar: ')
        receta_txt = receta + ".txt"
        receta = Path() / receta_txt
        if receta.exists():
            print("Eliminando receta...")
            os.remove(receta)
        else:
            print("No existe esa receta")
    else:
        print("No hay recetas para esta categoria")
    volver_al_inicio()

# Eliminar Carpeta
def opcion5():
    elegir = False
    mostrar_categorias()
    while not elegir:
        categoria = input('Escribe la categoria que quieres eliminar: ')
        categoria = Path(Carpeta_Recetas / categoria)
        if categoria.exists() and hay_recetas(categoria):
            print("Existe la categoria que quieres eliminar, pero no puedes dado que tienes que eliminar las recetas antes")
        elif categoria.exists() and not hay_recetas(categoria):
            print(f"Eliminando categoria {categoria.name}...")
            os.rmdir(categoria)
            elegir = True
        else:
            print("No existe esa categoria")
    volver_al_inicio()

def opcion6():
    finalizar = True
    return finalizar

iniciar()
fin_programa = False
while not fin_programa:
     fin_programa = indice()