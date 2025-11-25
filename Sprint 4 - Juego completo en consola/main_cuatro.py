from archivos_json4 import *
#from datos import *
from funciones4 import *
from time import *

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
    gano_partida = False
    
    if usuario != {}:

        nivel = 1
        while nivel <= 3:

            nivel_completo = jugar_nivel(nivel, seleccionar_palabra(lista_palabras_juego, indice), lista_palabras_juego, indice, usuario) #Nivel en el que se esta y primera palabra del array de palabras de la partida
            
            
            if nivel_completo:
                puntaje += 100
                nivel += 1
                indice += 3
            else:
                break

        if nivel > 3:
                gano_partida = True

        mostrar_resultado(gano_partida, puntaje)
        guardar_datos_partida(usuario, puntaje)

iniciar_juego_completo()