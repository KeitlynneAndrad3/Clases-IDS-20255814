cantidad_de_personas=int(input())
entraron=0
for i in range(cantidad_de_personas):
    edades=int(input())
    if edades>=15:
        entraron=entraron+1
        
    print(entraron)
        