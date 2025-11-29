#aca definiremos cada una de las funciones

#importamos el modulo de datos ya que ahi se encuentran las listas y demas

import nmodulo_datos as md 

def registro_estudiantes(): #primera funcion
    """validara y registra estudiantes"""
    while True:
        carnet=input("Ingrese su carnet: ")
        largo_carnet=len(carnet)
        existe=False #pregunta
        for estud in md.lista_estudiante:
            if estud["carnet"]==carnet:
                existe=True #se valida que existe el estudiante por su carnet
        if largo_carnet>=6 and largo_carnet<=10 and existe==False: #las condiciones de largo y que no exista
            break 
        else:
            print("El carnet no tiene el largo requerido o existe en el sistema")
            
    while True:
        nombre=input("Digite su nombre: ")
        largo_nombre=len(nombre)
        if largo_nombre>=2:
            break #se rompe el ciclo porque se valida
        else:
            print("El nombre no cumple con el largo")
            
    while True:
        apellido=input("Digite el apellido: ") 
        largo_apellido=len(apellido)
        if largo_apellido>=2:
            break
        else:
            print("El apellido no tiene el largo requerido")
    
    md.lista_estudiante.append({ #se agrega como diccionario a la lista
        "carnet":carnet,
        "nombre":nombre,
        "apellido":apellido   
    })
print(md.lista_estudiante)

def inscribir_curso():  # segunda función 
    """Inscripción en un curso"""

    while True:
        # para que pueda salir
        carnet_es = input("Ingresa tu carnet o pon 'salir' para regresar al menú: ")

        if carnet_es.lower() == "salir":
            return #pra regresar al menu principal

        # verificar carnet
        existe = False
        for estu in md.lista_estudiante: #para verificar que existe o no 
            if estu["carnet"] == carnet_es:
                existe = True
                break #se encontro el carnet
        if not existe:
            print("El carnet no existe")
            return #sin esto sigue dando lo demas
        
        #cursos disponibles
        print("Cursos disponibles") 
        for cod, nom in md.cursos_disponibles:
            print(f"{cod}-{nom}")
        
        #pedir codigo para validar curso
        while True:
            codigo=input("Ingrese el codigo del curso (ej.PY)").upper()
            
            #validar si el curso existe
            curso_valido=False
            for cod, nom in md.cursos_disponibles:
                if cod==codigo:
                    curso_valido=True
                    break
                
            if not curso_valido:
                print("Ese codigo no es valido para los cursos")
                return
                
            
        #validar si ya esta inscrito
            ya_inscrito=False
            for ins in md.inscripciones:
                if ins[0]==carnet_es and ins[1]==codigo:
                    ya_inscrito=True
                    break
            if ya_inscrito:
                print("El estudiante ya esta inscrito en el curso")
                return
            
                
            
            #registrar inscripcion
            md.inscripciones.append((carnet_es,codigo))
            print("Incripcion realizada")
            return
        
def generar_reporte():
    """generar reportes de inscripciones"""
    
    #si no hay inscripciones terminar
    if len(md.inscripciones)==0:
        print("No hay inscripciones aun")
        return
    
    #submenu
    print("Reportes disponibles")
    print("""
          1.PY,
          2.JS,
          3.BD,
          4.SE
          5. Estudiantes sin inscripcion""")
    
    opcion=input("Seleccione una opcion(1-5): ")
    
    """if opcion in md.cursos_disponibles:
        print(f"Estudiantes inscritos en", opcion)"""#otra forma
    
    if opcion in ["1","2","3","4"]: 
        codigos={
            "1":"PY",
            "2":"JS",
            "3":"BD",
            "4":"SE"
        }   
        codigo_curso=codigos[opcion]  
        print(f"Los estudiantes inscritos son {codigo_curso}") 
        
        #Buscar inscritos en el curso
        inscritos=[]
        for carnet, cod in md.inscripciones:
            if cod==codigo_curso:
                inscritos.append(carnet)
                
        #resultados
        if len(inscritos)==0:
            print("No hay estudiantes inscritos")
        else:
            for c in inscritos:
                print(f"{c}")
                
        return
    
        #estudiantes sin inscripcion
    elif opcion=="5":
        print("Estudiantes no inscritos: ")
        for est in md.lista_estudiante:
            esta=False
            for ins in md.inscripciones:
                if ins[0]==est["carnet"]: #en la o es el carnet en la lista inscripciones
                    esta=True
            if esta==False:
                print(est["carnet", est["nombre"], est["apellido"]])
    else:
        print("Opcion invalida")
        
            