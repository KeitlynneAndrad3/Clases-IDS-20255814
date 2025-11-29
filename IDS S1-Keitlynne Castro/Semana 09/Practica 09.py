clientes = []
productos = []
pedidos = []

menu=True
While menu:
    opcion = input("""Elija la opción:
    (1: Mostrar productos)
    (2: Registrar nuevo producto)
    (3: Registrar nuevo cliente)
    (4: Mostrar clientes)
    (5: Registrar pedido)
    (6: Mostrar pedidos del día)
    (7: Mostrar categorías)
    (8: Salir):""")
    
    if opcion=="8":
        menu=False
        
    elif opcion == "1":  # Mostrar productos
        if productos == []:
            print("Aún no hay productos ingresados.")
        