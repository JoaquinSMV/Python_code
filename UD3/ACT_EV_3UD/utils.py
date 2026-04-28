# utils.py
# Funciones auxiliares: imprimir con colores, pausas y separadores visuales.

import time  # Módulo estándar para las pausas dramáticas entre escenas
from colorama import Fore, Style, init

# Inicializar colorama para que funcione en Windows y Linux/Mac
init(autoreset=True)


def imprimir_titulo(texto):
    """Imprime un título centrado con borde decorativo en cian."""
    ancho = 40
    print()
    print(Fore.CYAN + "╔" + "═" * ancho + "╗")
    print(Fore.CYAN + "║" + texto.center(ancho) + "║")
    print(Fore.CYAN + "╚" + "═" * ancho + "╝")
    print()


def imprimir_separador():
    """Imprime una línea separadora gris."""
    print(Fore.WHITE + "─" * 42)


def imprimir_narracion(texto):
    """Imprime texto narrativo en color blanco normal."""
    print(Fore.WHITE + texto)


def imprimir_exito(texto):
    """Imprime un mensaje de éxito en verde."""
    print(Fore.GREEN + "✔ " + texto)


def imprimir_peligro(texto):
    """Imprime un mensaje de peligro o daño en rojo."""
    print(Fore.RED + "⚠ " + texto)


def imprimir_objeto(texto):
    """Imprime un mensaje de objeto encontrado en amarillo."""
    print(Fore.YELLOW + "★ " + texto)


def imprimir_estado(jugador):
    """Imprime el estado del jugador con color según su vida."""
    estado = jugador.mostrar_estado()
    if jugador.vida >= 60:
        color = Fore.GREEN
    elif jugador.vida >= 30:
        color = Fore.YELLOW
    else:
        color = Fore.RED
    print(color + estado)


def imprimir_opciones(opciones):
    """Imprime la lista de opciones disponibles para el jugador."""
    print()
    for i, opcion in enumerate(opciones, start=1):
        print(Fore.CYAN + f"  [{i}] " + Fore.WHITE + opcion)
    print()


def pausa(segundos=1.5):
    """Hace una pausa para dar ritmo dramático a la narración."""
    time.sleep(segundos)


def pedir_opcion(num_opciones):
    """
    Pide al jugador que elija una opción válida.
    Controla errores si escribe letras o un número fuera de rango.
    Devuelve el índice elegido (empezando en 0).
    """
    while True:
        try:
            eleccion = input(Fore.CYAN + "> " + Style.RESET_ALL).strip()
            numero = int(eleccion)
            if 1 <= numero <= num_opciones:
                return numero - 1  # Convertir a índice 0
            else:
                print(Fore.RED + f"  Elige un número entre 1 y {num_opciones}.")
        except ValueError:
            print(Fore.RED + "  Escribe un número, no texto.")


def limpiar_pantalla():
    """Imprime líneas en blanco para simular limpiar la pantalla."""
    print("\n" * 2)
