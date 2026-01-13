lista = ["Ana" , "Javi" , "Jesus" , "Carmen" , "Paula"]

for nombre in lista: #Con esto recorreremos la lista
    if nombre.startswith("A"): #Si el nombre empieza por A se salta y no se mostrara en el resultado
        continue # Salta al siguiente elemento de la lista
    print(nombre)