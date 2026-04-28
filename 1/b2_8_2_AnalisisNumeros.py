"""
Programa que analiza una lista de números enteros generados del 1 al 20.
Realiza operaciones mediante comprensión de listas y diccionarios:
- Calcula cuadrados
- Filtra números pares
- Filtra números mayores que 10
- Crea un diccionario con cada número y su doble
"""

def main():
    # Generar lista de 20 números enteros (1 a 20)
    numeros = list(range(1, 21))

    # Lista con los cuadrados de todos los números
    cuadrados = [x**2 for x in numeros]
    print("Cuadrados de los números:")
    print(cuadrados)

    # Lista con solo los números pares
    pares = [x for x in numeros if x % 2 == 0]
    print("\nNúmeros pares:")
    print(pares)

    # Lista con los números mayores que 10
    mayores_10 = [x for x in numeros if x > 10]
    print("\nNúmeros mayores que 10:")
    print(mayores_10)

    # Diccionario que relaciona cada número con su doble
    doble = {x: x*2 for x in numeros}
    print("\nNúmero y su doble:")
    print(doble)


if __name__ == "__main__":
    main()
