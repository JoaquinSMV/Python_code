"""
Programa que gestiona una agenda de contactos usando un diccionario.
Permite añadir contactos, mostrar la agenda completa y buscar un
contacto por nombre.
"""


def main():
    agenda = {}

    # Pedir 3 contactos
    for i in range(3):
        nombre = input(f"Introduce nombre del contacto {i + 1}: ")
        telefono = input(f"Introduce teléfono de {nombre}: ")
        agenda[nombre] = telefono

    # Mostrar la agenda completa
    print("\nAgenda completa:")
    for nombre, telefono in agenda.items():
        print(f"{nombre} : {telefono}")

    # Buscar un contacto por nombre
    buscar = input("\nBuscar contacto: ")
    if buscar in agenda:
        print(f"Teléfono: {agenda[buscar]}")
    else:
        print("Contacto no encontrado.")


if __name__ == "__main__":
    main()
