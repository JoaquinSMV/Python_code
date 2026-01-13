"""
Programa que recorre listas de estudiantes y sus notas usando enumerate() y zip(),
calcula promedio y calificación final, y muestra un reporte completo con índices.
"""

def main():
    estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
    notas_matematicas = [8, 7, 9, 6]
    notas_fisica = [9, 6, 10, 7]
    notas_quimica = [7, 8, 9, 5]

    # Recorrer simultáneamente con zip y enumerate, índice empezando en 1
    for indice, (nombre, mat, fis, qui) in enumerate(
            zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica), start=1
    ):
        promedio = round((mat + fis + qui) / 3, 2)

        # Determinar estado final
        if promedio >= 6.5:
            estado = "Aprobado"
        elif promedio >= 5:
            estado = "En recuperación"
        else:
            estado = "Reprobado"

        # Mostrar reporte
        print(f"{indice} {nombre} - Matemáticas: {mat}, Física: {fis}, "
              f"Química: {qui}, Promedio: {promedio}, Estado: {estado}")


if __name__ == "__main__":
    main()
