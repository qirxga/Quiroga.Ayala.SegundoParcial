from archivos_json import *
#from datos import *
from funciones import *
palabra = seleccionar_palabra(lista_categorias)

def iniciar_juego_completo(palabra_secreta : str) -> None:

    """Inicia el juego completo, manejando niveles, sesión y puntaje."""
    mensaje_inicio = get_mensaje_inicio_juego()
    print(mensaje_inicio)

    usuario = iniciar_sesion()
    #primera_palabra = seleccionar_palabra(lista_categorias)

    puntaje = 0 
    finalizo = False
    if usuario != {}:
        nivel = 1
        while nivel <= 5:
            paso = jugar_nivel(nivel, palabra_secreta)
            if paso:
                puntaje += 100
                nivel += 1

            else:
                break

        if nivel > 5:
                finalizo = True

        mostrar_resultado(finalizo, puntaje)
        guardar_datos_partida(usuario, puntaje)

iniciar_juego_completo(palabra)
