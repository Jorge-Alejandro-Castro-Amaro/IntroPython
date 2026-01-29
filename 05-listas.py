"""
Las listas:

Una lista es una estructura dd datos que permite almacenar varios valores
en una sola variable .

Las listas pueden contener datos del mismo o de distinto tipo y son mutables
(Se pueden modificar). 
"""
lista2=[]
numeros = [1,2,3,4,5]
print(numeros)
nombres = ["Ana", "Luis", "Carlos"]
print (nombres)
mezcla = [10, "Hola", 3.5, True]
print (mezcla)

print(nombres[1])
print("~-----------------------------~")
print(type(mezcla)) #type: para conocer que tipo de dato es
#Anade elementos a la lsita
print(nombres)
nombres[1]="Pedro"

print(nombres)

nombres.append("Juan")

print(nombres)

print(lista2)

lista2.append("1")
lista2.append("5")
lista2.append("7")
print(lista2)