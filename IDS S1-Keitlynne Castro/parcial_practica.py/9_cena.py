platosp=("Hamburguesa","Pizza","Tacos","Pupusas", "Hotdog") #como esta separados por comas no es necesario asignarles un numero
complementos=("Papas fritas", "Alitas de pollo", "Ensalada","Sopa","Lasaña")

#aca lo que me piden es que de el orden en la tupla segun el num que de en el input, no tengo que modificarlas
plato=int(input("")) #pido un numero para asignar el plato
comple=int(input(""))

orden1=platosp[plato-1] #en la lista de platosp pido la posición(numero que me dio en plato)-1 para que me de el que Alvin quiere
orden2=complementos[comple-1]


print(f"El pedido de Alvin es: {orden1} con {orden2}")