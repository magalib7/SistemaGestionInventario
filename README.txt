Inventario de Albums
Aplicación de consola para gestionar un inventario musical con base de datos SQLite.

Requisitos:
    Instalar la librería PrettyTable ejecutando en la terminal:
        pip install prettytable
Funcionalidades:
    Menu interactivo: con opciones para acceder a las funcionalidaades.
    1.Agregar album: carga un nuevo álbum con título, artista, género, formato, precio y cantidad. Incluye validaciones de entrada.
    2.Mostrar albums: muestra los registros en formato tabla usando PrettyTable.
    3.Actualizar cantidad y precio: modifica la cantidad o el precio validando los nuevos valores.
    4.Eliminar album: elimina un album luego de validar y pedir confirmacion.
    5.Buscar album: busca por ID, titulo o formato.
    6.Reporte de stock bajo: muestra todos los albums cuya cantidad sea menor o igual al limite dado por el usuario.
Base de datos:
    Se crea al iniciar el programa(inventario.db).
    La tabla albums incluye: ID, titulo, artista, genero, formato, precio y cantidad.
Informacion adicional:
    Las entradas numericas (precio y cantidad) se validan para evitar valores negativos o no numéricos.
    El sistema realiza rollback automatico en caso de error en la base de datos.
Para salir:
    Se debe seleccionar la opcion 7 en el menu principal.








