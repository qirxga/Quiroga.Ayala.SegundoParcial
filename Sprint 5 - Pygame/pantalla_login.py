from configuraciones import *
from utilidades_pygame import *
from funciones5 import *
from botones import *
from colores import *

def crear_elementos_login(ventana, ancho, fuente_base : pygame.font.Font, estado_colores):
    """Crea los elementos de la pantalla de login."""
    CENTRO_X = ancho // 2 
    POSICION_INPUT_USUARIO_Y = 275
    POSICION_INPUT_PASSWORD_Y = 350
    POSICION_INPUTS_X = 550
    TAMAÑO_INPUT_ANCHO = 400
    TAMAÑO_INPUT_ALTO = 50
    TAMAÑO_BOTON_INICIAR_SESION = (200, 60)
    POSICION_BOTON_INICIAR_SESION = (CENTRO_X, 600)
    color_input_fondo = estado_colores["input_fondo"]
    color_input_borde_activo=  estado_colores["input_activo"]
    color_input_borde_inactivo = estado_colores["input_borde"]

    input_usuario = crear_input(POSICION_INPUTS_X, POSICION_INPUT_USUARIO_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8, color_borde_inactivo=color_input_borde_inactivo, color_borde_activo=color_input_borde_activo, color_fondo=color_input_fondo)
    
    input_password = crear_input(POSICION_INPUTS_X, POSICION_INPUT_PASSWORD_Y, TAMAÑO_INPUT_ANCHO, TAMAÑO_INPUT_ALTO, fuente_base, max_len=8,  color_borde_inactivo=color_input_borde_inactivo, color_borde_activo=color_input_borde_activo, color_fondo=color_input_fondo)

    inputs = [input_usuario, input_password]

    boton_iniciar = crear_boton(ventana, TAMAÑO_BOTON_INICIAR_SESION, POSICION_BOTON_INICIAR_SESION, fuente_base, "Iniciar sesión", centrado=True)

    elementos_login = {
        "centro_x": CENTRO_X,
        "inputs": inputs,
        "boton_iniciar": boton_iniciar,
    }

    return elementos_login





def manejar_eventos_login(event : pygame.event, estado : dict, estado_login : dict):
    """Maneja los eventos de la pantalla de login."""

    elementos_login = estado_login["elementos_login"]

    inputs = elementos_login["inputs"]
    boton_iniciar_seision = elementos_login["boton_iniciar"]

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
            actualizar_estado_y_validar_usuario(nombre, password, estado_login, estado)

    if event.type == pygame.KEYDOWN:
        for input_caja in inputs:
            procesar_tecla_input(input_caja, event, cadena_menos_ultimo_caracter)
    
    


def actualizar_estado_y_validar_usuario(nombre : str, contrasenia : str, estado_login : dict, estado : dict) -> None:
    """Actualiza el estado del login y valida el usuario ingresado."""

    datos_usuarios = estado_login["datos_usuarios"]
    usuario = validar_datos_login(nombre, contrasenia, datos_usuarios)

    if usuario == {}: 
        estado_login["mensaje_error"] = "Usuario o contraseña incorrectos."
        estado_login["duracion_mensaje_miliseg"] = pygame.time.get_ticks()
    else: 
        estado["usuario"] = usuario
        estado["pantalla"] = "menu"


def dibujar_pantalla_login(ventana : pygame.surface, estado_login : dict, fuente : pygame.font.Font, estado_colores : dict, fuente_titulo : pygame.font.Font) -> None:
    """Dibuja la pantalla de login."""

    color_primario = estado_colores["primario"]
    color_secundario = estado_colores["secundario"]

    colorear_ventana(ventana, estado_colores)
    color_texto = estado_colores["texto"]


    POSICION_TITULO_Y = 100
    POSICION_SUBTITULO_Y = 175
    POSICION_LABEL_USUARIO_Y = 300
    POSICION_LABEL_PASSWORD_Y = 375
    POSICION_LABELS_X = 400
    POSICION_MENSAJE_ERROR_Y = 500


    elementos_login = estado_login["elementos_login"]


    centro_x = elementos_login["centro_x"]
    inputs = elementos_login["inputs"]
    boton_iniciar = elementos_login["boton_iniciar"]


    dibujar_texto(ventana, "WORDLE", centro_x, POSICION_TITULO_Y, fuente_titulo, color_primario)
    dibujar_texto(ventana, "Inicia sesión para continuar", centro_x, POSICION_SUBTITULO_Y, fuente, color_secundario)
    dibujar_texto(ventana, "Usuario:", POSICION_LABELS_X, POSICION_LABEL_USUARIO_Y, fuente, color_texto)
    dibujar_texto(ventana, "Contraseña:", POSICION_LABELS_X, POSICION_LABEL_PASSWORD_Y, fuente, color_texto)

    for input in inputs:
        dibujar_input(ventana, input)

    
    crear_mensaje_error(ventana, estado_login, centro_x, POSICION_MENSAJE_ERROR_Y, fuente)

    dibujar_boton(boton_iniciar)































