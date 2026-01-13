"""
Programa que almacena la información de una persona en una tupla,
desempaqueta sus valores y los muestra por pantalla.
"""


def main():
    persona = ("Ana", 25, "Madrid")

    nombre, edad, ciudad = persona

    print(f"Nombre: {nombre}")
    print(f"Edad: {edad}")
    print(f"Ciudad: {ciudad}")


if __name__ == "__main__":
    main()
