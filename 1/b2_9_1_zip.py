def main():
    nombres = ["Ana", "Luis", "Marta"]
    notas_matematicas = [8, 7, 9]
    notas_fisica = [9, 6, 10]

    # Combinar las listas con zip y mostrar los resultados
    for nombre, nota_mat, nota_fis in zip(nombres, notas_matematicas, notas_fisica):
        print(f"{nombre} - Matemáticas: {nota_mat}, Física: {nota_fis}")


if __name__ == "__main__":
    main()
