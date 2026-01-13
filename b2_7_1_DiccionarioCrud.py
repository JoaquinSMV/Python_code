"""
Programa CRUD para gestionar personas usando un diccionario.
Cada persona se identifica por su DNI (ID) y almacena:
nombre, edad, ciudad y profesión.
Permite crear, leer, actualizar y eliminar registros.
"""

people = {}  # Diccionario principal: {DNI: {name, age, city, profession}}


def create_person():
    """Crea una nueva persona y la añade al diccionario."""
    dni = input("Introduce el DNI: ")
    if dni in people:
        print("Este DNI ya existe.")
        return

    name = input("Nombre: ")
    try:
        age = int(input("Edad: "))
    except ValueError:
        print("Edad no válida. Se asignará 0.")
        age = 0
    city = input("Ciudad: ")
    profession = input("Profesión: ")

    people[dni] = {"name": name, "age": age, "city": city, "profession": profession}
    print(f"Persona con DNI {dni} creada correctamente.")


def read_people():
    """Muestra todas las personas registradas."""
    if not people:
        print("No hay personas registradas.")
        return

    for dni, info in people.items():
        print(f"\nDNI: {dni}")
        for key, value in info.items():
            print(f"{key.capitalize()}: {value}")


def update_person():
    """Actualiza los datos de una persona existente."""
    dni = input("Introduce el DNI de la persona a actualizar: ")
    if dni not in people:
        print("DNI no encontrado.")
        return

    print("Deja en blanco los campos que no quieras cambiar.")
    name = input(f"Nombre ({people[dni]['name']}): ")
    age_input = input(f"Edad ({people[dni]['age']}): ")
    city = input(f"Ciudad ({people[dni]['city']}): ")
    profession = input(f"Profesión ({people[dni]['profession']}): ")

    if name:
        people[dni]['name'] = name
    if age_input:
        try:
            people[dni]['age'] = int(age_input)
        except ValueError:
            print("Edad no válida. Se mantiene el valor anterior.")
    if city:
        people[dni]['city'] = city
    if profession:
        people[dni]['profession'] = profession

    print(f"Persona con DNI {dni} actualizada.")


def delete_person():
    """Elimina una persona por su DNI."""
    dni = input("Introduce el DNI de la persona a eliminar: ")
    if dni in people:
        del people[dni]
        print(f"Persona con DNI {dni} eliminada.")
    else:
        print("DNI no encontrado.")


#  Menú principal
option = ""

while option != "5":
    print("\n=== PEOPLE CRUD MENU ===")
    print("1. Create person")
    print("2. Read people")
    print("3. Update person")
    print("4. Delete person")
    print("5. Exit")

    option = input("Choose an option: ")

    match option:
        case "1":
            create_person()
        case "2":
            read_people()
        case "3":
            update_person()
        case "4":
            delete_person()
        case "5":
            print("Exiting program...")
        case _:
            print("Invalid option. Please choose 1–5.")
