cantidad_combos=int(input())
Pa,Pb,Pc=map(int,input().split())
daño=[]  #lista para guardar valores

for i in range(cantidad_combos):
    combos=input()
    daño_combo=combos.count("A")*Pa + combos.count("B")*Pb + combos.count("C")*Pc #calculo el daño del combo
    daño.append(daño_combo) #agrego lo que se calcula en daño combo a la lista daño
        
print(*daño, sep="\n") #imprime cada elemento de la lista en una nueva linea