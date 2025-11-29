#Aca estara todo el menu y se llamara a las funciones
import nmodulo_funciones as mf

while True:
    print("""Beinvenido al sistema
          1.Registrar estudiante
          2.Inscribir en curso
          3.Generar reportes
          4.Salir""")
    opcion=input("Elija su opcion(1-4): ")
    
    if opcion=="1":
        mf.registro_estudiantes()  
    elif opcion=="2":
        mf.inscribir_curso()
    elif opcion=="3":
        mf.generar_reporte()
    elif opcion=="4":
        print("Gacias por usar nuestro sistema. Bye")
        break
    else:
        print("Opcion no valida")
        