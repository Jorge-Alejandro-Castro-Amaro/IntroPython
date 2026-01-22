import math, os

os.system("cls")

'''Hacer un programa que permita pedir 5 calificaciones, despues de pedirla, imprimir el promedio de esas 5 calificaciones
'''

suma = 0
a = int(input("Ingresa un numero diferente de cero para continuar o cero para salir:"))

while a != 0:
    
    a = int(input("Ingrese otro numero (0 para salir): "))
    suma += a

print("La suma final es: ", suma)
    
    
    