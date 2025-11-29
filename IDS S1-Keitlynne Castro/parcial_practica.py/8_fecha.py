fecha=input("") # asi lo tengo DD/MM/YYYY


#lo quiero YYYY/MM/DD
#[6:] va a tomar desde la posición 6 hasta el final (iniciando desde 0) año
año=fecha[6:]
#[0:2] va a tomar desde el primero hasta el segundo (para mi el tercero) dia
dia=fecha[0:2]
#[3:5] va a tomar desde la tercera posicion (para mi la cuarta) para el mes (el ultimo no se incluye)
mes=fecha[3:5]

print(año + "/" + mes + "/" + dia)