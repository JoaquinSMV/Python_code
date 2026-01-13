"""
Crea un script que:

Pida al usuario tres notas.
Calcule el promedio.
Introduzca un error lógico en el cálculo (como en el ejemplo anterior).
Usa IntelliJ en modo depuración para encontrar y corregir el error.
Añade un docstring al inicio explicando qué hacía mal el programa y cómo se corrigió.

El error que se pide explicar era que el promedio sin parentesis hace primero la (/) y despues suma con el resto por eso daria
un error logico...

"""

# Pedir al usuario tres notas
nota1 = float(input("Introduce la primera nota: "))
nota2 = float(input("Introduce la segunda nota: "))
nota3 = float(input("Introduce la tercera nota: "))

#Calculamos el promedio

# Este seria el error logico : promedio = nota1 + nota2 + nota3 / 3

promedio = (nota1 + nota2 + nota3) / 3
