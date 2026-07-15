peliculas = {
        "P101": ["Luz de Otoño", "drama", 110, "B", "Español", False],
        "P102": ["Noche Neón", "acción", 125, "C", "Ingles", True],
        "P103": ["Planeta Agua", "documental", 90, "A", "Español", False],
        "P104": ["Risa Total", "comedia", 105, "A", "Español", True],
        "P105": ["Código Zero", "thriller", 118, "C", "Ingles", True],
        "P106": ["Viaje Lunar", "ciencia ficción", 132, "B", "Ingles", False],
    }

cartelera = {
        "P101": [5990, 40],
        "P102": [7990, 0],
        "P103": [4990, 25],
        "P104": [6990, 12],
        "P105": [8990, 8],
        "P106": [7490, 3],
    }

def validar_codigo(codigo):
    return (codigo.strip(), str) != ""

def validar_texto(texto):
    return (texto.strip(), str) != ""

def validar_duracion(duracion):
    return (duracion, int) and duracion > 0

def validar_clasificacion(clasificacion):
    return (clasificacion, str) in ("A", "B", "C")

def validar_es_3d(es_3d):
    return (es_3d.strip().lower(), str) in ("s", "n")

def validar_precio(precio):
    return (precio, int) and precio > 0

def validar_cupos(cupos):
    return (cupos, int) and cupos >= 0

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción: \n"))
            if 1 <= opcion <= 6:
                return opcion
            print("Opcion no valida, debe ingresar una opción válida")
        except ValueError:
            print("Opcion no valida, debe ingresar un numero entero mayor a 0")
            continue
    
def cupos_genero(genero, peliculas, cartelera):
    genero_buscar = genero.strip().lower()
    total_cupos = 0

    for codigo, datos_pelicula in peliculas.items():
        if datos_pelicula[1].lower() == genero_buscar and codigo in cartelera:
            total_cupos += cartelera[codigo][1]

    print(f"El total de cupos disponibles es: {total_cupos}")


def busqueda_precio(p_min, p_max, peliculas, cartelera):
    resultados = []

    for codigo, datos_cartelera in cartelera.items():
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]

        if p_min <= precio <= p_max and cupos != 0:
            titulo = peliculas[codigo][0]
            resultados.append((titulo, codigo))

    resultados.sort(key=lambda item: item[0].lower())

    if not resultados:
        print("No hay películas en ese rango de precios.")
    else:
        peliculas_encontradas = [f"{titulo}--{codigo}" for titulo, codigo in resultados]
        print("Las películas encontradas son:", peliculas_encontradas)


def buscar_codigo(codigo, peliculas, cartelera):
    codigo_normalizado = codigo.strip().upper()
    return codigo_normalizado in peliculas and codigo_normalizado in cartelera


def actualizar_precio(codigo, nuevo_precio, peliculas, cartelera):
    codigo_normalizado = codigo.strip().upper()

    if codigo_normalizado in cartelera:
        cartelera[codigo_normalizado][0] = nuevo_precio
        return True

    return False

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos, peliculas, cartelera):
    codigo_normalizado = codigo.strip().upper()

    if codigo_normalizado in peliculas or codigo_normalizado in cartelera:
        return False

    peliculas[codigo_normalizado] = [titulo.strip(), genero.strip(), duracion, clasificacion, idioma.strip(), es_3d]
    cartelera[codigo_normalizado] = [precio, cupos]
    return True


def eliminar_pelicula(codigo, peliculas, cartelera):
    codigo_normalizado = codigo.strip().upper()

    if codigo_normalizado in peliculas and codigo_normalizado in cartelera:
        del peliculas[codigo_normalizado]
        del cartelera[codigo_normalizado]
        return True

    return False


def main():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()
        if opcion == 1:
            genero = input("Ingrese género a consultar: \n")
            cupos_genero(genero, peliculas, cartelera)

        elif opcion == 2:
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: \n"))
                    p_max = int(input("Ingrese precio máximo: \n"))
                except ValueError:
                    print("Debe ingresar valores enteros")
                    continue

                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    busqueda_precio(p_min, p_max, peliculas, cartelera)
                    break
                print("Debe ingresar valores enteros")

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código de película: \n")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: \n"))
                except ValueError:
                    print("Precio inválido")
                    continue

                if validar_precio(nuevo_precio):
                    actualizado = actualizar_precio(codigo, nuevo_precio, peliculas, cartelera)
                    if actualizado:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                else:
                    print("Precio inválido")

                seguir = input("¿Desea actualizar otro precio (s/n)?: \n").strip().lower()
                if seguir != "s":
                    break

        elif opcion == 4:
            codigo = input("Ingrese código de película: \n")
            titulo = input("Ingrese título: \n")
            genero = input("Ingrese género: \n")
            duracion = input("Ingrese duración (minutos): \n")
            clasificacion = input("Ingrese clasificación: \n")
            idioma = input("Ingrese idioma: \n")
            es_3d = input("¿Es 3D? (s/n): \n")
            precio = input("Ingrese precio: \n")
            cupos = input("Ingrese cupos: \n")
            try:
                duracion_val = int(duracion)
            except ValueError:
                print("La duración debe ser un número entero mayor que cero")
                continue

            try:
                precio_val = int(precio)
            except ValueError:
                print("El precio debe ser un número entero mayor que cero")
                continue

            try:
                cupos_val = int(cupos)
            except ValueError:
                print("Los cupos deben ser un número entero mayor o igual a cero")
                continue

                if agregado:
                    print("Película agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de película: \n")
            eliminado = eliminar_pelicula(codigo, peliculas, cartelera)

            if eliminado:
                print("Película eliminada")
            else:
                print("El código no existe")

        else:
            print("Programa finalizado.")
            break

if __name__ == "__main__":
    main()

