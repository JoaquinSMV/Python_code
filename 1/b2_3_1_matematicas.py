def area_rectangulo(base, altura):
    """
    Calcula y devuelve el área de un rectángulo.
    """
    return base * altura


def perimetro_rectangulo(base, altura):
    """
    Calcula y devuelve el perímetro de un rectángulo.
    """
    return 2 * (base + altura)


def main():
    base = float(input("Introduce la base del rectángulo: "))
    altura = float(input("Introduce la altura del rectángulo: "))

    area = area_rectangulo(base, altura)
    perimetro = perimetro_rectangulo(base, altura)

    print(f"Área del rectángulo: {area}")
    print(f"Perímetro del rectángulo: {perimetro}")


if __name__ == "__main__":
    main()
