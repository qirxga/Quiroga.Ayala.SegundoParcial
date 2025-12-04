from pantalla_login import *
from pantalla_menu import *
from pantalla_estadisticas import *
from pantalla_juego import *
from pantalla_final import *


def manejar_dibujar_juego(ventana : pygame.Surface, estado  : dict, estado_login : dict, estado_menu : dict, estado_juego : dict, fuente_base : pygame.font.Font, fuente_base_bold : pygame.font.Font, fuente_titulo : pygame.font.Font, fuente_chica : pygame.font.Font, ANCHO : int, ALTO: int, estado_colores : dict):
    """Maneja el dibujo de las diferentes pantallas del juego."""
    if estado["pantalla"] == "login":
        dibujar_pantalla_login(ventana, estado_login, fuente_base, estado_colores, fuente_titulo)
    elif estado["pantalla"] == "menu":
        dibujar_pantalla_menu(ventana, estado, fuente_base, estado_menu, estado_colores, fuente_titulo)
        dibujar_pantalla_menu(ventana, estado, fuente_base, estado_menu, estado_colores, fuente_titulo)
    elif estado["pantalla"] == "estadisticas":
        dibujar_pantalla_estadisticas(ventana, estado, fuente_base, fuente_titulo, estado_colores)
    elif estado["pantalla"] == "juego":
        dibujar_pantalla_juego(ventana, estado, fuente_base, estado_juego, estado_colores)
        dibujar_pantalla_juego(ventana, estado, fuente_base, estado_juego, estado_colores)
        print(estado_juego["palabra_secreta"])
    elif estado["pantalla"] == "pantalla_final":
        dibujar_pantalla_final(ventana, ANCHO, ALTO, fuente_titulo, estado, estado_juego, fuente_base, estado_colores)
        dibujar_pantalla_final(ventana, ANCHO, ALTO, fuente_titulo, estado, estado_juego, fuente_base, estado_colores)

def manejar_eventos_main(event : pygame.event, ventana : pygame.Surface, estado : dict, estado_login : dict, estado_menu : dict, estado_juego : dict, fuente_base : pygame.font.Font, path_palabras : str, path_usuarios : str):
    """Maneja los eventos principales del juego según la pantalla actual."""
    if estado["pantalla"] == "login":
        manejar_eventos_login(event, estado, estado_login)
    elif estado["pantalla"] == "menu":
        manejar_eventos_menu(event, estado, estado_menu)
    elif estado["pantalla"] == "estadisticas":
        manejar_eventos_estadisticas(event, estado, ventana)
    elif estado["pantalla"] == "juego":
        manejar_eventos_juego(event, estado, estado_juego, ventana, fuente_base)
        manejar_eventos_juego(event, estado, estado_juego, ventana, fuente_base)
    elif estado["pantalla"] == "pantalla_final":
        manejar_eventos_pantalla_final(event, estado, ventana, fuente_base, path_palabras, path_usuarios)

def manejar_cierre_juego(event : pygame.event):
    """Maneja el cierre del juego."""
    running = True
    if event.type == pygame.QUIT:
        running = False
    return running

def poner_icono_juego():
    """Establece el icono del juego."""
    icono = pygame.image.load("icono_juego.png")
    pygame.display.set_icon(icono)