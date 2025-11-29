#Vamos a crear nuestro primer set

my_set={"rojo","verde", "negro","azul", "rojo", "azul"} #mayusculas y minusculas importan
print(type(my_set))
print(len(my_set))
print(my_set)

############Diccionarios############### Mutables
#Un diccionario es una estructura de datos que nos permite almacenar datos en pares clave:valor
#Las claves deben ser únicas y los valores pueden ser de cualquier tipo de dato
mi_mascota= {
    "tipo" : "perro",
    "nombre" : "Phoenix",
    "edad" : 4,
    "personalidad" : "cariñoso"} 
print(type(mi_mascota))
# {tipo, nombre, edad, personalidad}

otra_mascota={
    "tipo" : "perro",  
    "nombre" : "Phoenix",
    "edad" : 4, 
    "personalidad" : "cariñoso"}   

print(mi_mascota == otra_mascota) #True, porque los pares clave:valor son iguales


usuarios=["Ana", "Carlo", "Luis", "Maria", "Lorenzo"]
edades=[23, 34, 45, 22, 25]
frutas=["manzana", "pera", "uva", "naranja", "kiwi"]

for usuario in zip(usuarios, edades):
    print(f"{usuario}, {edades}, {frutas}") #el orden para el zip es importante porque une los elementos por su posicion    