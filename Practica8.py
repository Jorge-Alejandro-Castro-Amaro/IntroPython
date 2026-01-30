import os

os.system("cls")


numero = int(input("Ingrese un número para multiplicar: "))

for i in range(1, 11):
    print(str(numero) + "x" + str(i) + " = " + str(numero * i))