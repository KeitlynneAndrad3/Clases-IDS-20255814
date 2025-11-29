
def registrar_inasistencia(usuario):
    print("\n--- REGISTRAR INASISTENCIA ---")
    codigo = input("Ingresa el código de la materia: ").upper()

    for materia in usuario["materias"]:
        if materia["codigo"] == codigo:
            
            # Pedir fecha opcional
            print("\nIngrese la fecha de inasistencia:")

            fecha_manual = input("Fecha de inasistencia: ").strip()


            materia["inasistencias"].append(fecha_manual)
            print(f"Inasistencia registrada el {fecha_manual} para {materia['nombre']}")
            return
    
    print("❌ No existe una materia con ese código.")
