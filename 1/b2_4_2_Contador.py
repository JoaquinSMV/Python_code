contador = 0


def incrementar():
    """
    Incrementa en 1 el valor de la variable global contador.
    """
    global contador
    contador += 1


def decrementar():
    """
    Decrementa en 1 el valor de la variable global contador.
    """
    global contador
    contador -= 1


def mostrar_contador():
    """
    Muestra por pantalla el valor actual de la variable global contador.
    """
    print(f"Valor del contador: {contador}")


def main():
    incrementar()
    incrementar()
    decrementar()
    mostrar_contador()


if __name__ == "__main__":
    main()
