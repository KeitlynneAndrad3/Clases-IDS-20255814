n_nombres=int(input())

for i in range(n_nombres):
    nombres=input()
    if len(nombres)<=6:
        print("No vale la pena")
    elif len(nombres)>6 and len(nombres)<8: #sino se cumple esto, busca esta otra condicion
        print("Dios no creo aguantar esta vez")
    else:
        print("Si aguanto otro desarrollo de personaje") #no es necesario poner 8 letras o mas porq se sobreentiende con el elif