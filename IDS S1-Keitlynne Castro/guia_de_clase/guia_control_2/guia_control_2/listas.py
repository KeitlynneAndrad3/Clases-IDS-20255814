dias=["lunes","martes","miercoles","jueves","viernes"]

lunes=int(input("Ingrese la cantidad de hoy: "))
print(f"El dia lunes se vendieron {lunes} productos")
dias[0]=lunes
print(dias)

martes=int(input("Ingrese la cantidad de hoy: "))
print(f"El dia lunes se vendieron {martes} productos")
dias[1]=martes
print(dias)

miercoles=int(input("Ingrese la cantidad de hoy: "))
print(f"El dia lunes se vendieron {miercoles} productos")
dias[2]=miercoles
print(dias)

jueves=int(input("Ingrese la cantidad de hoy: "))
print(f"El dia lunes se vendieron {jueves} productos")
dias[3]=jueves
print(dias)

viernes=int(input("Ingrese la cantidad de hoy: "))
print(f"El dia lunes se vendieron {viernes} productos")
dias[4]=viernes
print(dias)

cantidad_total= lunes+martes+miercoles+jueves+viernes

print(f"La cantidad total de la semana fue {cantidad_total}")


