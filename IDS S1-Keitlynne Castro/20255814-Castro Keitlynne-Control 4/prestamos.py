#Pregunta 3

#definir funcion
def registrar_prestamo(lista_libros, lista_estudiantes, lista_prestamos):
    print("Registrar el préstamo")

    carnet = input("Ingrese el carnet del estudiante: ")

    # Verificar si el estudiante existe
    estudiante_existe = False
    for est in lista_estudiantes:
        if est["carnet"] == carnet:
            estudiante_existe = True
            break

    if not estudiante_existe:
        print("El estudiante no registrado")
        return

    codigo = input("Ingrese el código del libro: ")

    # Buscar si el libro existe
    libro_elegido = False
    for libro in lista_libros:
        if libro["codigo"] == codigo:
            libro_elegido = libro
            break

    if not libro_elegido:
        print("Ese libro no encontrado")
        return

    # Verificar si está disponible
    if not libro_elegido["disponible"]:
        print("Libro prestado")
        return

    fecha = input("Ingrese la fecha del préstamo (DD-MM-AAAA): ")

    prestamo = {
        "carnet": carnet,
        "codigo_libro": codigo,
        "fecha": fecha
    }

    lista_prestamos.append(prestamo)

    # Marcar el libro como prestado
    libro_elegido["disponible"] = False

    print("Préstamo realizado")


def mostrar_prestamos(lista_prestamos):
    if not lista_prestamos:
        print("No hay préstamos")
        return

    for prestamo in lista_prestamos:
        print(f"Carnet: {prestamo['carnet']}, "
              f"Código del libro: {prestamo['codigo_libro']}, "
              f"Fecha: {prestamo['fecha']}")
