"""#vamos a proceder a atender pedidos de pizza

def ordenar_pizza(ingrediente1, ingrediente2): 
    "vamos a imprimir su orden"
    print(f"Usted ha ordenado una pizza de :")
    print(f"{ingrediente1}")
    print(f"{ingrediente2}")
    
#llamamos a la funcion
ordenar_pizza("jamón", "piña")"""

#ahora con args
def ordenar_pizza_args(size,masa, *ingredientes): #* sirve para indicar que se van a recibir varios argumentos
     "vamos a imprimir su orden"
     print(f"Usted ha ordenado una pizza {size} de masa {masa} de:")
     for i in ingredientes:
         print(f"\t- {i}") #- sirve para hacer una lista y \t para hacer una tabulacion

#llamamos a la funcion
ordenar_pizza_args("grande", "delgada", "jamón","piña") #los parametros de tipo args van al final