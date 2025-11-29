precios_actuales=["3.52","55.15","4.25","60.25","5.65","3.15","2.65","70.75","6.25","2.55"]
plato=int(input())
nuevo_p=float(input())
precios_actuales[plato-1]=nuevo_p
print(f"Los precios actualizados son: {precios_actuales}")

