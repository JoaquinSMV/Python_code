def main():
    frutas = ["manzana", "pera", "plátano", "naranja", "uva"]

    # Mostrar la primera y la última fruta
    print(f"Primera fruta: {frutas[0]}")
    print(f"Última fruta: {frutas[-1]}")

    # Cambiar una fruta por otra
    frutas[1] = "kiwi"

    # Añadir una nueva fruta al final
    frutas.append("mango")

    # Eliminar una fruta
    frutas.remove("plátano")

    # Mostrar la lista final
    print("Lista final de frutas:")
    print(frutas)


if __name__ == "__main__":
    main()
