"""
Programa que gestiona una lista de la compra.
Permite añadir productos, eliminar uno indicado por el usuario
y mostrar la lista ordenada alfabéticamente.
"""


def main():
    compras = []

    # Pedir 5 productos y añadirlos a la lista
    for i in range(5):
        producto = input(f"Introduce el producto {i + 1}: ")
        compras.append(producto)

    # Mostrar la lista completa
    print("Lista de la compra:")
    print(compras)

    # Pedir un producto a eliminar
    producto_eliminar = input("Introduce el producto que deseas eliminar: ")
    compras.remove(producto_eliminar)

    # Ordenar la lista alfabéticamente
    compras.sort()

    # Mostrar la lista final ordenada
    print("Lista de la compra ordenada:")
    print(compras)


if __name__ == "__main__":
    main()
