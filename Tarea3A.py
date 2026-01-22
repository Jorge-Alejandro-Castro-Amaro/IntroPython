import math, os

os.system("cls")

print("Calcular el area de una figura:\n1.- Triangulo\n2.- Cuadrado\n3.- Circulo\n4.- Pentagono\n5.- Salir\n")

opcion = int(input("Seleccione alguna de las opciones (1,2,3,4,5): "))

if opcion == 1:
    print ("Haz seleccionado la opcion 1.-Triangulo, porfavor ingresa los datos para calcular la base")
    base = int(input("Ingrese la base del triangulo: "))
    altura = int(input("Ingrese la altura del triangulo: "))
    resultadotri = base * altura
    print ("El área del triangulo es :", resultadotri)
    
if opcion == 2:
    print ("Haz seleccionado la opcion 2.- Cuadrado, porfavor ingresa los datos para calcular la base")
    lado1 = int(input("Ingrese el primer lado del cuadrado: "))
    lado2 = int(input("Ingrese el segundo lado del cuadrado: "))
    resultadocuad = lado1 * lado2
    print ("El área del cuadrado es : ", resultadocuad)
    
if opcion == 3:
    print ("Haz seleccionado la opcion 3.- Circulo, porfavor ingresa los datos para calcular la base")
    radio = int(input("Ingrese el radio del circulo: "))
    pi = 3.1416
    resultadocirc = pi * radio ** 2
    print ("El área del circulo es : ", resultadocirc)
    
if opcion == 4:
    print ("Haz seleccionado la opcion 4.- Pentagono, porfavor ingresa los datos para calcular la base")
    perimetro = int(input("Ingrese el perimetro del pentagono: "))
    apotema = int(input("Ingrese el apotema del pentagono: "))
    resultadopent = (perimetro * apotema) / 2
    print ("El área del pentagono es : ", resultadopent)
    
if opcion == 5:
    print ("Haz seleccionado la opcion 5.- Salir")
    print ("Hasta luego.!")
    exit()
    
