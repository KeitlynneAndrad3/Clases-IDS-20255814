from usuarios import crear_usuario, entrar_sistema

usuarios = [{
    "nombre": "Walter",
    "carnet": "20255880",
    "materias": []
}]

def menu_principal():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Crear usuario")
        print("2. Entrar al sistema")
        print("3. Salir\n")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            crear_usuario(usuarios)

        elif opcion == "2":
            entrar_sistema(usuarios)

        elif opcion == "3":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida.")

menu_principal()
