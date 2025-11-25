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

def cadena_menos_ultimo_caracter(cadena):
    cadena_final = "" 
    for i in range(len(cadena) - 1):
        cadena_final += cadena[i]
    return cadena_final


#region juego
pygame.init()

ANCHO = 1400
ALTO = 1000

CENTRO_X = ANCHO // 2 
POSICION_TITULO_Y = 100

ventana = setear_dimensiones_ventana(1400, 1000)
texto_user = ""
texto_password = ""

rectangulo_input_usuario = pygame.Rect(550, POSICION_TITULO_Y + 180, 400, 50)
rectangulo_input_password = pygame.Rect(550, POSICION_TITULO_Y + 250, 400, 50)

color = pygame.Color("lightskyblue3")
input_usuario_active = False
input_password_active = False
setear_caption("Wordle")

running = True
boton_iniciar_sesion = crear_boton(ventana, (200, 60), (CENTRO_X,600), get_fuente_base(),"iniciar sesion", centrado=True)

while running:
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if rectangulo_input_usuario.collidepoint(event.pos):

                input_usuario_active = True
                input_password_active = False

            elif rectangulo_input_password.collidepoint(event.pos):

                input_password_active = True
                input_usuario_active = False
            else:
                input_usuario_active = False
                input_password_active = False

        if event.type == pygame.KEYDOWN:
            if input_usuario_active:
                if event.key == pygame.K_BACKSPACE:
                    texto_user = cadena_menos_ultimo_caracter(texto_user)
                elif len(texto_user) < 8:
                    texto_user += event.unicode

            elif input_password_active:
                if event.key == pygame.K_BACKSPACE:
                    texto_password = cadena_menos_ultimo_caracter(texto_password)
                elif len(texto_password) < 8:
                    texto_password += event.unicode

    # Pintar fondo
    ventana.fill(get_color_ventana())
    pygame.draw.rect(ventana, color, rectangulo_input_usuario, 2)
    pygame.draw.rect(ventana, color, rectangulo_input_password, 2)
    dibujar_texto(ventana, "WORDLE", CENTRO_X, POSICION_TITULO_Y, get_fuente_base(), "black")
    dibujar_texto(ventana, "Inicia sesion para continuar", CENTRO_X, POSICION_TITULO_Y + 75, get_fuente_base(), "black")
    dibujar_texto(ventana, "Usuario:", CENTRO_X - 300, POSICION_TITULO_Y + 200, get_fuente_base(), "black")
    dibujar_texto(ventana, "Contrasenia: ", CENTRO_X - 300, POSICION_TITULO_Y + 275, get_fuente_base(), "black")
    dibujar(boton_iniciar_sesion)



    text_superfice_user = get_fuente_base().render(texto_user, True, (0,0,0) )
    text_superfice_password = get_fuente_base().render(texto_password, True, (0,0,0) )

    ventana.blit(text_superfice_user, (rectangulo_input_usuario.x + 5, rectangulo_input_usuario.y + 5))
    ventana.blit(text_superfice_password, (rectangulo_input_password.x + 5, rectangulo_input_password.y + 5))




    # Actualizar pantalla
    pygame.display.flip()

pygame.quit()
#endregion


