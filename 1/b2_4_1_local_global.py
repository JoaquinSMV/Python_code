curso = "Python"


def mostrar_curso():
    """
    Muestra el valor de la variable global curso.
    """
    print(f"Curso global: {curso}")


def cambiar_curso():
    """
    Define una variable local llamada curso y muestra su valor.
    """
    curso = "Java"
    print(f"Curso local: {curso}")


def main():
    mostrar_curso()
    cambiar_curso()
    mostrar_curso()


if __name__ == "__main__":
    main()
