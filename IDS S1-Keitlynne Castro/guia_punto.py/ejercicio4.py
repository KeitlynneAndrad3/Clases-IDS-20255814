n_a_ingresar=int(input())
n_5=0
n_7=0

for i in range(n_a_ingresar): #range= en el rango de algo x i es otra variable
    numeros=int(input())
    if numeros==5:
        n_5=n_5+1 #no va en la misma linea del if
    elif numeros==7:
        n_7=n_7+1

print(n_7)
print(n_5)


