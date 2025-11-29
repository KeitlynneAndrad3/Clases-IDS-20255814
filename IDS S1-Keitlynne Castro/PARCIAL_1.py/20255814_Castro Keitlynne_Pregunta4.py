palindromo=input("")

palabra1=palindromo[0:].lower() 
palabra1_1=palindromo[0:].upper()
palabra2=palindromo[::-1].lower()
palabra2_1=palindromo[::-1].upper()

"""mayusominus1=palabra1.lower() or palabra1.upper()
mayusominus2=palabra2.lower() or palabra2.upper()"""

"""print(palabra1)
print(palabra2)"""

print((palabra2 or palabra2_1) is (palabra1 or palabra1_1))


#radar=radar

#Alvin  (igual le puse las "" en el input y a lo que se refereria era hacerlos minuculas para que se hicieran iguales)

palabra=input()

print(palabra[::-1].lower()==palabra.lower())
print(palabra)