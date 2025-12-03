import pygame
from archivos_json5 import agregar_usuario
from archivos_csv5 import *
from utlidadades5 import *
from botones import *

def validar_datos_login(nombre_ingresado: str, clave_ingresada: str, data_usuarios: list):
    """Valida los datos ingresados por el usuario para iniciar sesion o crear uno nuevo"""
    usuario_valido = None
    path = get_path_usuarios()
    
    for usuario in data_usuarios:
        if usuario["nombre"] == nombre_ingresado:
            usuario_valido = usuario
            break

    if usuario_valido == None:
        usuario_valido = agregar_usuario(nombre_ingresado, clave_ingresada, path)
    

    if usuario_valido["contrasena"] != clave_ingresada:
        usuario_valido = {}




    return usuario_valido #si no encontrro el usuario devuelve un diccionario vacio, si encontre devuelve el dict del usuario

def get_path_image_volver() -> str:
    """Devuelve el path de la imagen del boton volver"""
    PATH_IMAGE_BOTON_VOLVER = "flecha_volver.png"

    return PATH_IMAGE_BOTON_VOLVER
    


def dibujar_texto(surface : pygame.Surface, texto, posicion_x, posicion_y, font, color):
    "Dibuja un texto centrado en la posicion (posicion_x, posicion_y)"
    superficie = font.render(str(texto), True, color)
    rectangulo = superficie.get_rect(center=(posicion_x,posicion_y))
    surface.blit(superficie, rectangulo)
    


def crear_input(posicion_x, posicion_y, ancho_input, alto_input, fuente, max_len=20,
                color_borde_inactivo="lightskyblue3",
                color_borde_activo="red2",
                color_texto="black",
                color_fondo="white"
                ) -> dict:
    """
    Crea y devuelve un diccionario con toda la info del input.
    """

    rect = pygame.Rect(posicion_x, posicion_y, ancho_input, alto_input)

    input_box = {}

    input_box["rect"] = rect
    input_box["texto"] = ""
    input_box["activo"] = False
    input_box["fuente"] = fuente
    input_box["max_len"] = max_len
    input_box["color_borde_inactivo"] = pygame.Color(color_borde_inactivo)
    input_box["color_borde_activo"] = pygame.Color(color_borde_activo)
    input_box["color_texto"] = pygame.Color(color_texto)
    input_box["color_fondo"] = pygame.Color(color_fondo)



    return input_box

def procesar_tecla_input(input: dict, evento, cadena_menos_ultimo_caracter) -> None:
    """
    Modifica el texto de la caja en base a la tecla presionada,
    solo si la caja está activa.
    """
    if input["activo"]:
        if evento.key == pygame.K_BACKSPACE:
            input["texto"] = cadena_menos_ultimo_caracter(input["texto"])
        else:
            if len(input["texto"]) < input["max_len"]:
                input["texto"] += evento.unicode


def dibujar_input(surface: pygame.Surface, input: dict, es_input_juego : bool = False) -> None:
    """Dibuja el input en la surface dada."""
    rect = input["rect"]

    pygame.draw.rect(surface, input["color_fondo"], rect, border_radius=15)

    color_borde = input["color_borde_inactivo"] 
    if input["activo"]:
        color_borde = input["color_borde_activo"]
    
    #else input["color_borde_inactivo"]
    pygame.draw.rect(surface, color_borde, rect, 3, border_radius=15)

    texto_mostrar = input["texto"]

    superficie_texto = input["fuente"].render(texto_mostrar, True, input["color_texto"])
    if es_input_juego:
        surface.blit(superficie_texto, (rect.x * 1.8, rect.y + 20))
    else:
        surface.blit(superficie_texto, (rect.x + 10, rect.y + 10))


def crear_mensaje_error(ventana: pygame.surface, estado_variable: dict, centro_x: int, posicion_y: int, fuente_base: pygame.font.Font):
    """Dibuja un mensaje de error en la ventana si existe y su duración no ha expirado."""
    tiempo_actual = pygame.time.get_ticks()
    duracion_mensaje_milisegundos = estado_variable["duracion_mensaje_miliseg"] + 2000
    mensaje_error = estado_variable["mensaje_error"]

    if mensaje_error != "" and tiempo_actual < duracion_mensaje_milisegundos:
        dibujar_texto(ventana, mensaje_error, centro_x, posicion_y, fuente_base, "red")
    elif tiempo_actual >= duracion_mensaje_milisegundos:
        estado_variable["mensaje_error"] = ""


def avanzar_a_siguiente_palabra(estado_juego : dict) -> None:
    """Avanza al siguiente palabra en la lista de palabras del juego."""
    palabras = estado_juego["palabras"]
    indice = estado_juego["indice_palabra"] + 1

    estado_juego["indice_palabra"] = indice
    nueva_secreta = palabras[indice]["palabra"]
    estado_juego["palabra_secreta"] = nueva_secreta
    input_palabra = estado_juego["elementos_juego"]["input_palabra"]
    input_palabra["texto"] = ""


def resetear_tablero(estado_juego : dict) -> None:
    """Resetea el tablero de juego para una nueva ronda o nivel."""
    estado_juego["elementos_juego"]["input_palabra"]["texto"] = ""
    estado_juego["intentos_realizados"] = 0
    estado_juego["resultados"] = []


def resetear_estado_juego(estado_juego : dict, estado : dict, path) -> None:
    """Resetea el estado del juego para iniciar una nueva partida."""
    estado_juego["nivel_actual"] = 1
    estado_juego["ronda_actual"] = 1
    estado_juego["vidas_restantes"] = 9
    estado_juego["indice_palabra"] = 0
    #palabras = estado_juego["palabras"]
    estado_juego["palabras"] = seleccionar_palabras_nivel(path)
    estado_juego["palabra_secreta"] = estado_juego["palabras"][0]["palabra"]
    estado_juego["resultados"] = []
    estado_juego["intentos_realizados"] = 0
    estado["puntaje"] = 0
    estado["gano_partida"] = None
    estado["tiempo_total_de_juego_str"] = ""


def evaluar_palabra_colores(palabra : str, palabra_secreta : str) -> list:
    """Devuelve una lista con los colores correspondientes a la evaluacion de la palabra ingresada."""
    lista_colores = []

    for i in range(len(palabra)):
        letra_actual = palabra[i]
        letra_secreta = palabra_secreta[i]
        presente = ver_si_esta_letra_en_palabra(letra_actual, palabra_secreta)

        if letra_actual == letra_secreta:
            lista_colores.append("green")
        elif presente:
            lista_colores.append("yellow")
        else:
            lista_colores.append("red")

    return lista_colores


def get_boton_volver_flecha(ventana : pygame.Surface) -> dict:
    """Devuelve el boton con la imagen de flecha para volver."""
    tamaño_boton_volver = (75, 75)
    posicion_boton_volver = (100, 100)
    path_imagen = get_path_image_volver()
    boton_volver = crear_boton(ventana, tamaño_boton_volver, posicion_boton_volver, path_image=path_imagen, centrado=True)

    return boton_volver


def get_boton_volver_texto(ventana : pygame.Surface, fuente : pygame.font.Font, posicion_x : int, posicion_y : int) -> dict:
    """Devuelve el boton con el texto para volver al menu."""
    tamaño_boton_volver = (350, 50)
    posicion_boton_volver = (posicion_x, posicion_y)
    boton_volver = crear_boton(ventana, tamaño_boton_volver, posicion_boton_volver, texto="Volver al menu", fuente=fuente, centrado=True)

    return boton_volver


def get_boton_comodin(ventana: pygame.Surface, fuente: pygame.font.Font) -> dict:
    """Botón pequeño para abrir el modal de comodines."""
    tamaño = (180, 45)
    posicion = (ventana.get_width() - 120, 60)

    boton = crear_boton(ventana, tamaño, posicion, fuente=fuente, texto="Comodines", centrado=True)
    return boton


def dibujar_modal_comodin(ventana: pygame.Surface, estado_juego: dict, fuente_base: pygame.font.Font):
    """Dibuja un modal semi-transparente con las opciones de comodines y los botones almacenados en estado_juego."""
    ancho = 800
    alto = 400
    centro_x = ventana.get_width() // 2
    centro_y = ventana.get_height() // 2
    posicion_y = centro_y - 120

    modal = pygame.Surface((ancho, alto), pygame.SRCALPHA)
    modal.fill((30, 30, 30, 200))  
    rect_modal = modal.get_rect(center=(centro_x, centro_y))

    ventana.blit(modal, rect_modal)

    
    dibujar_texto(ventana, "Comodines disponibles", centro_x,  posicion_y, fuente_base, "white")

    
    botones = estado_juego["botones_comodin"]
    
    for btn in botones:
        dibujar_boton(btn)