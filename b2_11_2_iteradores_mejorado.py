"""
Programa que recorre un diccionario de estudiantes y sus notas usando un
iterador manual con next(), calcula promedio y estado, y genera un reporte
ordenado de cada estudiante.
"""

def main():
    estudiantes = {
        "Ana": [8, 7, 9],
        "Luis": [7, 6, 8],
        "Marta": [9, 10, 9],
        "Carlos": [6, 7, 5],
        "Laura": [10, 9, 10]
    }

    # Crear un iterador sobre las claves del diccionario
    iter_estudiantes = iter(estudiantes)

    while True:
        try:
            nombre = next(iter_estudiantes)
            notas = estudiantes[nombre]
            promedio = round(sum(notas) / len(notas), 2)

            # Determinar estado
            if promedio >= 6.5:
                estado = "Aprobado"
            elif promedio >= 5:
                estado = "En recuperación"
            else:
                estado = "Reprobado"

            # Mostrar reporte
            print(f"{nombre} - Notas: {notas}, Promedio: {promedio}, Estado: {estado}")

        except StopIteration:
            # Cuando el iterador se agota, salir del bucle
            break


if __name__ == "__main__":
    main()
