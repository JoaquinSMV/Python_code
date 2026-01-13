user = input("Introduce un nombre:")
number = int(input("Hola " + user + " introduce un numero: "))

while number >= 0:
    print(f"Numero restante: {number}")
    number -= 1