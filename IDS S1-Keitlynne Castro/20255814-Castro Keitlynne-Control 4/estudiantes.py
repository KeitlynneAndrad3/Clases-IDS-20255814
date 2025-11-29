#Pregunta 2

#definir la funcion
def registrar_estudiante(lista_estudiantes):
    nombre_estudiante = input("Ingrese el nombre: ") #pide nombre del estudiante
    carnet = f"S{len(lista_estudiantes)+1:03d}" #generar carnet
    
    estudiante = {
        "nombre": nombre_estudiante,
        "carnet": carnet}
    
    lista_estudiantes.append(estudiante)
    print("Estudiante registrado")

#Pregunta 5
#definir la funcion

def mostrar_estudiantes(lista_estudiantes): 
    if lista_estudiantes==[]:
        print("Aun no hay estudiantes registrados") #si no hay estudiantes aun
    else:
        for estudiante in lista_estudiantes: #imprimir estudiante y  su carnet
                print(f"""Carnet: {estudiante['carnet']},
                Nombre: {estudiante['nombre']}""")