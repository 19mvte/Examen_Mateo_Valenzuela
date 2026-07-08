peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
    
}
cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
###############################
#validaciones
def validar_codigo(codigo):
    if len(codigo.strip())>0:
        return True
    return False
def validar_titulo(titulo):
    if len(titulo.strip())>0:
        return True
    return False
def validar_genero(genero):
    if len(genero.strip())>0:
        return True
    return False
def validar_duracion_min(duracion_min):
    try:
        d=int(duracion_min)
        if d>0:
            return True
        return False
    except:
        return False
def validar_clasificacion(clasificacion):
    if clasificacion in ("A", "B", "C"):
        return True
    return False
def validar_idioma(idioma):
    if len(idioma.strip())>0:
        return True
    return False
def validar_es_3d(es_3d):
    if es_3d in ("s","n"):
        return True
    return False
def validar_precio(precio):
    try:
        d=int(precio)
        if d>0:
            return True
        return False
    except:
        return False
def validar_cupos(cupos):
    try:
        d=int(cupos)
        if d>0:
            return True
        return False
    except:
        return False
###############################
#funciones
def cupos_genero(genero):
    total_cupos=0
    for clave,valor in peliculas.items():
        if valor[1].lower() == genero.lower():
            total_cupos+=cartelera[clave][1]
        if total_cupos==0:
            print(f"no existen {total_cupos} en {genero}")
def busqueda_precio(p_min, p_max):
    lista=[]
    for clave,valor in peliculas.items():
        precio=cartelera[clave][0]
        cupos=cartelera[clave][1]
        if precio>=p_min and precio< p_max and cupos !=0:
            lista.append(valor[0] +"-"+clave)
    if len(lista)==0:
        print("no hay peliculas en ese rango")
    else:
        lista.sort()
        for peliculas in lista:
            print(peliculas)
        
        
        
def actualizar_precio(codigo, nuevo_precio):
    for codigo in peliculas():
        cartelera[codigo][0]=nuevo_precio
        return True
    return False
def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    if codigo in peliculas:
        return False
    if es_3d =="s":
        OL=True
    else:
        OL=False
    peliculas[codigo]=[titulo,genero,int(duracion),clasificacion,idioma,OL]
    cartelera[codigo]=[int(precio),int(cupos)]
def eliminar_pelicula(codigo):
    if codigo in peliculas:
        del peliculas[codigo]
        del cartelera[codigo]
        return True
    return False
###############################
#menu
def menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
def seleccione():
    try:
        op=int(input("Seleccione: "))
        return op
    except:
        return 0
while True:
    menu()
    op=seleccione()
    match op:
        case 1:
            while True:
                try:
                    genero=input("Ingrese Genero:a ")
                    if cupos_genero(genero):
                        print(f"hay {cupos_genero} cupos en el genero {genero}")
                except:
                    print("Ingrese correctamente el genero.")
        case 2:
            while True:
                try:
                    p_min=input("Ingrse el monto minimo")
                    p_max=input("ingrese el monto maximo")
                    
                    if p_min>=0 and p_min <= p_max:
                        break
                    else:
                        print("valores fuera de rango")
                except ValueError:
                    print("debe ingresar valores entero")
            busqueda_precio(p_min, p_max)
        case 3:
            while True:
                try:
                    codigo=int(input("Ingrese codigo: "))
                    nuevo_precio=int(input("Ingrese nuevo precio: "))
                    if nuevo_precio>0:
                        resp==actualizar_precio(codigo,precio)
                        print("actualizo")
                    else:
                        print("no actualizo")
                except:
                    print("precio incorrecto")
                    resp=input("seguir (s/n)")
                    if resp=="n":
                        break
        case 4:
            codigo=input("Ingrese codigo de la película:  ")
            if validar_codigo(codigo)==False:
                print("Ingrese correctamente el codigo")
                continue
            titulo=input("Ingrese el titulo de la pelicula: ")
            if validar_titulo(titulo)==False:
                print("Ingrese el titulo correctamente")
                continue
            genero=input("Ingrese el genero de la pelicula: ")
            if validar_genero(genero)==False:
                print("Escriba correctamente el genero.")
                continue
            duracion=("Ingrese duracion (minutos): ")
            if validar_duracion_min(duracion)==False:
                print("Ingrese correctamente la duracion.")
                continue
            clasificacion=input("Ingrese clasificacion de la pelicula: ")
            if validar_clasificacion(clasificacion)==False:
                print("Ingrese correctamente la clasificacion.")
                continue
            idioma=input("Ingrese el idioma que desea: ")
            if validar_idioma(idioma)==False:
                print("Ingrese correctamente el idioma. ")
                continue
            es_3d=input("Es 3d? (s/n)")
            if validar_es_3d(es_3d)==False:
                print("escriba 's' o 'n'")
                continue
            precio=input("Ingrese precio: ")
            if validar_precio(precio)==False:
                print("Ingrese el precio correcto. ")
                continue
            cupos=input("ingrese cantidad de cupos: ")
            if validar_cupos(cupos)==False:
                print("Ingrese correctamente los cupos.")
            else:
                print("no guardo")
        case 5:
            while True:
                codigo=input("Ingrese el codigo de la pelicula")
                eliminar_pelicula(codigo)
                if resp==True:
                    print("elimino...")
                else:
                    print("No elimino")
                resp=input("desea seguir (s/n)")
                if resp=="n":
                    break
        case 6:
            print("Programa finalizado.")
            break