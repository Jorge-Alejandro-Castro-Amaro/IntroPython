"""
crear un programa que permita comparar las edades de dos personas, las personas se deben pedir al usuario
si la primera persona es mayor a la segunda, imprimir "la primera persona es mayor "
si la segunda persona es mayor que la primera, imprimr "la segunda persona es mayor"
si las edades son iguales, imprimir "las dos personas tienen la misma edad"
"""
#Tarea1.py

edad1 = int(input("Ingrese la edad de la 1era persona: "))
edad2 = int(input("Ingrese la edad de la 2da persona: "))

if edad1 > edad2:
    print("La primera persona es mayor")
else:
    if edad1 < edad2:
        print("La segunda persona es mayor")
    else:
        print("Las dos personas tienen la misma edad")