def generar_codigo_materia(usuario):
    numero = len(usuario["materias"]) + 1
    return f"M{numero:03d}"


def agregar_materia(usuario):
    print("---- Registrar Materia ----")
    nombre_materia = input("Nombre de la materia: ").title()

    # Validar que no esté repetida
    for m in usuario["materias"]:
        if m["nombre"] == nombre_materia:
            print("Esta materia ya está registrada.")
            return

    codigo = generar_codigo_materia(usuario)

    nueva_materia = {
        "codigo": codigo,
        "nombre": nombre_materia,
        "actividades": [],  # aquí guardaremos notas y porcentajes
        "inasistencias": []
    }

    usuario["materias"].append(nueva_materia)
    print(f"Materia '{nombre_materia}' registrada con código {codigo}.")
    

def ver_materias(usuario):
    print("\n--- TUS MATERIAS ---")

    if len(usuario["materias"]) == 0:
        print("No tienes materias registradas.")
        return

    for m in usuario["materias"]:
        print(f"\n📘 {m['nombre']} ({m['codigo']})")

        # --- INASISTENCIAS ---
        total_inasistencias = len(m["inasistencias"])
        total_clases = 30
        max_inasistencias = total_clases * 0.20  # solo puedes faltar el 20%
        restantes = max_inasistencias - total_inasistencias

        print(f"   - Inasistencias: {total_inasistencias}")
        print(f"   - Puedes faltar aún: {restantes:.0f} clases")

        if m["inasistencias"]:
            print("   - Fechas de inasistencias:")
            for fecha in m["inasistencias"]:
                print(f"       * {fecha}")

        # --- ACTIVIDADES ---
        if len(m["actividades"]) == 0:
            print("   - No hay actividades registradas.")
        else:
            print("   - Actividades:")
            for a in m["actividades"]:
                print(f"\t* {a['nombre']} | Nota: {a['nota']} | Ponderación: {a['porcentaje']}%")
                
    # --- PROMEDIO DE LA MATERIA ---
    if len(m["actividades"]) > 0:
        suma_ind = 0
        suma_grup = 0

        for a in m["actividades"]:
            aporte = (a["nota"] * a["porcentaje"]) / 100

            if a["tipo"] == 1:   
                suma_ind += aporte
            elif a["tipo"] == 2: 
                suma_grup += aporte
                    
        promedio_individual = suma_ind
        promedio_grupal = suma_grup  # <-- para mostrarlo también

        # --- AQUI VIENE LA REGLA ---
        if promedio_individual >= 6:
            promedio_final = suma_ind + suma_grup
        else:
            print("   ⚠ No se promedio actividades grupales porque:")
            print("     1. Tu promedio individual es menor a 6.")
            print("     2. No hay actividades grupales registradas.")

            promedio_final = suma_ind  # solo individuales

        # ---- Mostrar resultados ----
        print(f"   - Promedio individual: {promedio_individual:.2f}")
        print(f"   - Promedio grupal: {promedio_grupal:.2f}")
        print(f"   - Promedio final (con regla de 6): {promedio_final:.2f}")

    else:
        print("   - Promedio total de la materia: N/A")
