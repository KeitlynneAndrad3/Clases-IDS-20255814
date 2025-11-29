from materias import agregar_materia, ver_materias
from actividades import registrar_actividad, ver_actividades
from asistencia import registrar_inasistencia
from modificar import modificar_actividad

def menu_sistema(usuario):
    while True:
        print("\n--- MENÚ DEL SISTEMA ---")
        print("1. Añadir materia")
        print("2. Ver materias")
        print("3. Registrar actividad")
        print("4. Ver actividades de una materia")
        print("5. Modificar actividad")
        print("6. Registrar inasistencia")
        print("7. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            agregar_materia(usuario)
        
        elif opcion == "2":
            ver_materias(usuario)
            
        elif opcion == "3":
            registrar_actividad(usuario)

        elif opcion == "4":
            ver_actividades(usuario)
            
        elif opcion == "6":
            registrar_inasistencia(usuario)
        
        elif opcion == "5":
            modificar_actividad(usuario)
            
        elif opcion == "7":
            break
        else:
            print("Opción inválida.")

