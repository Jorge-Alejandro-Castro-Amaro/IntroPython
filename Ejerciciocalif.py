import math, os

os.system("cls")

'''Hacer un programa que permita pedir 5 calificaciones, despues de pedirla, imprimir el promedio de esas 5 calificaciones
'''


calif1 = int(input("ingrese su calificion: "))
calif2 = int(input("ingrese su calificion: "))
calif3 = int(input("ingrese su calificion: "))
calif4 = int(input("ingrese su calificion: "))
calif5 = int(input("ingrese su calificion: "))

promedio = (calif1 + calif2 + calif3 + calif4 + calif5) / 5

print("Su promedio es de: ", promedio)