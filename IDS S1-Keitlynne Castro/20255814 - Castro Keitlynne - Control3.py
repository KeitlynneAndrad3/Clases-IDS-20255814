#Control 3 - Keitlynne Castro
# aplicación para una cafetería (platos y pedidos)

# 1 Configuración inicial
agente = "encargado"
platillo = []
precios = []

# 2 Ingreso
while True:
    ingreso = input("Ingrese el nombre del agente: ")
    if ingreso.lower() == agente.lower():
        print("Bienvenido")
        break
    else:
        print("Agente no registrado")
        print("Favor ingrese el nombre del agente:")
        
# 3 Gestión del menu principal
gestion_menu=True

while gestion_menu:
    eleccion=int(input("1.Creación de platillos 2.Consulta de platillos y precios 3.Colocar un pedido. 4.Salir: "))

    # 7 Salir
    if eleccion==4:
        gestion_menu=False 
        print("Gracias por usar el sistema")
        
    # 4 Creación de platillos
    elif eleccion==1:
            platillo.append(input("Ingrese el nombre del platillo a crear: "))
            precios.append(input("Ingrese el precio del platillo a crear: "))
            print("Se agrego el platillo")
       
 # 5 Consulta
    elif eleccion==2:
        if len(platillo)==0:
            print("Actualmente no hay platillos ingresados")
        else:
            for a in range(len(platillo)):
                print(f"{platillo[a].capitalize()}: ${precios[a]}")
                
 # 6 Colocar un pedido
    elif eleccion==3:
        if len(platillo)==0:
            print("Actualmente no hay platillos ingresados")
        else:
            pedido=input("Indique el nombre del platillo para su orden:")
            if pedido.capitalize() in platillo:
                indice_pedido=platillo.index(pedido.capitalize())
                indice_precio=precios.index(precios[indice_pedido])
                print(f"Usted ha elegido {platillo[indice_pedido]} con un precio de ${precios[indice_precio]}")
    
    #Para que no se ingrese un numero no valido
    else:
        print("Opción no válida")