# main.py
# Punto de entrada de la aplicación.
# Ejecuta el juego y permite repetir la partida.

from juego import ejecutar_partida, preguntar_repetir


def main():
    """Función principal: lanza el juego y gestiona el bucle de repetición."""
    jugar = True
    while jugar:
        ejecutar_partida()
        jugar = preguntar_repetir()

    print("\n¡Hasta la próxima aventura!\n")


if __name__ == "__main__":
    main()
