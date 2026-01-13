"""
Aqui explicare un poco lo que vamos a hacer...
"""
import re

registro = ""
contra = ""

while True:
    print("Selecciona una de estas opciones : " + " [ 1 , 2 , 3 ]")
    print("---------- MENU ----------")
    print ("[1] Registrarse." + "\n[2] Iniciar Sesion." + "\n[3] Salir.")
    opciones = input("Selecciona una de las opciones : ")

    match opciones:
        case "1":
            while True:
                registro = input("Ponga un email: ")

                if len(registro) < 3:
                    print("El email debe tener al menos 3 caracteres")
                    continue
                if "@" not in registro:
                    print("El email debe tener @")
                    continue
                if not registro.endswith(".com"):
                    print("El email debe tener .com")
                    continue
                if re.search(r"[!#$%&*?,]", registro):
                    print("El email no puede tener simbolos estraños")
                    continue

                break

                # Ahora validamos contraseña

            while True:

                contra = input("Ponga una contraseña: ")

                if len(contra) < 8:
                    print("La contraseña debe tener al menos 8 caracteres")
                    continue
                if not re.search(r"[A-Z]" , contra):
                    print("La contraseña debe tener al menos una letra mayuscula")
                    continue
                if not re.search(r"[0-9]" , contra):
                    print("La contraseña debe tener al menos un numero")
                    continue
                if not re.search(r"[!@#$%&*?]" , contra):
                    print("La contraseña debe tener al menos un simbolo")
                    continue
                break

            print("Usuario registrado")

        case "2":
            if registro == "" and contra == "":
                print("No hay usuarios registrados. Regístrese primero.")
            else:
                reintentos = 3
                re = input("Introduzca su usuario: ")

                if re != registro:
                    print("Acceso denegado, (usuario no encontrado)")
                else:
                    while reintentos > 0:
                        con = input("Introduzca su contraseña: ")
                        if con == contra:
                            print("Acceso concedido")
                            break
                        else:
                            reintentos -= 1
                            if reintentos > 0:
                                print(f"Contraseña incorrecta. Intentos restantes: {reintentos}")
                            else:
                                print("Demasiados intentos fallidos. Regresando al menú principal.")
                    # el while del menú se repite automáticamente

        case "3":
            print ("Adios :)")
            break  # ← sale del programa

        case _ :
            print ("Opcion no valida")
