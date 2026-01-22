import math, os

os.system("cls")

'''Hacer un programa que permita pedir 5 calificaciones, despues de pedirla, imprimir el promedio de esas 5 calificaciones
'''

contador = 1
suma = 0

while contador <= 5: 
    calif = float(input("Ingrese su calificacion: "))
    suma = suma + calif
    contador = contador + 1
    promedio = suma/5
    
    print("Su promedio es de: ", promedio)
    
    
    
    
    