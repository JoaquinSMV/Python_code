"""
b1_8_tabla_multiplicar.py

Este programa pide al usuario un número entero y muestra por pantalla
su tabla de multiplicar del 1 al 10.
"""

# Pedir al usuario que introduzca un número por el cual se hara la tabla de multiplicar

numero = int(input("Introduce un número: "))

# Te dice la tabla elegida

print(f"\nTabla de multiplicar del {numero}:")

# Generar y mostrar la tabla de multiplicar del 1 al 10

for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
