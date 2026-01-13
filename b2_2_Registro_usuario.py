def registrar_usuario(nombre, edad, ciudad="Madrid"):
    """
    Muestra por pantalla los datos de un usuario registrados
    mediante su nombre, edad y ciudad.
    """
    print(f"Usuario: {nombre}, Edad: {edad}, Ciudad: {ciudad}")


def main():
    # Llamada con todos los argumentos posicionales
    registrar_usuario("Ana", 25, "Barcelona")

    # Llamada omitiendo la ciudad (usa el valor por defecto)
    registrar_usuario("Luis", 30)

    # Llamada con argumentos nombrados en distinto orden
    registrar_usuario(edad=22, ciudad="Valencia", nombre="Marta")


if __name__ == "__main__":
    main()
