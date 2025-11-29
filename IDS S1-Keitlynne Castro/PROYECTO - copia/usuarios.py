from menu import menu_sistema

usuarios = []

def crear_usuario(usuarios):
    print("\t Crear Usuario ")
    nombre = input("Ingresa tu primer nombre y apellido: ").title()
    carnet = input("Ingresa tu carnet (8 dígitos): ")

    if len(carnet) != 8 or not carnet.isdigit():
        print("Carnet inválido.")
        return

    for u in usuarios:
        if u["carnet"] == carnet:
            print("Este carnet ya existe.")
            return
    nuevo_usuario = {
        "nombre": nombre,
        "carnet": carnet,
        "materias": []
    }
    usuarios.append(nuevo_usuario)
    
    print("Usuario registrado con éxito.")
    

def entrar_sistema(usuarios):
    print("\t Iniciar ")
    carnet = input("Ingresa tu carnet: ")
    if len(carnet) != 8 or not carnet.isdigit():
        print("Carnet inválido.")
        return
    else:
        for u in usuarios:
            if u["carnet"] == carnet:
                print(f"Bienvenido {u['nombre']}")
                menu_sistema(u)
                