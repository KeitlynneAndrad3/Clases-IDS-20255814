from modulo_datos import datos_estudiantes, cursos, inscripciones

""" Al elegir esta opción:
1.	Solicitar carnet, nombre y apellido.
2.	Aplicar todas las validaciones descritas.
3.	Manejar excepciones comunes (ej. entradas vacías, valores invalidos).
4.	Agregar el estudiante al registro solo si todos los campos son válidos.

•	Si se decidió crear un estudiante, los 3 campos deben completarse correctamente.
•	El carnet debe
tener entre 6 y 10 caracteres.
•	El carnet debe ser único.
o	Si ya existe, el sistema debe solicitar otro carnet.
•	Nombre y apellido deben tener mínimo 2 caracteres.
o	Si no cumplen, debe indicarse el error y solicitar el campo nuevamente.
La lista de estudiantes debe estar en modulo_datos.py.
"""

def registar_estudiante (datos_estudiantes):
    print ("REGISTRAR ESTUDIANTE \n")
    while True:
        carnet = input ("Ingrese el carnet (6-10 caracteres): ")
        
        if len(carnet) < 6 or len(carnet) > 10: 
            print ("Carnet invalido")
        else: 
            uwu = False
            for estudiante in datos_estudiantes: 
                if estudiante["Carnet"] == carnet:
                    print ("Carnet ya existente")
                    uwu = True
                    break
            if uwu == False:
                break
 
    while True:
        nombre = input("Ingrese el nombre del estudiante: ")
        if len(nombre) < 2: 
            print ("Nombre invalido")
            
        else: 
            break
        
    while True: 
        apellido = input("Ingrese su apellido: ")
        if len(apellido) < 2: 
            print ("Nombre invalido")
        else: 
            break 
            
    student = {"Carnet" : carnet, 
               "Nombre": nombre, 
               "Apellido": apellido}
    
    datos_estudiantes.append(student)
    
"""[30 puntos] Función inscribir_en_curso()
Al inscribir en un curso:
1.	Solicitar el carnet del estudiante.
2.	Debe permitir escribir la palabra salir para regresar al menú.
3.	Validaciones obligatorias:
o	El carnet debe existir.
o	Si el estudiante ya tiene inscrito el mismo curso, debe indicarse.
4.	Mostrar lista de cursos disponibles.
5.	Solicitar el código del curso.
6.	Si el código no existe, debe solicitarse nuevamente.
7.	Registrar la inscripción como una tupla (carnet, código).
Debe usarse:
•	Bucles
•	Manejo de excepciones
•	Condicionales
•	Funciones
Debe implementarse en modulo_funciones.py."""
    
    
def inscribir_curso(datos_estudiantes, cursos, inscripciones): 
    
    while True:
        existencia = None
        solicitar_carnet = input("Ingrese el carnet del estudiante (o escriba 'Salir'): ")
        
        if solicitar_carnet == "Salir": 
            return
        
        for estudiante in datos_estudiantes: 
            if estudiante["Carnet"] == solicitar_carnet: 
                existencia = solicitar_carnet
                break
        
        if existencia == None: 
            print ("Este carnet no existe, pruebe con otro")
            
        else:
            owo = True 
            for ins in inscripciones: 
                if ins[0] == solicitar_carnet: 
                    print ("Este estudiante ya esta inscrito en un curso")
                    owo = False
            
            if owo == True: 
                break
            
    print ("Los cursos disponibles son: ")
    for x, y in cursos.items(): 
        print (f"\t {x}:{y}")
        
    while True: 
        eleccion = input("Ingrese el código del cursos a inscribir (o escribe 'Salir'): ")
        if eleccion == "Salir": 
            return
        
        else: 
            try: 
                print (f"Te inscribiste en el curso de {cursos[eleccion]}")
                break
            except: 
                print ("No hay cursos con ese código")
        
    inscribir = (solicitar_carnet, eleccion)
    inscripciones.append(inscribir)
    
"""[30 puntos] Función generar_reporte()
Si no hay inscripciones, debe indicarse y regresar al menú.
Caso contrario, debe mostrarse un submenú:
•	PY
•	JS
•	BD
•	SE
•	Estudiantes sin inscripción
Según la opción:
Si selecciona un curso:
•	Mostrar lista de carnets inscritos en dicho curso.
•	Si no hay ninguno, mostrar mensaje correspondiente.
Si selecciona la opción "Estudiantes sin inscripción":
•	Mostrar todos los estudiantes que no aparecen en la lista de inscripciones."""


def generar_reporte(inscripciones, datos_estudiantes): 
    if inscripciones == []: 
        print ("No hay inscripciones")
        return
    
    while True: 
        a = input("PY, JS, BD, SE, Alumnos sin inscribir (escriba '5' para esta opción), Salir")
        
        if inscripciones == []: 
            print ("No hay inscripciones")
        
        if a.upper() == "PY": 
            lista = []
            for inscripcion in inscripciones: 
                if inscripcion[1] == "PY":
                    print (inscripcion[0])
                    lista.append(inscripcion)
                
            if lista == []: 
                print ("No hay alumnos inscritos en este curso")
                
        elif a.upper() == "JS": 
            lista = []
            for inscripcion in inscripciones: 
                if inscripcion[1] == "JS":
                    print (inscripcion[0])
                    lista.append(inscripcion)
            if lista == []: 
                print ("No hay alumnos inscritos en este curso")
        
        elif a.upper() == "BD": 
            lista = []
            for inscripcion in inscripciones: 
                if inscripcion[1] == "BD":
                    print (inscripcion[0])
                    lista.append(inscripcion)
            if lista == []: 
                print ("No hay alumnos inscritos en este curso")
        
        elif a.upper() == "SE": 
            lista = []
            for inscripcion in inscripciones: 
                if inscripcion[1] == "SE":
                    print (inscripcion[0])
                    lista.append(inscripcion)
            if lista == []: 
                print ("No hay alumnos inscritos en este curso")
        
        elif a.upper() == "5".upper(): 
            lista = []
            contador = 0
            
            for inscripcion in inscripciones: 
                a = inscripcion[0]
                lista.append(a)
                
            for student in datos_estudiantes: 
                if student["Carnet"] not in lista: 
                    print (student["Carnet"])
                    contador += 1
                    
            if contador == 0: 
                print ("Todos los estudiantes estan inscritos")
                
        elif a.upper() == "Salir".upper(): 
            break 
                