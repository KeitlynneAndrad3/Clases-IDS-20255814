#String , tupla (no se pueden modificar) y listas [se pueden modificar, puede haber una lista
# sin elementos, numeros y letras] }listas

lista = [1,2,"tres", ["ene","feb","mar"]]
print(len(lista))
print(lista)
print(lista[2][2:]) #dentro de la lista hay dos colecciones, "tres" tiene 4 elementos 
#esto devuelve "es" si tres no tiene comillas da error porq lo buscaria como una variable o un objeto

#a de marzo 

print(lista[3][2][1]) #dentro de lista principal se accede a la lista pequeña 3 y dentro de esta quiero
#que tome el segundo valor (desde 0) y en este quiero la a que es el 1 de la lista


numeros= ["uno", "dos", "tres"] #tengo 4 colecciones, la primera es numeros y dentro de ella 3 de texto
numeros= numeros+["cuatro", "cinco","seis"] #la modifico y agrego

print(numeros)