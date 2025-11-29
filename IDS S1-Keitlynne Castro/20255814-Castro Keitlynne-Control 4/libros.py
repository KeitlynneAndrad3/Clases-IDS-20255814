#Pregunta 1

#Defino la funcion para registrar los libros
def registrar_libro(lista_libros): 
    """esta función sirve para el registro de libros"""
    titulo=input("Ingrese el titulo del libro:") #pide el titulo del libro
    autor=input("Ingrese el autor:") #pide el autor del libro
    codigo_libro=f"L{len(lista_libros)+1:03d}" #da el codigo automatico
    
    libro= {
     "titulo":titulo,
     "autor":autor,
     "codigo":codigo_libro,
     "disponible":True
     }
    
    lista_libros.append(libro)
    print("Libro registrado")
    
#Pregunta 4
def mostrar_libros(lista_libros):
    if lista_libros==[]:
        print("Aun no hay libros registrados") #si no hay libros aun
        return
    
    for libro in lista_libros: #para revisar disponibilidad
       estado = "Disponible" if libro["disponible"] else "Prestado"
                
        #Imprimir libro
    print(f"""Codigo: {libro['codigo']},
    Titulo: {libro['titulo']},
    Autor: {libro['autor']},
    Estado: {estado}""")

        
    