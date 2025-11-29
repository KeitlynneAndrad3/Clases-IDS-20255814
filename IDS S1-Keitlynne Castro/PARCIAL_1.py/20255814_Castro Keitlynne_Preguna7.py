DUI=input("")

condicion1=len(DUI)==10
condicion2=DUI[8]=="-"
condicion3=DUI[-1]is not str


"""condicion3=DUI[-1]==(int(DUI[-1]))"""

validar=condicion1 and condicion2 and condicion3

print(validar)
#cumple con dos condiciones, la ultima no

