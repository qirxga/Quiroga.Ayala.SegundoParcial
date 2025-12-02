#region imports
import pygame
from configuraciones import *
from utilidades_pygame import *
from utlidadades5 import *
from funciones5 import *
from archivos_csv5 import *
from archivos_json5 import *
from botones import *
from pantalla_login import *
from estado_juego import *
from pantalla_menu import *
from pantalla_estadisticas import *
from pantalla_juego import *
from pantalla_final import *
from musica import *
from funciones_main import *
#endregion

#region juego
pygame.init()


setear_caption("Wordle")


ANCHO = 1400
ALTO = 1000

ventana = setear_dimensiones_ventana(1400, 1000)


fuente_base = get_fuente_base()
fuente_base_bold = get_fuente_base_bold()
fuente_chica = get_fuente_overlay()
fuente_titulo = get_fuente_titulo()

path_palabras = "palabras.csv"
path_usuarios = get_path_usuarios()

estado = get_estado_juego(ventana, ANCHO, fuente_base, path_palabras, path_usuarios)

estado_login = estado["estado_login"]
estado_menu = estado["estado_menu"]
estado_juego = estado["estado_juego"]
tiempo_total_str = ""

setear_caption("Wordle")

estado_audio = crear_estado_audio()
cargar_musica(estado_audio)

running = True





tiempo = pygame.time.get_ticks()

while running:
    for event in pygame.event.get():

        running = manejar_cierre_juego(event)
        tiempo_total_str = manejar_eventos_main(event, ventana, estado, estado_login, estado_menu, estado_juego, fuente_base, path_palabras, tiempo_total_str, path_usuarios)
        
    manejar_musica(estado, estado_audio)
    manejar_dibujar_juego(ventana, estado, estado_login, estado_menu, estado_juego, fuente_base, fuente_base_bold, fuente_chica, ANCHO, ALTO)
    

    pygame.display.flip()

pygame.quit()

#endregion


