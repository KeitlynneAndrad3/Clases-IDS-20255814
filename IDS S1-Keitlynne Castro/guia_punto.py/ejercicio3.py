calificacion1=float(input())
calificacion2=float(input())
calificacion3=float(input())
calificacion4=float(input())
calificacion5=float(input())
calificacion6=float(input())

promedio= (calificacion1 + calificacion2 + calificacion3 + calificacion4 + calificacion5 + calificacion6)/6

if promedio >9.5:
    print("Gana Premio :)")
else:
    if promedio <=9.5:
     print("No Gana Premio :(")
     
# como no dice en que posicion dara el decimal lo mejor es pornerlos todos como float
# no me lo marca completo en la plataforma