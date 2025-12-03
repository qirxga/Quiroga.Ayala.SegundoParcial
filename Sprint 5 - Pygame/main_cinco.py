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
from funciones_main import *
from colores import *
#endregion

#region juego
pygame.init()


setear_caption("Wordle")


ANCHO = 1400
ALTO = 1000

ventana = setear_dimensiones_ventana(1400, 1000)

path_palabras = get_path_palabras()
path_usuarios = get_path_usuarios()

estado_fuentes = get_estado_fuentes()
estado_colores = get_estado_colores()
estado = get_estado_juego(ventana, ANCHO, estado_fuentes["base"], path_palabras, path_usuarios)

estado_login = estado["estado_login"]
estado_menu = estado["estado_menu"]
estado_juego = estado["estado_juego"]

setear_caption("Wordle")

estado_audio = crear_estado_audio()
#cargar_musica(estado_audio)

running = True


tiempo = pygame.time.get_ticks()

while running:
    for event in pygame.event.get():

        running = manejar_cierre_juego(event)
        manejar_eventos_main(event, ventana, estado, estado_login, estado_menu, estado_juego, estado_fuentes["base"], path_palabras, path_usuarios)
        
    manejar_musica(estado, estado_audio)
    manejar_dibujar_juego(ventana, estado, estado_login, estado_menu, estado_juego, estado_fuentes["base"], estado_fuentes["base_bold"], estado_fuentes["titulo"], estado_fuentes["chica_bold"], ANCHO, ALTO, estado_colores)
    

    pygame.display.flip()

pygame.quit()


#endregion


