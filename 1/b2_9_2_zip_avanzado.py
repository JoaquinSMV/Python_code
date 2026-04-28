"""
Programa que combina listas de estudiantes y sus notas para generar un
reporte completo, calculando promedio y estado final de cada estudiante.
"""

def main():
    estudiantes = ["Ana", "Luis", "Marta", "Carlos"]
    notas_matematicas = [8, 7, 9, 6]
    notas_fisica = [9, 6, 10, 7]
    notas_quimica = [7, 8, 9, 5]

    resultado_final = {}

    # Recorrer todas las listas al mismo tiempo usando zip
    for nombre, mat, fis, qui in zip(estudiantes, notas_matematicas, notas_fisica, notas_quimica):
        promedio = round((mat + fis + qui) / 3, 2)

        # Determinar estado final
        if promedio >= 6.5:
            estado = "Aprobado"
        elif promedio >= 5:
            estado = "En recuperación"
        else:
            estado = "Reprobado"

        # Guardar información en diccionario anidado
        resultado_final[nombre] = {
            "Matemáticas": mat,
            "Física": fis,
            "Química": qui,
            "Promedio": promedio,
            "Estado": estado
        }

    # Imprimir reporte ordenado
    for nombre, info in resultado_final.items():
        print(f"{nombre} - Matemáticas: {info['Matemáticas']}, "
              f"Física: {info['Física']}, "
              f"Química: {info['Química']}, "
              f"Promedio: {info['Promedio']}, "
              f"Estado: {info['Estado']}")


if __name__ == "__main__":
    main()
