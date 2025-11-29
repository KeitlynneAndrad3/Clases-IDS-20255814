clientes_info = []
servicios = {"WD": "Desarrollo Web", "DS": "Ciencia de datos", "ML": "Machine Learning aplicado", "API": "Desarrollo de APIs Empresariales"}
servicios_contratados = []
#WD	Desarrollo Web
#DS	Ciencia de Datos
#ML	Machine Learning Aplicado
#API	Desarrollo de APIs Empresariales


#Funciones

def validar_dui(clientes_info):
    client = {}
    dui = input("Ingrese el número de DUI (con guión):")
    
    if len(dui) != 10  : 
        print ("Dui invalido")
        return
        
    for clientes in clientes_info: 
        if clientes["DUI"] == dui: 
            print ("Este DUI ya existe")
            return
            
    nombre = input("Ingrese su nombre: ")
    
    #validavion
    try: 
        int(nombre)
        print ("Opción no valida")
        return
    
    except: 
        pass
        
    if len(nombre) < 2: 
        print ("Nombre invalido")
        return
        
    apellido = input("Ingrese su apellido: ")
    
    try: 
        int(apellido)
        print ("Opción no valida")
        return
    
    except: 
        pass
        
    if len(apellido) < 2: 
        print ("Apellido invalido")
        return
    
    client["DUI"] = dui
    client ["Nombre"] = nombre
    client ["Apellido"] = apellido
    
    clientes_info.append(client)
    
def contratar_servicio(clientes_info, servicios, servicios_contratados): 
    diccionario = {}
    print ("Cotratar Servicio")
    
    while True:
        solicitud_dui = input("Ingrese el DUI del cliente (si desea salir, escriba la palabra 'Salir'): ")
        
        if solicitud_dui == "Salir":
            return

        tiene_contrato = False
        for contratacion in servicios_contratados: 
            if contratacion["DUI"] == solicitud_dui: 
                tiene_contrato = True
                break 
        
        if tiene_contrato:
            print ("Este cliente ya tiene un servicio contratado")
            
        else:
            momento = None
            for cliente in clientes_info: 
                if cliente["DUI"] == solicitud_dui:
                    momento = solicitud_dui
            
            if momento == None: 
                print ("Ese DUI no existe")
            else:
                break 
    
    print ("Los servicios disponibles son: ")
    for x, y in servicios.items():
        print (x, ":", y)
    
    while True: 
        service = input("Ingrese el código del servicio a solicitar")
        try: 
            print (f"Contraras el servicio de {servicios[service]}")
            break
        except KeyError: 
            print ("No hay codigos con esa clave")
    
    diccionario["DUI"] = solicitud_dui
    diccionario["Servicio"] = service
    servicios_contratados.append(diccionario)
        
def mostrar_contrataciones (clientes_info, servicios_contratados): 
    if servicios_contratados == []: 
        print ("No hay servicios contratados")
        return
    
    while True: 
        a = input("1. WD, 2. DS, 3. ML, 4. API, 5. No contratados (Elija el número de opción)")
        if a == "1": 
            for servicio in servicios_contratados:
                lista = [] 
                if servicio["Servicio"] == "WD": 
                    print (f"- {servicio["DUI"]}")
                    lista.append(servicio)
                
                if lista == []: 
                    print ("Nadie ha contratado ese servicio")
                         
            break 
        
        elif a == "2": 
            lista = []
            for servicio in servicios_contratados: 
                if servicio["Servicio"] == "DS": 
                    print (f"- {servicio["DUI"]}")
                    lista.append(servicio)
                    
            if lista == []: 
                    print ("Nadie ha contratado ese servicio")
                    
            break 
            
        elif a == "3": 
            lista = []
            for servicio in servicios_contratados: 
                if servicio["Servicio"] == "ML": 
                    print (f"- {servicio["DUI"]}")
                    lista.append(servicio)
                
            if lista == []: 
                    print ("Nadie ha contratado ese servicio")
                    
            break   
         
        elif a == "4": 
            lista = []
            for servicio in servicios_contratados: 
                if servicio["Servicio"] == "API": 
                    print (f"- {servicio["DUI"]}")
                    lista.append(servicio)
                    
            if lista == []: 
                    print ("Nadie ha contratado ese servicio")
            break
                    
        elif a == "5": 
            print("\nClientes registrados SIN servicios contratados:")
            
            duis_con_contrato = []
            for s in servicios_contratados:
                duis_con_contrato.append(s["DUI"])
            
            contador_sin_contrato = 0
            for cliente in clientes_info:
                if cliente["DUI"] not in duis_con_contrato:
                    print(f"- {cliente['Nombre']} {cliente['Apellido']} (DUI: {cliente['DUI']})")
                    contador_sin_contrato += 1
            
            if contador_sin_contrato == 0:
                print("Todos los clientes registrados tienen al menos un servicio.")
            break
        else: 
            print ("Opción no valida")

estado = True
while estado: 
    opcion = input("""Elija la opción
(1: Crear Cliente)
(2: Contratar servicio)
(3: Lista clientes por servicio)
(4: Salir)
Porfavor, digite uno de estos números: """)
    if opcion == "4": 
        print ("Gracias por usar nuestro sistema")
        estado = False
    elif opcion == "1": 
        validar_dui (clientes_info)
    elif opcion == "2": 
        contratar_servicio (clientes_info, servicios, servicios_contratados)
    elif opcion == "3": 
        mostrar_contrataciones (clientes_info, servicios_contratados)
    else: 
        print ("Opcion no valida")
    a = input("Presione enter para continuar: ")