from pantalla_login import *
from pantalla_menu import *
from pantalla_estadisticas import *
from pantalla_juego import *
from pantalla_final import *


def manejar_dibujar_juego(ventana, estado, estado_login, estado_menu, estado_juego, fuente_base, fuente_base_bold, fuente_chica, ANCHO, ALTO):
    if estado["pantalla"] == "login":
        dibujar_pantalla_login(ventana, estado_login, fuente_base)
    elif estado["pantalla"] == "menu":
        dibujar_pantalla_menu(ventana, estado, fuente_base, estado_menu)
    elif estado["pantalla"] == "estadisticas":
        dibujar_pantalla_estadisticas(ventana, estado, fuente_base)
    elif estado["pantalla"] == "juego":
        dibujar_pantalla_juego(ventana, estado, fuente_chica, fuente_base_bold, estado_juego)
        print(estado_juego["palabra_secreta"])
    elif estado["pantalla"] == "pantalla_final":
        dibujar_pantalla_final(ventana, ANCHO, ALTO, fuente_base, estado, estado_juego, fuente_chica)

def manejar_eventos_main(event, ventana, estado, estado_login, estado_menu, estado_juego, fuente_base, path_palabras, tiempo_total_str, path_usuarios):

    if estado["pantalla"] == "login":
        manejar_eventos_login(event, estado, estado_login)
    elif estado["pantalla"] == "menu":
        manejar_eventos_menu(event, estado, estado_menu)
    elif estado["pantalla"] == "estadisticas":
        manejar_eventos_estadisticas(event, estado, ventana)
    elif estado["pantalla"] == "juego":
        tiempo_total_str = manejar_eventos_juego(event, estado, estado_juego, ventana)
    elif estado["pantalla"] == "pantalla_final":
        manejar_eventos_pantalla_final(event, estado, ventana, fuente_base, path_palabras, tiempo_total_str, path_usuarios)




def manejar_cierre_juego(event):
    running = True
    if event.type == pygame.QUIT:
        running = False
    return running