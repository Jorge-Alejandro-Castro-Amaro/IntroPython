import math, os

os.system("cls")

num = int(input("Ingrese un numero del 1 al 100: "))

while num < 1 or num > 100: 
    print("Numero invalido, intentalo nuevamente")
    num = int(input("Ingrese un numero del 1 al 100: "))

print("Numero valido, su numero es: ", num)
    
binario = ""

if num == 0:
    binario = "0"
else:
    while num > 0:
        residuo = num % 2
                    
        binario = str(residuo) + binario
                    
        num = num // 2
                    
print("El codigo binario es: ", binario) 
