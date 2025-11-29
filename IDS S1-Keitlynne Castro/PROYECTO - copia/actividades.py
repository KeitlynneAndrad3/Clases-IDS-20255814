def buscar_materia_por_codigo(usuario, codigo):
    for materia in usuario["materias"]:
        if materia["codigo"] == codigo:
            return materia
    return None


def registrar_actividad(usuario):
    print("---- Registrar Actividad ----")

    # Pedir código de la materia
    codigo = input("Ingrese el código de la materia (ej. M001): ").upper()

    materia = buscar_materia_por_codigo(usuario, codigo)

    if materia is None:
        print("No se encontró una materia con ese código.")
        return

    print(f"Materia seleccionada: {materia['nombre']}")

    # Pedir datos de la actividad
    nombre_act = input("Nombre de la actividad: ").title()

    try:
        nota = float(input("Nota obtenida (0 - 10): "))
    except ValueError:
        print("La nota debe ser un número.")
        return

    if nota < 0 or nota > 10:
        print("Nota fuera de rango.")
        return

    try:
        porcentaje = float(input("Ponderación en porcentaje (ej. 20): "))
    except ValueError:
        print("La ponderación debe ser un número.")
        return

    if porcentaje <= 0 or porcentaje > 100:
        print("Ponderación inválida.")
        return
    
    try:
        tipo = int(input("Tipo de actividad (1 = Individual, 2 = Grupal): "))
    except ValueError:
        print("Debes ingresar 1 o 2.")
        return

    if tipo not in (1, 2):
        print("Tipo inválido, debe ser 1 o 2.")
        return
    
    nueva_act = {
        "nombre": nombre_act,
        "nota": nota,
        "porcentaje": porcentaje,
        "tipo": tipo
    }

    materia["actividades"].append(nueva_act)

    print(f"Actividad '{nombre_act}' registrada correctamente.")


def ver_actividades(usuario):
    print("---- Ver Actividades ----")

    codigo = input("Ingrese el código de la materia: ").upper()

    materia = buscar_materia_por_codigo(usuario, codigo)

    if materia is None:
        print("No se encontró esa materia.")
        return

    print(f"Actividades registradas en: {materia['nombre']}")

    if len(materia["actividades"]) == 0:
        print("No hay actividades registradas aún.")
        return

    for act in materia["actividades"]:
        print("\t\n--------------------------")
        print(f"\tActividad: {act['nombre']}")
        print(f"\tTipo (1. Individual | 2. Grupal): {act['tipo']}")
        print(f"\tNota: {act['nota']}")
        print(f"\tPonderación: {act['porcentaje']}%")
        print("--------------------------")
