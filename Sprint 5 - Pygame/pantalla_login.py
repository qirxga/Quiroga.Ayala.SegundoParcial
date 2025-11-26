#region imports

import pygame
from configuraciones import *
from utilidades_pygame import *
from utlidadades5 import *
from funciones5 import *
from archivos_csv5 import *
from archivos_json5 import *
from botones import *

#endregion

def iniciar_pantalla_login(ventana: pygame.surface,):

    ANCHO = ventana.get_width()
    ALTO = ventana.get_height()

    CENTRO_X = ANCHO // 2 
    POSICION_TITULO_Y = 100

    fuente_base = get_fuente_base()

    input_usuario = crear_input(550, POSICION_TITULO_Y + 180, 400, 50, fuente_base, max_len=8)
    input_password = crear_input(550, POSICION_TITULO_Y + 250, 400, 50, fuente_base, max_len=8)
    inputs = [input_usuario, input_password]

    running = True
    boton_iniciar_sesion = crear_boton(ventana, (200, 60), (CENTRO_X,600), get_fuente_base(),"iniciar sesion", centrado=True)

    while running:
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                alguno_activo = False
                for input_caja in inputs:
                    if input_caja["rect"].collidepoint(event.pos):
                        input_caja["activo"] = True
                        alguno_activo = True
                    else:
                        input_caja["activo"] = False
                if not alguno_activo:
                    for caja in inputs:
                        caja["activo"] = False

            if event.type == pygame.KEYDOWN:
                for input_caja in inputs:
                    procesar_tecla_input(input_caja, event, cadena_menos_ultimo_caracter)

        # Pintar fondo
        ventana.fill(get_color_ventana())
        
        dibujar_input(ventana, input_usuario)
        dibujar_input(ventana, input_password)
        dibujar_texto(ventana, "WORDLE", CENTRO_X, POSICION_TITULO_Y, get_fuente_base(), "black")
        dibujar_texto(ventana, "Inicia sesion para continuar", CENTRO_X, POSICION_TITULO_Y + 75, get_fuente_base(), "black")
        dibujar_texto(ventana, "Usuario:", CENTRO_X - 300, POSICION_TITULO_Y + 200, get_fuente_base(), "black")
        dibujar_texto(ventana, "Contrasenia: ", CENTRO_X - 300, POSICION_TITULO_Y + 275, get_fuente_base(), "black")
        dibujar(boton_iniciar_sesion)



        pygame.display.flip()

