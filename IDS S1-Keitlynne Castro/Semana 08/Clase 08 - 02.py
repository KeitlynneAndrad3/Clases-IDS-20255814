#While revisa una condición y mientras esta sea cierta el bloque se sigue ejecutando

#vamos a jugar un juego

"""aprobacion=True
while aprobacion:
    eleccion=input("Quiere seguir jugando? (Y/N): ")
    if eleccion.lower()=="n":
        aprobacion=False #se detiene si le pongo n y se tiene que volver a correr
    elif eleccion.lower()=="y":
        print("Me alegro que quieras seguir jugando")
    else:
        print("La opción elegida no es valida.")#se sigue preguntando hasta que se ponga n o y
        
        
####################### Una app para registrar alumnos #######################
alumnos=[]

for a in range(int(input("Digite la cantidad de alumnos a registrar: "))):
    alumno= input("Digite el nombre: ")
    alumnos.append(alumno)
    
print(alumnos)"""
    

####################### Gestion de alumnos #######################
# 1. Agregar 2. Consultar 3. Modificar 4. Borrar 5. Salir

menu_iniciado=True 
alumnos=[]

while menu_iniciado:
    """print("Demole")
    menu_iniciado=False #sirve para que se ejecute una sola vez el menu"""
    opcion=int(input("1. Agregar 2. Consultar 3. Modificar 4. Borrar 5. Salir: "))
    if opcion==5:
        menu_iniciado=False
        print("Gracias por usar nuestro sistema")
    elif opcion==1:
        alumnos.append(input("Digite el nombre del alumno a agregar: "))
        print(alumnos)
    
    elif opcion==2:
        for a in alumnos:#para que los separe en lineas
            print(a)
            
    elif opcion==3:
        indice=int(input("Digite el indice del alumno a modificar:"))
        nuevo=input("Digite el nuevo nombre del alumno: ")
        alumnos[indice-1]=nuevo
        
    elif opcion==4:
        indice=int(input("Digite el indice del alumno a borrar (1-3):"))
        alumno_borrado=alumnos.pop(indice-1) #popo sirve para borrar y guardar el valor borrado 
        print(f"Hemos borrado a: {alumno_borrado}")
        
    else:
        print("Opcion no valida")
        
#para aclarar que no hay alumnos
    if len(alumnos)==0:
        print("No hay alumnos registrados")
        
        