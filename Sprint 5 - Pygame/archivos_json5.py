import json
from time import *



def get_datos_usuarios(path) -> list:
    """Lee el archivo json dado y lo guarda en una variable para retornarlo

    Returns:
        list: Devuelve una lista con un diccionario por cada usuario que haya 
    """
    with open(path, "r") as archivo_usuarios:
        datos = json.load(archivo_usuarios)
        return datos
    
    
def get_path_usuarios() -> str:
    path = "usuarios.json"
    return path


def get_array_dato_sobre_usuario(datos_usuarios : list, busqueda : str) -> list:
    """Busca en todos los datos de usuario dados la busqueda dada y lo devuelve la informacion de esa busqueda por cada usuario en formato array

    Args:
        datos_usuarios (list): array del que se buscaran los datos
        busqueda (str): Dato en particular que se desea saber de cada usuario

    Returns:
        list: lista unicamente con el dato de cada usuario
    """
    lista_usuarios = []
    for usuario in datos_usuarios:
        lista_usuarios += [usuario[busqueda]]

    return lista_usuarios



#def get_array_contrase

def guardar_datos_usuarios(datos : list, path):
    """Guarda los datos dados en el json de datos

    Args:
        datos (list): datos que se desean guardar en el json
    """
    with open(path, "w") as archivo_usuarios:
        json.dump(datos, archivo_usuarios, indent=4 )

#data = get_datos_usuarios()
def iniciar_estadisticas()-> dict:
    """Crea las estadisticas iniciales de un usuario

    Returns:
        dict: Devuelve un diccionario con todas las estadisticas iniciadas en 0 
    """
    estadisticas_iniciadas = {}
    estadisticas_iniciadas["partidas_jugadas"] = 0
    estadisticas_iniciadas["mejor_puntaje"] = 0
    estadisticas_iniciadas["partidas_ganadas"] = 0
    estadisticas_iniciadas["partidas_perdidas"] = 0
    estadisticas_iniciadas["porcentaje_victorias"] = 0.0
    estadisticas_iniciadas["ultimo_tiempo"] = ""
    estadisticas_iniciadas["mejor_tiempo"] = ""

    return estadisticas_iniciadas




def agregar_usuario(nombre : str, contrasenia : str, path) -> dict:
    """Agrega un usuario al json de usuarios agregando los datos iniciados aparte de los dados

    Args:
        nombre (str): nombre del usuario a agregar
        contrasenia (str): contrasenia del usuario a agregar
    Returns:
        dict: diccionario del usuario recien creado
    """
    datos_usuarios = get_datos_usuarios(path)
    diccionario_nuevo_user = {}
    diccionario_nuevo_user["nombre"] = nombre
    diccionario_nuevo_user["contrasena"] = contrasenia
    diccionario_nuevo_user["estadisticas"] = iniciar_estadisticas()
    diccionario_nuevo_user["partida"] = iniciar_datos_partida()

    datos_usuarios.append(diccionario_nuevo_user)
    guardar_datos_usuarios(datos_usuarios, path)
    
    return diccionario_nuevo_user
        
def registrar_uso_comodin(usuario : dict, comodin_usado : str):
    """Registra el uso de un comodin en la seccion partida de los usuarios del json

    Args:
        usuario (dict): usuario al que se quiere cambiar el estado del comodin
        comodin_usado (str): que 
    """
    path = get_path_usuarios()
    usuarios_previos = get_datos_usuarios(path)
    for user in usuarios_previos:
        if usuario["nombre"] == user["nombre"]:
            user["partida"][comodin_usado] = False
    guardar_datos_usuarios(usuarios_previos, path)

def iniciar_datos_partida():
    datos_partida_iniciados = {}
    datos_partida_iniciados["comodin_letra"] = True
    datos_partida_iniciados["comodin_categoria"] = True
    datos_partida_iniciados["comodin_vidas"] = True
    datos_partida_iniciados["ultima_palabra_erronea"] = ""

    return datos_partida_iniciados



def guardar_datos_partida(usuario_ingresado : dict, puntaje: int, gano_partida: bool, tiempo_total_str: str, path):
    """Guarda los datos del usuario en el json de usuarios, y registra las estadisticas en base a condiciones

    Args:
        usuario_ingresado (dict): usuario al que se quiere ingresar los datos
        puntaje (int): puntos logrados por el usuario en su partida
    """
    usuarios_previos = get_datos_usuarios(path)
    usuario_actualizado = None

    for usuario in usuarios_previos:
        if usuario_ingresado["nombre"] == usuario["nombre"]:
            stats = usuario["estadisticas"]
            stats["partidas_jugadas"] += 1
            
            if gano_partida:
                stats["partidas_ganadas"] += 1
            else:
                stats["partidas_perdidas"] += 1
            
            stats["porcentaje_victorias"] = (stats["partidas_ganadas"] / stats["partidas_jugadas"]) * 100

            stats["ultimo_tiempo"] = tiempo_total_str

            stats["mejor_puntaje"] = comparar_stats_usuarios(usuario, puntaje, "mejor_puntaje")

            if gano_partida:
                stats["mejor_tiempo"] = comparar_stats_usuarios(usuario, tiempo_total_str, "mejor_tiempo")

            usuario["partida"] = iniciar_datos_partida()
            usuario_actualizado = usuario
            break

    guardar_datos_usuarios(usuarios_previos, path)

    return usuario_actualizado


#def registrar_usuarios()


def formatear_tiempo_a_str(tiempo_segundos: float) -> str:


    """Formatea un tiempo en segundos a formato 'MM:SS'."""
    tiempo = strftime("%M:%S", gmtime(tiempo_segundos))



    return tiempo

def parcear_tiempo_a_segundos(tiempo_str: str) -> int:
    """Parcea un tiempo en formato 'MM:SS' a segundos enteros."""
    partes = tiempo_str.split(":")
    minutos = int(partes[0])
    segundos = int(partes[1])
    total_segundos = minutos * 60 + segundos
    return total_segundos




def comparar_stats_usuarios(usuario: dict, valor_a_comparar: str|int, tipo_comparacion: str):
    """Compara las estadisticas de un usuario con un valor dado, devolviendo el mejor segun el tipo de comparacion"""

    estadisticas_usuario = usuario["estadisticas"]
    valor_actual = estadisticas_usuario[tipo_comparacion]
    resultado = valor_actual

    if type(valor_a_comparar) == str:
        
        if estadisticas_usuario[tipo_comparacion] != "":
            tiempo_anterior_usuario_segs = parcear_tiempo_a_segundos(estadisticas_usuario[tipo_comparacion])
            tiempo_nuevo_usuario_segs = parcear_tiempo_a_segundos(valor_a_comparar)

            if tiempo_nuevo_usuario_segs < tiempo_anterior_usuario_segs:
                resultado = valor_a_comparar
        else:
            resultado = valor_a_comparar

    else:

        if valor_a_comparar > estadisticas_usuario[tipo_comparacion]:
            resultado = valor_a_comparar
        else:
            resultado = estadisticas_usuario[tipo_comparacion]

    return resultado