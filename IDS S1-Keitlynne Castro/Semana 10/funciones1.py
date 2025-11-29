#este modulo va a contener funciones

#una funcion tiene 2 tiempos, una definicion y una llamada

#Vamos a definir una funcion
def mi_funcion():
    """Esta funcion imprime 3 mensajes de saludo""" #nos ayuda a saber que hace la funcion
    print("Hola mundo")
    print("Amigo o usuario")
    print("gracias por usar nuestro sistema")
    
#Vamos a recibir informacion desde fuera de la funcion
def capturar_nombre():
    """Esta funcion captura el nombre del usuario"""
    nombre_input=input("Por favor ingresa tu nombre: ")
    apellido_input=input("Por favor ingresa tu apellido: ")
    nombre_completo= f"{nombre_input.capitalize()} {apellido_input.capitalize()}"
    print(nombre_completo)
    
def capturar_usuario(nombre, edad): #dentro de los parentesis van los parametros
    """Esta funcion recibe datos por medio de argumentos, los argumentos son variables que se definen en la llamada de la funcion"""
    nombre_usuario= nombre
    edad_usuario= edad
    texto=f"El usuario {nombre_usuario.title()} tiene {edad_usuario} años." #title pone en mayuscula la primera letra de cada palabra  
    print(texto)
    
#Llamamos a la funcion
capturar_usuario(input("Ingrese su nombre: "), input("Ingrese su edad: "))


#funcion que devuelve un valor
def calculo_impuesto(ventas):
    """Esta funcion calcula el impuesto sobre las ventas"""
    if ventas < 500:
        tasa_impuesto=0.1
    else:
        tasa_impuesto=0.25
    return tasa_impuesto #return devuelve un valor para que pueda ser usado fuera de la funcion

ventas=1000

print(f"""El valor de la venta fue de ${ventas:,.2f},
      la tasa de impuesto es de ${calculo_impuesto(ventas):,.2f} y,
      el valor del impuesto es de ${calculo_impuesto(ventas)*ventas:,.2f}""") #las """ permiten hacer saltos de linea en el texto"

