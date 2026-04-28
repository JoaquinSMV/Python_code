def main():
    # Lista con los números del 1 al 10 elevados al cuadrado
    cuadrados = [x**2 for x in range(1, 11)]
    print("Números del 1 al 10 al cuadrado:")
    print(cuadrados)

    # Lista con los números pares entre 1 y 20
    pares = [x for x in range(1, 21) if x % 2 == 0]
    print("\nNúmeros pares entre 1 y 20:")
    print(pares)

    # Diccionario que relaciona cada número del 1 al 5 con su cubo
    cubos = {x: x**3 for x in range(1, 6)}
    print("\nNúmeros del 1 al 5 con su cubo:")
    print(cubos)


if __name__ == "__main__":
    main()
