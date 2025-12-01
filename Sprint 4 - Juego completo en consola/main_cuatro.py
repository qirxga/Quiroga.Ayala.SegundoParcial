from archivos_json4 import *
from funciones4 import *
from time import *


def iniciar_juego_completo(mensaje_comodines: str) -> None:
    """Inicia el juego completo, manejando niveles, sesión y puntaje."""
    #Datos
    path_palabras = "palabras.csv"
    path_usuarios = "usuarios.json"
    lista_palabras_juego = seleccionar_palabras_nivel(path_palabras)
    data_usuarios = get_datos_usuarios(path_usuarios)

    print(get_mensaje_inicio_juego())


    #Login
    usuario = iniciar_sesion(data_usuarios)
    #Juego
    puntaje = 0 
    indice = 0
    gano_partida = False
    tiempo_total = 0

    if usuario != {}:
        print(mensaje_comodines)

        nivel = 1
        while nivel <= 3:

            nivel_completo, tiempo_nivel = jugar_nivel(nivel, seleccionar_palabra(lista_palabras_juego, indice), lista_palabras_juego, indice, usuario) #Nivel en el que se esta y primera palabra del array de palabras de la partida
            
            tiempo_total += tiempo_nivel
            
            if nivel_completo:
                puntaje += 100
                nivel += 1
                indice += 3
            else:
                break

        if nivel > 3:
            gano_partida = True


        tiempo_total_str = strftime("%M:%S", gmtime(tiempo_total))

        mostrar_resultado(gano_partida, puntaje)
        guardar_datos_partida(usuario, puntaje, gano_partida, tiempo_total_str)

iniciar_juego_completo("ℹ️  Recuerda que puedes usar tus comodines en cualquier momento del juego escribiendo la palabra 'comodin'.")