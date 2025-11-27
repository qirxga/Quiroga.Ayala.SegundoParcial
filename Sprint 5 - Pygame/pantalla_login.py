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

def crear_pantalla_login(ventana, ancho):
    fuente_base = get_fuente_base()

    CENTRO_X = ancho // 2 
    POSICION_INPUT_USUARIO_Y = 200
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
        "input_usuario": input_usuario,
        "input_password": input_password,
        "boton_iniciar": boton_iniciar,
    }
    return elementos_login


def validar_datos_login(nombre_ingresado: str, clave_ingresada: str, data_usuarios: list):
    """Valida los datos ingresados por el usuario para iniciar sesion o crear uno nuevo"""
    usuario_valido = {}

    for usuario in data_usuarios:
        if usuario["nombre"] == nombre_ingresado and usuario["contrasena"] == clave_ingresada:
            usuario_valido = usuario
        elif usuario["nombre"] != nombre_ingresado and usuario["contrasena"] != clave_ingresada:
            usuario_valido = agregar_usuario(nombre_ingresado, clave_ingresada)

    return usuario_valido


def manejar_eventos_login(event, elementos_login, datos_usuarios):
    """
    Devuelve:
    - None si se queda en login
    - "juego" si debe pasar a la pantalla de juego
    """
    inputs = elementos_login["inputs"]
    boton_iniciar_seision = elementos_login["boton_iniciar"]

    pantalla_actual = None
    diccionario_usuario = {}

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

        if boton_iniciar_seision["rectangulo"].collidepoint(event.pos):
            usuario = elementos_login["input_usuario"]["texto"]
            password = elementos_login["input_password"]["texto"]
            diccionario_usuario = validar_datos_login(usuario, password, datos_usuarios)
    
    if event.type == pygame.KEYDOWN:
        for input_caja in inputs:
            procesar_tecla_input(input_caja, event, cadena_menos_ultimo_caracter)

    return pantalla_actual


def dibujar_pantalla_login(ventana, datos_login):
    ventana.fill(get_color_ventana())

    POSICION_TITULO_Y = 100
    POSICION_SUBTITULO_Y = 175
    POSICION_LABEL_USUARIO_Y = 300
    POSICION_LABEL_PASSWORD_Y = 375
    POSICION_LABELS_X = 400

    fuente = get_fuente_base()
    centro_x = datos_login["centro_x"]

    input_usuario = datos_login["input_usuario"]
    input_password = datos_login["input_password"]
    boton_iniciar = datos_login["boton_iniciar"]


    dibujar_texto(ventana, "WORDLE", centro_x, POSICION_TITULO_Y, fuente, "black")
    dibujar_texto(ventana, "Inicia sesión para continuar", centro_x, POSICION_SUBTITULO_Y, fuente, "black")
    dibujar_texto(ventana, "Usuario:", POSICION_LABELS_X, POSICION_LABEL_USUARIO_Y, fuente, "black")
    dibujar_texto(ventana, "Contraseña:", POSICION_LABELS_X, POSICION_LABEL_PASSWORD_Y, fuente, "black")

    dibujar_input(ventana, input_usuario)
    dibujar_input(ventana, input_password)

    dibujar_boton(boton_iniciar)


def iniciar_pantalla_login(ventana: pygame.surface,):

    ANCHO = ventana.get_width()
    ALTO = ventana.get_height()

    CENTRO_X = ANCHO // 2 
    POSICION_TITULO_Y = 100
    POSICION_INPUT_USUARIO_Y = 200
    POSICION_INPUT_PASSWORD_Y = 350
    POSICION_INPUTS_X = 550
    TAMAÑO_INPUT_ANCHO = 400
    TAMAÑO_INPUT_ALTO = 50
    TAMAÑO_BOTON_INICIAR_SESION = (200, 60)
    POSICION_BOTON_INICIAR_SESION = (CENTRO_X, 600)

    fuente_base = get_fuente_base()

    input_usuario = crear_input(POSICION_INPUTS_X, POSICION_INPUT_USUARIO_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8)
    input_password = crear_input(POSICION_INPUTS_X, POSICION_INPUT_PASSWORD_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8)
    inputs = [input_usuario, input_password]

    running = True
    boton_iniciar_sesion = crear_boton(ventana, TAMAÑO_BOTON_INICIAR_SESION, POSICION_BOTON_INICIAR_SESION, fuente_base, "iniciar sesion", centrado=True)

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
        dibujar_boton(boton_iniciar_sesion)



        pygame.display.flip()

