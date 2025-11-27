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
#endregion

#region juego
pygame.init()


setear_caption("Wordle")


ANCHO = 1400
ALTO = 1000

ventana = setear_dimensiones_ventana(1400, 1000)
fuente_base = get_fuente_base()

estado = get_estado_juego(ventana, ANCHO)

estado_login = estado["estado_login"]



setear_caption("Wordle")

running = True


while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            alguno_activo = False
        if estado["pantalla"] == "login":
            manejar_eventos_login(event, estado, estado_login)

    
    if estado["pantalla"] == "login":
        dibujar_pantalla_login(ventana, estado_login)

    elif estado["pantalla"] == "menu":
        ventana.fill(pygame.color.Color("lightblue"))
        


    pygame.display.flip()

pygame.quit()
#endregion


