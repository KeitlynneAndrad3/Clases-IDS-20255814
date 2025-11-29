correo=input("")
arroba=correo.index("@")
"""tiene_arroba=correo.count("@")==1
print(tiene_arroba)
antes=arroba>=3
print(antes)
despues=(len(correo)-arroba)>3
print(despues)
punto=correo.count(".")>=1
print(punto)
espacio=correo.count(" ")==0
print(espacio)
noinicio=correo[0]!="."
print(noinicio)
nofinal=correo[-1]!= "."
print(nofinal)"""

print(correo.count("@")==1 and arroba>=3 and len(correo)-arroba>3 and correo.count(".")>=1 and correo.count(" ")==0 and correo[0]!="." and correo[-1]!=".")