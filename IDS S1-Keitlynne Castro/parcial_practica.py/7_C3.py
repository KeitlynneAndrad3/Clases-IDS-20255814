nombre=input("")
apellido=input("")

proceso1=nombre[:5].lower()
proceso2=apellido[0].lower()
nick=proceso1+proceso2
print(f"Nick: {nick}")

pin=(len(nombre) * 1000 + len(apellido))% 10000
print(f"Pin: {pin}")

ID="C3-"+nick+"-"+str(pin)
print(f"ID: {ID}")