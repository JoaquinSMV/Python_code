"""
mini_herramienta.py
-------------------
Programa de consola que integra el uso de 'math', 'os' y la librería
externa 'requests' para ofrecer diversas utilidades al usuario.
"""

import math
import os
import requests

def seccion_matematica():
    """Realiza cálculos avanzados usando el módulo math."""
    try:
        num = int(input("\nIntroduce un número entero: "))

        # Cálculos
        raiz = math.sqrt(num) if num >= 0 else "No existe (número negativo)"
        # El factorial solo acepta enteros no negativos
        factorial = math.factorial(num) if num >= 0 else "No definido para negativos"
        potencia = math.pow(num, 2)

        print(f"Raiz cuadrada: {raiz}")
        print(f"Factorial: {factorial}")
        print(f"Potencia al cuadrado: {int(potencia)}")
    except ValueError:
        print("Debes introducir un número entero válido.")

def explorador_directorios():
    """Explora el sistema de archivos usando el módulo os."""
    ruta_actual = os.getcwd()
    print(f"\nDirectorio actual: {ruta_actual}")

    print("Archivos en la carpeta:")
    for item in os.listdir(ruta_actual):
        print(f"- {item}")

    crear = input("\n¿Quieres crear una nueva carpeta? (s/n): ").lower()
    if crear == "s":
        nombre = input("Introduce el nombre de la carpeta: ")
        try:
            os.mkdir(nombre)
            print(f"Carpeta '{nombre}' creada con éxito.")
        except FileExistsError:
            print("La carpeta ya existe.")
        except PermissionError:
            print("No tienes permisos para crear carpetas aquí.")
    else:
        print("Volviendo al menú...")

def consulta_api():
    """Realiza una petición HTTP usando la librería requests."""
    url = "https://api.github.com"
    print(f"\nPetición a {url}")

    try:
        respuesta = requests.get(url, timeout=10)
        # Mostrar datos solicitados
        print(f"Código de estado: {respuesta.status_code}")
        print(f"Tamaño de la respuesta: {len(respuesta.text)} caracteres")
        print("Contenido (primeros 200 caracteres):")
        print(f"{respuesta.text[:200]}...")

    except requests.exceptions.ConnectionError:
        print("No se pudo conectar. Revisa tu conexión a internet.")
    except requests.exceptions.Timeout:
        print("La petición tardó demasiado tiempo.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

def mostrar_menu():
    """Bucle principal de la aplicación."""
    while True:
        print("\n" + "="*25)
        print("--- Menú de Herramientas ---")
        print("1. Cálculos matemáticos")
        print("2. Explorador de directorios")
        print("3. Consulta a API (requests)")
        print("4. Salir")
        print("="*25)

        opcion = input("Elige una opción: ")

        if opcion == "1":
            seccion_matematica()
        elif opcion == "2":
            explorador_directorios()
        elif opcion == "3":
            consulta_api()
        elif opcion == "4":
            print("\n¡Hasta la próxima!")
            break
        else:
            print("Opción no válida. Por favor, elige del 1 al 4.")

if __name__ == "__main__":
    mostrar_menu()