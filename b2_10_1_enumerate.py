def main():
    nombres = ["Ana", "Luis", "Marta", "Carlos"]

    # Recorrer la lista usando enumerate() e imprimir índice y nombre
    for indice, nombre in enumerate(nombres):
        print(indice, nombre)

    # Convertir el resultado en lista de tuplas
    lista_tuplas = list(enumerate(nombres))
    print(lista_tuplas)


if __name__ == "__main__":
    main()
