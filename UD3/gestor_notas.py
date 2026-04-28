"""
gestor_notas.py
---------------
Un gestor de notas sencillo basado en consola que permite leer, añadir y
eliminar notas en un archivo de texto persistente.
"""

import os

NOMBRE_ARCHIVO = "notas.txt"


def mostrar_notas():
    """Lee el archivo y muestra las notas numeradas."""
    try:
        with open(NOMBRE_ARCHIVO, "r", encoding="utf-8") as archivo:
            notas = archivo.readlines()

            if not notas:
                print("\nEl archivo está vacío. ¡Empieza a escribir algo!")
            else:
                print("\n--- Notas actuales ---")
                for i, nota in enumerate(notas, 1):
                    print(f"{i}. {nota.strip()}")
    except FileNotFoundError:
        # Este caso se maneja al inicio, pero se incluye por seguridad
        print(f"Error: El archivo {NOMBRE_ARCHIVO} no existe.")
    except PermissionError:
        print("Error: No tienes permisos para leer el archivo.")


def añadir_nota():
    """Pide texto al usuario y lo añade al final del archivo."""
    nueva_nota = input("\nEscribe la nueva nota: ")
    try:
        with open(NOMBRE_ARCHIVO, "a", encoding="utf-8") as archivo:
            archivo.write(nueva_nota + "\n")
        print("Nota guardada con éxito.")
    except PermissionError:
        print("Error: No tienes permisos para escribir en el archivo.")


def eliminar_nota():
    """Lee las notas, elimina una por índice y sobreescribe el archivo."""
    try:
        # Primero leemos para saber qué hay
        with open(NOMBRE_ARCHIVO, "r", encoding="utf-8") as archivo:
            notas = archivo.readlines()

        if not notas:
            print("No hay notas para eliminar.")
            return

        mostrar_notas()
        indice = int(input("\nNúmero de nota a eliminar: ")) - 1

        if 0 <= indice < len(notas):
            nota_eliminada = notas.pop(indice)
            # Sobreescribimos el archivo con la lista actualizada
            with open(NOMBRE_ARCHIVO, "w", encoding="utf-8") as archivo:
                archivo.writelines(notas)
            print(f"Nota eliminada correctamente: '{nota_eliminada.strip()}'")
        else:
            print("Número inválido. Esa nota no existe.")

    except ValueError:
        print("Error: Por favor, introduce un número válido.")
    except PermissionError:
        print("Error: No tienes permisos para modificar el archivo.")


def inicializar_archivo():
    """Verifica la existencia del archivo al arrancar."""
    print("Gestor de Notas")
    if os.path.exists(NOMBRE_ARCHIVO):
        print(f"Archivo encontrado: {NOMBRE_ARCHIVO}")
        mostrar_notas()
    else:
        print(f"Archivo no encontrado. Creando {NOMBRE_ARCHIVO}...")
        try:
            with open(NOMBRE_ARCHIVO, "w", encoding="utf-8") as archivo:
                pass  # Crea el archivo vacío
        except PermissionError:
            print("Error crítico: No se puede crear el archivo por falta de permisos.")
            exit()


def menu():
    """Bucle principal de la interfaz de usuario."""
    inicializar_archivo()

    while True:
        print("\n--- Menú ---")
        print("1. Ver notas")
        print("2. Añadir nota")
        print("3. Eliminar nota")
        print("4. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_notas()
        elif opcion == "2":
            añadir_nota()
        elif opcion == "3":
            eliminar_nota()
        elif opcion == "4":
            print("\n¡Hasta la próxima!")
            break
        else:
            print("Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    menu()
