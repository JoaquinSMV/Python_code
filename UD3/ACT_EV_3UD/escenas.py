# escenas.py
# Define todas las escenas del juego como funciones independientes.
# Cada función recibe el jugador, narra la situación y devuelve
# "continuar", "muerte" o "victoria" según el resultado.

import random  # Módulo estándar para eventos aleatorios en combates

from utils import (
    imprimir_narracion, imprimir_exito, imprimir_peligro,
    imprimir_objeto, imprimir_estado, imprimir_opciones,
    imprimir_separador, pausa, pedir_opcion, limpiar_pantalla
)


def escena_entrada(jugador):
    """
    Escena 1 — La entrada de la mazmorra.
    El jugador decide qué camino tomar.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("Estás en la entrada de una oscura mazmorra.")
    imprimir_narracion("Ves dos caminos: uno iluminado por antorchas")
    imprimir_narracion("y otro sumido en la más absoluta oscuridad.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Tomar el camino iluminado",
        "Adentrarte en la oscuridad"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        imprimir_narracion("Sigues las antorchas. El calor reconforta tus pasos.")
        return "camino_iluminado"
    else:
        imprimir_peligro("La oscuridad es total. Tropiezas y te golpeas. -10 vida.")
        jugador.recibir_danio(10)
        pausa()
        imprimir_narracion("A pesar del golpe, sigues adelante a tientas.")
        return "camino_oscuro"


def escena_camino_iluminado(jugador):
    """
    Escena 2a — El corredor iluminado.
    El jugador encuentra una poción pero también a un guardia.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("El corredor iluminado conduce a una sala con una")
    imprimir_narracion("mesa de piedra. Sobre ella hay una POCIÓN ROJA.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Beber la poción",
        "Ignorarla y seguir adelante",
        "Guardarla en el inventario"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        imprimir_exito("La poción sabe a frambuesas. ¡Recuperas 30 de vida!")
        jugador.curar(30)
    elif eleccion == 1:
        imprimir_narracion("Pasas de largo. Nunca sabes lo que puede contener.")
    else:
        imprimir_objeto("Guardas la poción roja. Puede ser útil más adelante.")
        jugador.agregar_objeto("Poción roja")

    pausa()
    imprimir_narracion("Al fondo de la sala aparece un GUARDIA ESQUELETO.")
    return "combate_esqueleto"


def escena_camino_oscuro(jugador):
    """
    Escena 2b — El corredor oscuro.
    El jugador encuentra una llave pero puede asustar a un murciélago.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("A tientas por la oscuridad, tus dedos rozan algo")
    imprimir_narracion("metálico en la pared. Es una LLAVE OXIDADA.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Coger la llave",
        "Ignorarla y seguir de frente"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        imprimir_objeto("Coges la llave oxidada. Podría abrir algo importante.")
        jugador.agregar_objeto("Llave oxidada")
    else:
        imprimir_narracion("Dejas la llave. Quizás fue un error...")

    # Evento aleatorio con random
    pausa()
    if random.random() < 0.5:
        imprimir_peligro("¡Un murciélago te ataca desde el techo! -15 vida.")
        jugador.recibir_danio(15)
    else:
        imprimir_exito("Consigues llegar al final del corredor sin incidentes.")

    return "sala_del_tesoro"


def escena_combate_esqueleto(jugador):
    """
    Escena 3a — Combate contra el guardia esqueleto.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("El esqueleto avanza hacia ti con una espada oxidada.")
    imprimir_narracion("Tienes que decidir rápido.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Atacar de frente",
        "Esquivar y buscar una oportunidad",
        "Usar la poción roja (si la tienes)"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        danio = random.randint(10, 30)  # Daño aleatorio
        imprimir_peligro(f"El esqueleto te golpea antes de caer. -{danio} vida.")
        jugador.recibir_danio(danio)
        imprimir_exito("¡Derrotas al esqueleto!")

    elif eleccion == 1:
        if random.random() < 0.6:
            imprimir_exito("Te mueves ágilmente y golpeas al esqueleto por detrás.")
            imprimir_exito("¡Lo derrotas sin recibir daño!")
        else:
            imprimir_peligro("El esqueleto anticipa tu movimiento. -20 vida.")
            jugador.recibir_danio(20)
            imprimir_exito("A pesar del golpe, consigues derrotarlo.")

    else:
        if jugador.tiene_objeto("Poción roja"):
            imprimir_exito("Bebes la poción y con fuerzas renovadas derrotas al esqueleto.")
            jugador.curar(30)
            jugador.inventario.remove("Poción roja")
        else:
            imprimir_peligro("No tienes ninguna poción. El esqueleto te ataca. -25 vida.")
            jugador.recibir_danio(25)
            imprimir_narracion("Malherido, consigues derribarlo.")

    pausa()

    if not jugador.esta_vivo():
        return "muerte"

    return "sala_final"


def escena_sala_del_tesoro(jugador):
    """
    Escena 3b — La sala del tesoro al final del corredor oscuro.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("El corredor desemboca en una sala con un gran COFRE.")
    imprimir_narracion("Está cerrado con un candado enorme.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Intentar abrir el cofre con la llave (si la tienes)",
        "Forzar el candado a golpes",
        "Ignorar el cofre y buscar la salida"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        if jugador.tiene_objeto("Llave oxidada"):
            imprimir_exito("¡La llave encaja! Dentro encuentras una ESPADA MÁGICA.")
            imprimir_objeto("¡Obtienes la Espada Mágica!")
            jugador.agregar_objeto("Espada Mágica")
        else:
            imprimir_peligro("No tienes ninguna llave. El cofre permanece cerrado.")

    elif eleccion == 1:
        imprimir_peligro("Te haces daño en los nudillos. -10 vida. El candado no cede.")
        jugador.recibir_danio(10)

    else:
        imprimir_narracion("Dejas el cofre y avanzas hacia la salida.")

    pausa()

    if not jugador.esta_vivo():
        return "muerte"

    return "sala_final"


def escena_sala_final(jugador):
    """
    Escena 4 — La sala final con el dragón guardián.
    """
    limpiar_pantalla()
    imprimir_separador()
    imprimir_narracion("Ante ti se abre una enorme sala. En el centro,")
    imprimir_narracion("un DRAGÓN DORMIDO bloquea la única salida.")
    imprimir_narracion("Sus escamas brillan como brasas.")
    imprimir_separador()
    imprimir_estado(jugador)

    opciones = [
        "Atacar al dragón con tu arma",
        "Intentar pasar sigilosamente",
        "Buscar otra salida en las paredes"
    ]
    imprimir_opciones(opciones)
    eleccion = pedir_opcion(len(opciones))

    pausa()

    if eleccion == 0:
        if jugador.tiene_objeto("Espada Mágica"):
            imprimir_exito("La Espada Mágica brilla con una luz cegadora.")
            imprimir_exito("¡El dragón cae derrotado ante su poder!")
            return "victoria"
        else:
            imprimir_peligro("Sin arma mágica, el dragón te abrasa. -50 vida.")
            jugador.recibir_danio(50)
            if not jugador.esta_vivo():
                return "muerte"
            imprimir_narracion("Malherido, huyes hacia un pasadizo lateral.")
            return "victoria"

    elif eleccion == 1:
        if random.random() < 0.5:
            imprimir_exito("Te mueves con sigilo de gato. El dragón no se despierta.")
            imprimir_exito("¡Consigues escapar!")
            return "victoria"
        else:
            imprimir_peligro("Una piedra suelta hace ruido. ¡El dragón despierta!")
            imprimir_peligro("Te alcanza con su cola. -40 vida.")
            jugador.recibir_danio(40)
            if not jugador.esta_vivo():
                return "muerte"
            imprimir_narracion("Herido pero vivo, consigues huir por la puerta.")
            return "victoria"

    else:
        imprimir_exito("Descubres una trampilla oculta tras un tapiz polvoriento.")
        imprimir_exito("¡Escapes por ella sin despertar al dragón!")
        return "victoria"
