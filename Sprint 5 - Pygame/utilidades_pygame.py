import pygame
from archivos_json5 import agregar_usuario

def validar_datos_login(nombre_ingresado: str, clave_ingresada: str, data_usuarios: list):
    """Valida los datos ingresados por el usuario para iniciar sesion o crear uno nuevo"""
    usuario_valido = None

    for usuario in data_usuarios:
        if usuario["nombre"] == nombre_ingresado:
            usuario_valido = usuario
            break

    if usuario_valido == None:
        usuario_valido = agregar_usuario(nombre_ingresado, clave_ingresada)
    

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
    rect = input["rect"]

    pygame.draw.rect(surface, input["color_fondo"], rect)

    color_borde = input["color_borde_inactivo"] 
    if input["activo"]:
        color_borde = input["color_borde_activo"]
    
    #else input["color_borde_inactivo"]
    pygame.draw.rect(surface, color_borde, rect, 2)

    texto_mostrar = input["texto"]

    superficie_texto = input["fuente"].render(texto_mostrar, True, input["color_texto"])
    if es_input_juego:
        surface.blit(superficie_texto, (rect.x * 1.8, rect.y + 15))
    else:
        surface.blit(superficie_texto, (rect.x + 5, rect.y + 5))


def crear_mensaje_error(ventana: pygame.surface, estado_variable: dict, centro_x: int, posicion_y: int, fuente_base: pygame.font.Font):
    tiempo_actual = pygame.time.get_ticks()
    duracion_mensaje_milisegundos = estado_variable["duracion_mensaje_miliseg"] + 2000
    mensaje_error = estado_variable["mensaje_error"]

    if mensaje_error != "" and tiempo_actual < duracion_mensaje_milisegundos:
        dibujar_texto(ventana, mensaje_error, centro_x, posicion_y, fuente_base, "red")
    elif tiempo_actual >= duracion_mensaje_milisegundos:
        estado_variable["mensaje_error"] = ""