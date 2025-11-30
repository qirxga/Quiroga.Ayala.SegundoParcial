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


estado = get_estado_juego(ventana, ANCHO, fuente_base, path_palabras)

estado_login = estado["estado_login"]
estado_menu = estado["estado_menu"]
estado_juego = estado["estado_juego"]
tiempo_total_str = ""

setear_caption("Wordle")

running = True
#Al jugar, si justo hubo cambio de pantalla, no se ve el intento anterior en la nueva pantalla

tiempo = pygame.time.get_ticks()
#print(tiempo)
#print(tiempo)

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            alguno_activo = False
        if estado["pantalla"] == "login":
            usuario = manejar_eventos_login(event, estado, estado_login)
            print(usuario)
        elif estado["pantalla"] == "menu":
            print(usuario)
            manejar_eventos_menu(event, estado, estado_menu)
        elif estado["pantalla"] == "estadisticas":
            manejar_eventos_estadisticas(event, estado, ventana)
        elif estado["pantalla"] == "juego":
            tiempo_total_str = manejar_eventos_juego(event, estado, estado_juego, ventana)
            print(tiempo_total_str)
        elif estado["pantalla"] == "pantalla_final":
            print(tiempo_total_str)
            manejar_eventos_pantalla_final(event, estado, ventana, fuente_base, path_palabras, usuario, estado["puntaje"], estado["gano_partida"], tiempo_total_str)

    
    if estado["pantalla"] == "login":
        dibujar_pantalla_login(ventana, estado_login, fuente_base)
    elif estado["pantalla"] == "menu":
        dibujar_pantalla_menu(ventana, estado, fuente_base, estado_menu)
    elif estado["pantalla"] == "estadisticas":
        dibujar_pantalla_estadisticas(ventana, estado, fuente_base)
    elif estado["pantalla"] == "juego":
        dibujar_pantalla_juego(ventana, estado, fuente_chica, fuente_base_bold, estado_juego)
        #print(estado_juego["palabra_secreta"])
    elif estado["pantalla"] == "pantalla_final":
        dibujar_pantalla_final(ventana, ANCHO, ALTO, fuente_base, estado, estado_juego, fuente_chica)


    pygame.display.flip()

pygame.quit()
#endregion


