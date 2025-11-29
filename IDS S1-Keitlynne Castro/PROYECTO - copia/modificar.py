def modificar_actividad(usuario):
    print("\n--- MODIFICAR ACTIVIDAD ---")
    
    codigo = input("Ingresa el código de la materia: ").upper()

    # Buscar materia
    materia = None
    for m in usuario["materias"]:
        if m["codigo"] == codigo:
            materia = m
            break

    if materia is None:
        print("No existe una materia con ese código.")
        return

    # Verificar si tiene actividades
    if len(materia["actividades"]) == 0:
        print("Esta materia no tiene actividades registradas.")
        return

    # Mostrar actividades
    print(f"\nActividades de {materia['nombre']}:")
    for i, a in enumerate(materia["actividades"], 1):
        print(f"{i}. {a['nombre']} | Nota: {a['nota']} | Ponderación: {a['porcentaje']}%")

    # Elegir actividad
    num = int(input("\nElige el número de la actividad que deseas modificar: "))
    if num < 1 or num > len(materia["actividades"]):
        print("Número inválido. No existe esa actividad.")
        return

    actividad = materia["actividades"][num - 1]


    # Elegir qué modificar
    print("\n¿Qué deseas modificar?")
    print("1. Nombre")
    print("2. Nota")
    print("3. Ponderación")
    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        nuevo = input("Nuevo nombre: ")
        actividad["nombre"] = nuevo.title()

    elif opcion == "2":
        try:
            nueva_nota = float(input("Nota obtenida (0 - 10): "))
        except ValueError:
            print("La nota debe ser un número.")
            return
        if nueva_nota < 0 or nueva_nota > 10:
            print("Nota fuera de rango.")
            return
        actividad["nota"] = nueva_nota

    elif opcion == "3":
        try:
            nueva_pond = float(input("Ponderación en porcentaje (ej. 20): "))
        except ValueError:
            print("La ponderación debe ser un número.")
            return

        if nueva_pond <= 0 or nueva_pond > 100:
            print("Ponderación inválida.")
            return
        actividad["porcentaje"] = nueva_pond

    else:
        print("Opción no válida.")
        return

    print("\nActividad modificada con éxito.")
