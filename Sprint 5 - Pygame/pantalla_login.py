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

def crear_elementos_login(ventana, ancho):
    fuente_base = get_fuente_base()

    CENTRO_X = ancho // 2 
    POSICION_INPUT_USUARIO_Y = 275
    POSICION_INPUT_PASSWORD_Y = 350
    POSICION_INPUTS_X = 550
    TAMAÑO_INPUT_ANCHO = 400
    TAMAÑO_INPUT_ALTO = 50
    TAMAÑO_BOTON_INICIAR_SESION = (200, 60)
    POSICION_BOTON_INICIAR_SESION = (CENTRO_X, 600)

    input_usuario = crear_input(POSICION_INPUTS_X, POSICION_INPUT_USUARIO_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8)
    input_password = crear_input(POSICION_INPUTS_X, POSICION_INPUT_PASSWORD_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8)
    inputs = [input_usuario, input_password]

    boton_iniciar = crear_boton(ventana, TAMAÑO_BOTON_INICIAR_SESION, POSICION_BOTON_INICIAR_SESION, fuente_base, "Iniciar sesión", centrado=True)

    elementos_login = {
        "fuente": fuente_base,
        "centro_x": CENTRO_X,
        "inputs": inputs,
        "boton_iniciar": boton_iniciar,
    }

    return elementos_login





def manejar_eventos_login(event : pygame.event, estado : dict, estado_login : dict):

    elementos_login = estado_login["elementos_login"]

    inputs = elementos_login["inputs"]
    boton_iniciar_seision = elementos_login["boton_iniciar"]

    DURACION_ERROR = 5000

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

        if boton_iniciar_seision["rectangulo"].collidepoint(event.pos) and event.button == 1:

            nombre = inputs[0]["texto"]
            password = inputs[1]["texto"]
            usuario = validar_datos_login(nombre, password, estado_login["datos_usuarios"])

            if usuario == {}: 
                estado_login["mensaje_error"] = "Usuario o contraseña incorrectos."
                estado_login["duracion_mensaje_miliseg"] = pygame.time.get_ticks() + DURACION_ERROR
            else: 
                estado_login["usuario"] = usuario
                estado["pantalla"] = "menu"

    if event.type == pygame.KEYDOWN:
        for input_caja in inputs:
            procesar_tecla_input(input_caja, event, cadena_menos_ultimo_caracter)



def dibujar_pantalla_login(ventana : pygame.surface, estado_login : dict):
    ventana.fill(get_color_ventana())

    POSICION_TITULO_Y = 100
    POSICION_SUBTITULO_Y = 175
    POSICION_LABEL_USUARIO_Y = 300
    POSICION_LABEL_PASSWORD_Y = 375
    POSICION_LABELS_X = 400
    POSICION_MENSAJE_ERROR_Y = 500


    elementos_login = estado_login["elementos_login"]


    fuente = get_fuente_base()
    centro_x = elementos_login["centro_x"]
    inputs = elementos_login["inputs"]
    boton_iniciar = elementos_login["boton_iniciar"]


    dibujar_texto(ventana, "WORDLE", centro_x, POSICION_TITULO_Y, fuente, "black")
    dibujar_texto(ventana, "Inicia sesión para continuar", centro_x, POSICION_SUBTITULO_Y, fuente, "black")
    dibujar_texto(ventana, "Usuario:", POSICION_LABELS_X, POSICION_LABEL_USUARIO_Y, fuente, "black")
    dibujar_texto(ventana, "Contraseña:", POSICION_LABELS_X, POSICION_LABEL_PASSWORD_Y, fuente, "black")

    for input in inputs:
        dibujar_input(ventana, input)

    manejar_tiempo(ventana, estado_login, centro_x, POSICION_MENSAJE_ERROR_Y, fuente)

    dibujar_boton(boton_iniciar)



def manejar_tiempo(ventana : pygame.surface, estado_login : dict, centro_x, posicion_y, fuente):
    tiempo_ahora = pygame.time.get_ticks()
    if estado_login["mensaje_error"] != "" and tiempo_ahora < estado_login["duracion_mensaje_miliseg"]:
        dibujar_texto(ventana, estado_login["mensaje_error"], centro_x, posicion_y, fuente, "red")
    elif tiempo_ahora >= estado_login["duracion_mensaje_miliseg"]:
        estado_login["mensaje_error"] = ""




























