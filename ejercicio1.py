peliculas = {
'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',
False],
'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',
False],
}

cartelera = {
'P101': [5990, 40],
'P102': [7990, 0],
'P103': [4990, 25],
'P104': [6990, 12],
'P105': [8990, 8],
'P106': [7490, 3],
}

def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print ("5. Eliminar película")
    print ("6. Salir")
    print ("=====================================")

def validar_opcion():
    while True:
        try:
            opc = int(input("ingrese una opción: "))
            if opc >=1 and opc <=6:
              return opc
            print ("ERROR! solo puedes ingresar numeros del 1 al 6")
        except:
            print ("ERROR! No puedes poner numeros")

def validar_codigo(valor):
    if valor.upper()[0] != "P":
        return False
    elif " " in valor:
        return False
    return True

def validar_titulo(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_genero(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_duracion(valor):
    duracion = int(valor)
    if duracion >0:
        return True
    return False

def validar_clasificacion(valor):
    if valor.upper() in ("A", "B", "C"):
        return True
    return False

def validar_idioma(valor):
    if len(valor.strip()) == 0:
        return False
    return True

def validar_3d(valor):
    if valor.upper() in ("S," "N"):
        return True
    return False

def validar_precio(valor):
    precio = int(valor)
    if precio >0:
        return True
    return False

def validar_cupos(valor):
    cupos = int(valor)
    if cupos >=0:
        return True
    return False

def buscar_peliculas(peliculas, cartelera, precio):
    for v in cartelera.values():
        lista_peliculas = []
        if v[0] == precio:
            lista_peliculas.append(peliculas[0])
    if len(lista_peliculas) == 0:
            print ("No se encontró la pelicula")
    else:
         print(lista_peliculas)

def busqueda_precio(p_min, p_max):
    if p_min > p_max:
        return False
    return True

def buscar_codigo(codigo):
    for key in peliculas.keys():
        if key == codigo:
            return True
    return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
       cartelera[0] = nuevo_precio
       print ("precio cambiado con exito")
    else:
        print("el codigo no existe")

def agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    for k in peliculas.keys():
        if k == codigo:
            print ("el codigo ya existe, por favor ingrese otro")
            return
    peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d]
    cartelera[codigo] = [precio, cupos]
    print ("Pelicula agregada exitosamente")

def eliminar_pelicula(codigo):
    if buscar_codigo(codigo):
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        print ("pelicula eliminada con exito")
    else:
        print ("El código no existe")

while True:
    menu()
    opc = validar_opcion()
    if opc == 1:
        pass
    elif opc == 2:
        ingresar_precio_min = ("ingrese precio minimo")
        if busqueda_precio(ingresar_precio_max):
            ingresar_precio_max = ("ingrese precio maximo")
            buscar_peliculas(ingresar_precio_min, ingresar_precio_max, peliculas, cartelera)
    elif opc == 3:
        while True:
            codigo2 = input ("ingrese código de pelicula: ").upper()
            precio_nuevo = input ("ingrese nuevo precio: ")
            actualizar_precio(codigo2, precio_nuevo)
            pregunta = input ("desea actualizar otro codigo(s/n)?: ").lower
            if pregunta == "s":
                continue
            else:
                break
    elif opc == 4:
        while True:
            codigo = input ("ingrese un codigo: ")
            if validar_codigo(codigo):
                break
            print ("ERROR! tu codigo no debe contener espacio u otros caracteres")
        while True:
            titulo = input ("ingrese el nombre de la película: ")
            if validar_titulo(titulo):
                break
            print ("ERROR!, No puedes dejar espacios en blanco")
        while True:
            genero = input ("ingrese el género de la película: ")
            if validar_genero(genero):
                break
            print ("ERROR! debes ingresar un género valido")
        while True:
            duracion = input ("Ingrese la duración de la pelicula: ")
            if validar_duracion(duracion):
                break
            print ("ERROR! debes ingresar una duración valida")
        while True:
            clasificacion = input ("ingrese la clasificación de la pelicula (A/B/C): ")
            if validar_clasificacion(clasificacion):
                break
            print ("ERROR! solo puedes ingresar las clasificaciones que se ven en pantalla")
        while True:
            idioma = input ("ingrese el idioma de la película: ")
            if validar_idioma(idioma):
                break
            print ("ERROR! debes ingresar un idioma valido")
        while True:
            es_3d = input ("¿Su pelicula es 3d? (S/N)")
            if validar_3d(es_3d):
                break
            print ("ERROR! Solo puedes poner los caracteres que se ven en pantalla")
        while True:
            precio = input ("ingrese el precio de la película: ")
            if validar_precio(precio):
                break
            print ("ERROR! debes ingresar un precio valido")
        while True:
            cupones = input ("ingrese los cupos de su pelicula: ")
            if validar_cupos(cupones):
                break
            print ("ERROR! solo puedes ingresar numeros")
        agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupones)
    elif opc == 5:
        pelicula_eliminar = input ("ingrese el codigo de la pelicula que desea eliminar: ").upper()
        eliminar_pelicula(pelicula_eliminar)
    elif opc == 6:
        print ("Programa finalizado.")
        break
        