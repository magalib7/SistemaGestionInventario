import sqlite3
from prettytable import PrettyTable

def ejecutar_sql(query, parametros=(), fetch=False, fetchone=False):
    """
    Ejecuta consultas SQL a la base de datos inventario.bd
    Parametros:
    query(str): consulta SQL a ejecutar
    parametros(tuple): parametros para sustituir los ? en la consulta
    fetch(bool): devuelve todos los registros
    fetchone(bool): devuelve un solo registro
    Retorno:
    list[tuple]: Si fetch=True y hay resultados.
    tuple: Si fetchone=True y hay un resultado.
    None: Si no se solicita retorno o no hay resultados.
    """
    try:
        conexion=sqlite3.connect("inventario.db")
        cursor=conexion.cursor()
        cursor.execute(query, parametros)
        if fetch:
            resultado=cursor.fetchall()
        elif fetchone:
            resultado=cursor.fetchone()
        else:
            resultado=None
        conexion.commit()
        return resultado
    except sqlite3.Error as e:
        conexion.rollback()
        print(f"Error en la consulta: {e}. Se hizo un rollback")
    finally:
        conexion.close()

def iniciar_bd():
    query="""
        CREATE TABLE IF NOT EXISTS albums(
        id_album INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT(100) NOT NULL,
        artista TEXT(50) NOT NULL,
        genero TEXT(50) NOT NULL,
        formato TEXT(50) NOT NULL,
        precio REAL NOT NULL,
        cantidad INTEGER NOT NULL
        ) 
"""
    ejecutar_sql(query)

def agregar_album():
    """
    Solicita, valida y agrega los datos de un nuevo album.
    """
    titulo=validar_titulo()
    artista=validar_artista()
    genero=input("Ingrese el genero musical del album: ").capitalize().strip()
    formato=validar_formatos()
    precio=validar_cantidad_precio("Ingrese el precio: ", float)
    cantidad=validar_cantidad_precio("Ingrese la cantidad: ", int)
    query_agregar="INSERT INTO albums(titulo, artista, genero, formato, precio, cantidad) VALUES (?,?,?,?,?,?)"
    parametros=(titulo, artista, genero, formato, precio, cantidad)
    ejecutar_sql(query_agregar, parametros)
    print("El album fue agregado correctamente.")

#Validaciones
def validar_titulo():
    """
    Solicita y valida el ingreso de un titulo no vacio.
    Retorno:
    str: titulo valido
    """
    while True:
        titulo=input("Ingrese el titulo del album: ").capitalize().strip()
        if len(titulo)>0:
            return titulo 
        else:
            print("El titulo no puede estar vacio. Ingrese de nuevo")

def validar_artista():
    """
    Solicita y valida el nombre de un artista valido no vacio.
    Retorno:
    str: Nombre de artista valido
    """
    while True:
        artista=input("Ingrese el artista del album: ").capitalize().strip()
        if len(artista)>0:
            return artista
        else:
            print("El artista no puede estar vacio. Ingrese de nuevo")

def validar_formatos():
    """
    Solicita y valida la eleccion de un formato dentro de una lista predefinida.
    str: formato elegido
    """
    lista_formatos=("Disco de vinilo", "CD", "Casete")
    while True:
        try: 
            formatos=int(input(f"Seleccione un formato de la lista(ingresando: 1, 2 o 3): {lista_formatos} : "))
            if formatos not in range(1, 4):
                print("Número fuera de rango. Debe seleccionar 1, 2 o 3.")
            else:
                return lista_formatos[formatos-1]
        except ValueError:
            print("Dato invalido. Por favor, ingrese un número (1, 2 o 3)")

def validar_cantidad_precio(mensaje, tipo):
    """
    Solicita y valida un valor numerico no negativo correspondiente a la cantidad o precio utilizando el tipo y mensaje indicado.
    Parametros:
    mensaje(str): texto a mostrar
    tipo(type): tipo al que se debe convertir el dato (int o float).
    Retorno:
    int/float: valor numerico valido
    """
    while True:
        try:
            ingreso=input(mensaje).strip()
            numero=tipo(ingreso)
            if numero>=0:
                return numero
            else:
                print("No puede ser un valor negativo. Ingrese de nuevo.")
        except ValueError:
            print("Ingrese un valor numerico.")
        except Exception as e:
            print(f"El error es: {e}")

def mostrar_albums():
    """
    Muestra una lista en formato tabla de registros si hay .
    """
    query_mostrar="SELECT * FROM albums"
    inventario=ejecutar_sql(query_mostrar, fetch=True)
    if not inventario:
        print("No hay albums registrados.")
        return
    mostrar_registros_albums(inventario)

def mostrar_registros_albums(inventario):
    """
    Muestra una lista de albums en formato tabla usando PrettyTable.
    Parametros:
    inventario[tuple]: registros a mostrar
    """
    columnas_totales = ["ID", "Título", "Artista", "Género", "Formato", "Precio", "Cantidad"]
    tabla = PrettyTable(columnas_totales)
    for fila in inventario:
        tabla.add_row(fila)
    print(tabla)

#Funciones de busqueda con WHERE
def buscar_album_id(id_album):
    """
    Busca un album por su ID en la base de datos.
    Parametors:
    id_album(int): ID del album a buscar
    Retorno:
    tuple: Registro encontrado
    """
    query_buscar_id="SELECT * FROM albums WHERE id_album = ?"
    parametros=(id_album,)
    album=ejecutar_sql(query_buscar_id, parametros, fetchone=True)
    return album
def buscar_album_titulo(titulo):
    """
    Busca albums por su titulo.
    Parametros:
    titulo(str): titulo del album a buscar
    Retorno:
    tuple: registros encontrados
    """
    query_buscar_titulo="SELECT * FROM albums WHERE titulo =  ?"
    parametros=(titulo,)
    album=ejecutar_sql(query_buscar_titulo, parametros, fetch=True)
    return album
def buscar_album_formato():
    """
    Solicita un formato y busca y devuelve los registros que coincidan con el formato elegido.
    Retorno:
    tuple: registros encontrados
    """
    formato=validar_formatos()
    query_buscar_formato="SELECT * FROM albums WHERE formato = ?"
    parametros=(formato,)
    album=ejecutar_sql(query_buscar_formato, parametros, fetch=True)
    return album

def actualizar_cantidad_precio():
    """
    Permite actualizar la cantidad o el precio de un album solicitando su ID.
    """
    id_album=int(input("Ingrese el ID del album a modificar: "))
    album=buscar_album_id(id_album)
    if not album:
        print(f"No se encontro un album con ID {id_album}")
        return
    print(f"Este es el album con ID {id_album}.")
    while True:
        seleccion=int(input("Ingrese el numero correspondiente a lo que quiere actualizar:\n1)Cantidad.\n2)Precio.\n0)Salir.\n"))
        if seleccion==1:
            nueva_cantidad=validar_cantidad_precio("Ingrese la nueva cantidad: ", int)
            query_actualizar="UPDATE albums SET cantidad = ? WHERE id_album = ?"
            parametros=(nueva_cantidad, id_album)
            ejecutar_sql(query_actualizar, parametros)
            print("Se actualizo la cantidad correctamente.")
        elif seleccion==2:
            nuevo_precio=validar_cantidad_precio("Ingrese el nuevo precio: ", float)
            query_actualizar="UPDATE albums SET precio = ? WHERE id_album = ?"
            parametros=(nuevo_precio, id_album)
            ejecutar_sql(query_actualizar, parametros)
            print("Se actualiza el precio correctamente.")
        else:
            break

def eliminar_album():
    """
    Permite eliminar un album solicitando previamente su ID para buscarlo. Lo muestra y pide confirmacion antes de eliminarlo.
    """
    id_album=int(input("Ingrese el ID del album que quiere eliminar: "))
    album=buscar_album_id(id_album)
    if not album:
        print(f"No se encontro un album con ID {id_album}")
        return
    titulo=album[1]
    confirmacion=input(f"El album con ID {id_album} que quiere eliminar es: -{titulo}-. ¿Esta seguro? (si/no): ").strip().lower()
    if confirmacion=="si":
        query_eliminar="DELETE FROM albums WHERE id_album = ?"
        parametros=(id_album,)
        ejecutar_sql(query_eliminar, parametros)
        print("Album eliminado correctamente.")
    else:
        print("Se cancela.")

def buscar_album():
    """
    Permite buscar albums por su ID, titulo o formato.
    """
    seleccion=int(input("Indique si quiere buscar album por: \n1)ID\n2)Titulo\n3)Formato\n"))
    match seleccion:
        case 1:
            id_album=int(input("Ingrese el ID del album que quiere buscar: "))
            album=buscar_album_id(id_album)
            if not album:
                print(f"No se encontro un album con ID {id_album}")
                return
            print(f"Album con ID {id_album}: {album}")
        case 2:
            titulo=input("Ingrese el titulo: ").capitalize().strip()
            albums=buscar_album_titulo(titulo)
            if albums:
                print(f"Los albums registrados con el titulo -{titulo}-: ")
                mostrar_registros_albums(albums)
            else:
                print("No hay albums con ese titulo.")
        case 3:
            albums=buscar_album_formato()
            if albums:
                print("Los albums registrados con el formato elegido:  ")
                mostrar_registros_albums(albums)
            else:
                print("No hay albums con ese formato.")

def stock_bajo():
    """
    Muestra albums cuya cantidad es igual o menor al limite dado por el usuario.
    """
    stock=validar_cantidad_precio("Ingrese el limite de stock bajo para mostrar el reporte: ", int)
    query_stock="SELECT * FROM albums WHERE cantidad <= ?"
    parametros=(stock,)
    albums=ejecutar_sql(query_stock, parametros, fetch=True)
    if not albums:
        print(f"No hay albums con stock igual o menor a {stock}.")
        return
    
    print(f"Albums con stock igual o menor a {stock}: ")
    mostrar_registros_albums(albums)


def mostrar_menu():
    try:
        menu = """
        1) Agregar album.
        2) Mostrar albums.
        3) Actualizar cantidad y/o precio.
        4) Eliminar album por ID.
        5) Buscar albums por ID, titulo o formato.
        6) Reporte de stock bajo.
        7) Salir.
    """
        print(f"Menu:\n{menu}")
        return int(input("▶️ ¿Que quiere hacer hoy?: "))
    except ValueError:
        print("Ingrese un número válido.")

#Algoritmo principal
iniciar_bd()
print("\nSistema de gestión de inventario de albums.")
while True:
    seleccion=mostrar_menu()
    match seleccion:
        case 1:
            agregar_album()
        case 2:
            mostrar_albums()
        case 3:
            actualizar_cantidad_precio()
        case 4:
            eliminar_album()
        case 5:
            buscar_album()
        case 6:
            stock_bajo()
        case 7:
            print("\nChau, que te vaya bien!⏸️")
            print("Sistema cerrado⏹️")
            break
        case _:
            print("\nOpción no valida. Intente de nuevo.🔁")
