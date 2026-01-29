#Pedir 5 sueldos, agregar a la lista y imprimir.

sueldos = []
cont = 0
total = 0
promedio = 0

while cont <= 4:
    temp = float(input("Ingresa el sueldo " + str (cont+1)))
    sueldos.append(temp)
    cont += 1
    total += temp
    
print("Los sueldos son: ", str (sueldos))

promedio = promedio + total / 5

print("El promedio de los sueldos es: ", promedio)

mayor=max(sueldos)
menor=min(sueldos)
print("El sueldo mayor es: ",mayor)
print("El sueldo menor es: ",menor)

#Una vez pedido los sueldos, ademas de pedir la lista, que imprima 
# el promedio de los sueldos, 
# y cual es el sueldo mas bajo y cual es el sueldo mas alto.

