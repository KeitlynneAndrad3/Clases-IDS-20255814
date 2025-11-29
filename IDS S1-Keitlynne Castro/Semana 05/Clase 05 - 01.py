nombre="Alvin"
palabra="RECONOCER"
palabra2="ratón"
print(palabra[2:5:2]) #inicio:fin:salto se cuenta desde 0 y se pasa uno porq sino no se incluye
print(palabra2[::-1]) #palabra alreves
print(palabra[1::3]) 

########################
prueba="bob"
print(prueba==prueba[::-1]) #no se pone ultima porq por defecto lo sabe

numero=12234
print(len(prueba)) #esto si se puede porque es texto entre comillas

"""edad=int(input()) #ingresar datos en el codigo con int no se puede porq es numero
print(len(edad))"""

print(palabra.upper()) #accedemos a sus dependencias para que sea mayuscula o minuscula
print(palabra2.capitalize())


