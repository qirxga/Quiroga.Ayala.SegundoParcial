import json

PATH = "usuarios.json"

def get_datos_usuarios() -> list:
    with open(PATH, "r") as archivo_usuarios:
        datos = json.load(archivo_usuarios)
        return datos

def get_array_dato_sobre_usuario(datos_usuarios : list, busqueda : str) -> list:
    lista_usuarios = []
    for usuario in datos_usuarios:
        lista_usuarios += [usuario[busqueda]]

    return lista_usuarios


#def get_array_contrase

def guardar_datos_usuarios(datos : list):
    with open(PATH, "w") as archivo_usuarios:
        json.dump(datos, archivo_usuarios, indent=4 )

#data = get_datos_usuarios()
def iniciar_estadisticas()-> dict:
    estadisticas_iniciadas = {}
    estadisticas_iniciadas["partidas_jugadas"] = 0
    estadisticas_iniciadas["mejor_puntaje"] = 0
    estadisticas_iniciadas["partidas_ganadas"] = 0
    estadisticas_iniciadas["partidas_perdidas"] = 0
    estadisticas_iniciadas["porcentaje_victorias"] = 0.0
    estadisticas_iniciadas["mejor_tiempo"] = 0.0

    return estadisticas_iniciadas




def agregar_usuario(nombre : str, contrasenia : str):
    datos_usuarios = get_datos_usuarios()
    diccionario_nuevo_user = {}
    diccionario_nuevo_user["nombre"] = nombre
    diccionario_nuevo_user["contrasena"] = contrasenia
    diccionario_nuevo_user["estadisticas"] = iniciar_estadisticas()
    diccionario_nuevo_user["partida"] = iniciar_datos_partida()

    datos_usuarios.append(diccionario_nuevo_user)
    guardar_datos_usuarios(datos_usuarios)
    
    return diccionario_nuevo_user
        
def registrar_uso_comodin(usuario : dict, comodin_usado : str):
    usuarios_previos = get_datos_usuarios()
    for user in usuarios_previos:
        if usuario["nombre"] == user["nombre"]:
            user["partida"][comodin_usado] = False
    guardar_datos_usuarios(usuarios_previos)

def iniciar_datos_partida():
    datos_partida_iniciados = {}
    datos_partida_iniciados["comodin_letra"] = True
    datos_partida_iniciados["comodin_categoria"] = True
    datos_partida_iniciados["comodin_vidas"] = True
    datos_partida_iniciados["ultima_palabra_erronea"] = ""

    return datos_partida_iniciados



def guardar_datos_partida(usuario_ingresado : dict, puntaje: int):
    usuarios_previos = get_datos_usuarios()

    for usuario in usuarios_previos:
        if usuario_ingresado["nombre"] == usuario["nombre"]:
            stats = usuario["estadisticas"]
            stats["partidas_jugadas"] += 1
            if puntaje > stats["mejor_puntaje"]:
                stats["mejor_puntaje"] = puntaje

            usuario["partida"] = iniciar_datos_partida()


            break
    guardar_datos_usuarios(usuarios_previos)







#def registrar_usuarios()


