def main():
    dias_semana = (
        "Lunes",
        "Martes",
        "Miércoles",
        "Jueves",
        "Viernes",
        "Sábado",
        "Domingo"
    )

    # Mostrar el primer y el último día
    print(f"Primer día: {dias_semana[0]}")
    print(f"Último día: {dias_semana[-1]}")

    # Recorrer la tupla y mostrar todos los días
    print("Días de la semana:")
    for dia in dias_semana:
        print(dia)

    # Encontrar la posición de "Miércoles"
    posicion = dias_semana.index("Miércoles")
    print(f"'Miércoles' está en la posición: {posicion}")


if __name__ == "__main__":
    main()
