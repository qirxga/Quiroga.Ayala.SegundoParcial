from archivos_json4 import *
from funciones4 import *


def iniciar_juego_completo() -> None:
    """Inicia el juego completo, manejando niveles, sesión y puntaje."""
    #Datos
    lista_palabras_juego = seleccionar_palabras_nivel()
    data_usuarios = get_datos_usuarios()

    print(get_mensaje_inicio_juego())


    #Login
    usuario = iniciar_sesion(data_usuarios)
    #Juego
    puntaje = 0 
    indice = 0
    finalizo_juego = False
    tiempo_total = 0

    if usuario != {}:

        nivel = 1
        while nivel <= 3:

            nivel_completo, tiempo_nivel = jugar_nivel(nivel, seleccionar_palabra(lista_palabras_juego, indice), lista_palabras_juego, indice, usuario) #Nivel en el que se esta y primera palabra del array de palabras de la partida
            
            tiempo_total += tiempo_nivel
            
            if nivel_completo:
                puntaje += 100
                nivel += 1
                indice += 3
            else:
                finalizo_juego = True
                break

        mostrar_resultado(finalizo_juego, puntaje)
        guardar_datos_partida(usuario, puntaje, finalizo_juego, tiempo_total)

iniciar_juego_completo()