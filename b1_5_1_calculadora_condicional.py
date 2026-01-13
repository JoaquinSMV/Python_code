num1 = float(input("Introduzca el primer numero:"))
Operacion = input("Introduzca la operacion a realizar (+,-,*,/):")
num2 = float(input("Introduzca el segundo numero:"))


if Operacion == "+":
    print(num1 + num2)
elif Operacion == "-":
    print(num1 - num2)
elif Operacion == "*":
    print(num1 * num2)
elif Operacion == "/":
    print(num1 / num2)
else:
    print("Operacion no valida introduzca una de estas (+,-,*,/)")
