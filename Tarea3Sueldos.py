import math, os

os.system("cls")

sueldo = int(input("Porfavor ingrese su sueldo: "))

if sueldo < 1000:
    impuestos = 0
    
else:
    if sueldo <= 2000:
        impuestos = sueldo * .10
    
    else:    
        impuestos = sueldo * .20

total_neto = sueldo - impuestos
print ("Tu sueldo total es de:", total_neto)
