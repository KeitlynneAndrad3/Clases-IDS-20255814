X=int(input(""))
A=input("")
B=input("")

cadena_a=len(A)//X #PREGUNTAR ESTO
parte1=A[:cadena_a]
cadena_b=len(B)//X
parte2=B[-cadena_b:] #para que inicie desde el final 

"""lapiz es el valor de mi variable, si quiero los primeros 3 caracteres alrevez (pal)
tengo que poner [:3:][::-1] esto primero m toma los primeros tres y luego les da la vuelta"""

print(parte1+parte2)