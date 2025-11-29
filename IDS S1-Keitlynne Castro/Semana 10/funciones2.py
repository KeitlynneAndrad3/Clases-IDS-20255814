#definimos la funcion
def describir_mascota(tipo_animal:str, nombre_mascota:str): #si en tipo_animal definimos que el tipo es perro (:str="perro"), entonces el programa asigna ese valor por defecto
    """esta funcion describe una mascota"""
    print(f"Mi mascota de llama {nombre_mascota.capitalize()}")
    print(f"y es un {tipo_animal.lower()}")
    
#llamamos a la funcion
describir_mascota(nombre_mascota="perro", tipo_animal="rocky") #se pueden usar argumentos nombrados para evitar errores en el orden de los parametros

#otra funcion
def registro_usuario(nombre,apellido,inicial="", edad=0): #los parametros con valores por defecto deben ir al final
    """contruir un nombre a partir de sus componentes"""
    if edad:
        nombre_completo=f"La persona {nombre} {inicial} {apellido}, de {edad} años de edad."
    else:
        nombre_completo=f"La persona {nombre} {inicial} {apellido}."
    return nombre_completo

print(registro_usuario("Juan","Pérez",inicial="L.")) #se pueden usar argumentos nombrados para evitar errores en el orden de los parametros


#otra funcion
def saludar_usuario(nombres):
    """esta funcion saluda al usuario"""
    for nombre in nombres:
        print(f"hola {nombre.capitalize()}")

usuarios=["Ana", "Luis", "carla"]
saludar_usuario(usuarios) #al pasar una lista como argumento, la funcion imprime la lista completa