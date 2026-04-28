def sumar(a, b):
    """
    Devuelve la suma de dos números.
    """
    return a + b


def restar(a, b):
    """
    Devuelve la resta de dos números.
    """
    return a - b


def multiplicar(a, b):
    """
    Devuelve la multiplicación de dos números.
    """
    return a * b


def dividir(a, b):
    """
    Devuelve la división de dos números.
    Si el divisor es cero, devuelve None.
    """
    if b == 0:
        return None
    return a / b


def main():
    numero1 = float(input("Introduce el primer número: "))
    numero2 = float(input("Introduce el segundo número: "))

    print(f"Suma: {sumar(numero1, numero2)}")
    print(f"Resta: {restar(numero1, numero2)}")
    print(f"Multiplicación: {multiplicar(numero1, numero2)}")

    resultado_division = dividir(numero1, numero2)
    if resultado_division is None:
        print("División: no se puede dividir entre cero.")
    else:
        print(f"División: {resultado_division}")


if __name__ == "__main__":
    main()
