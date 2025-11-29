from modulo_funciones import registar_estudiante, inscribir_curso, generar_reporte
from modulo_datos import datos_estudiantes, cursos, inscripciones

while True: 
    opcion = input("""(1:Registrar estudiantes)
(2:Inscribir en curso)
(3:Generar reportes)
(4:Salir)
Elija una de esatas opcioes (número): """)

    if opcion == "4": 
        break
    elif opcion == "1": 
        registar_estudiante(datos_estudiantes)
    elif opcion == "2": 
        inscribir_curso(datos_estudiantes, cursos, inscripciones)
    elif opcion == "3": 
        generar_reporte(inscripciones, datos_estudiantes)
 