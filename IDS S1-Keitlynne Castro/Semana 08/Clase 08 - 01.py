# Bucle finito: for cierto numero de veces depende de los elementos, es para colecciones (string, listas, tuplas, etc)
#If incluye else y elif

"""numeros=[1,2,3,4] #un bucle for se repetiria 4 veces
palabra="Aulas"
#print(len(numeros))
for x in palabra:
    print("Hola")
    
dias=["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado", "Domingo"]
for x in dias[2]: #imprime cada una de las letras de dias en su tercera posicion (Miercoles)    
    print(x) #imprime cada elemento de la lista dias
    
#para cada bucle for necesitas unas coleccion que se pueda recorrer
    
for x in dias:    
    print(x[:2]) #para que tome solo las dos primeras letras de cada dia, x es una coleccion 
    
#FUNCION RANGE
#range(inicio, fin, paso-salto) te construye una lista, para acceder a ella usas un bucle for
#si no se pone el inicio, empieza en 0
#el fin no se incluye

for i in range(10):
    print(i)
    
personas=["Ana","Luis","Luisa"]
for p in personas:
    for l in p:
        print(l)
        
#ejercicio
Valores=[[1,3,6],[2,7,4],[6,5,9],[1,10,20]]
mayores=[]
minimo=int(input("Ingrese un numero minimo: "))
for v in Valores:
    for valorcito in v:
        if valorcito>minimo:
            mayores.append(valorcito)
    #numeros_mayores=max(v)
    #mayores.append(numeros_mayores)
    
    print(mayores)
    
#FUNCION WHILE: mientras que, se repite hasta que una condicion deje de cumplirse, puede repetirse infinitamente

inicio=0
maximo=5

while inicio<maximo:
    print("Saludo")
    inicio=inicio+1"""


#############
presupuesto=1000
gasto=0
while gasto <= presupuesto:
    compra=float(input("Digite el valor de compra: "))
    #gasto=gasto+compra
    gasto += compra  #es lo mismo que la linea de arriba
    print(gasto) #se detiene cuando el gasto es mayor al presupuesto
    

    
    
