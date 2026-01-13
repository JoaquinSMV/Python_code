num1 = float(input("Ingrese el primer numero :"))
Operacion = input("Ingrese la operacion a realizar (+,-,*,/):")
num2 = float(input("Ingrese el segundo numero :"))

match Operacion:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        print(num1 / num2)
    case _ :
        print("Operacion no valida...")