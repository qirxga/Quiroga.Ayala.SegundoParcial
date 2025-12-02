import pygame
from utilidades_pygame import *
from utlidadades5 import *
from archivos_json5 import *
from funciones5 import *
from colores import *

def componente_elemento_overlay(ventana : pygame.surface, posicion_x : int, posicion_y :int , fuente_base , titulo_elemento: str, valor : int) :
    """Dibuja un componente del overlay del juego en la pantalla."""

    titulo_elemento +=" : "+ str(valor)
    dibujar_texto(ventana, titulo_elemento, posicion_x, posicion_y, fuente_base, "black")


def crear_componentes_overlay(ventana : pygame.surface, ancho, fuente, estado, estado_juego):
    """Crea y dibuja los componentes del overlay del juego en la pantalla."""

    textos_componentes = ["Nivel", "Ronda", "Vidas", "Puntaje"]
    valores_componentes = [estado_juego["nivel_actual"], estado_juego["ronda_actual"], estado_juego["vidas_restantes"], estado["puntaje"]]

    primer_posicion_x = ancho // 3
    posicion_y = 50
    i = 0
    while i < len(textos_componentes):
        componente_elemento_overlay(ventana,  primer_posicion_x, posicion_y, fuente, textos_componentes[i], valores_componentes[i])
        primer_posicion_x += 150
        i += 1


def crear_elementos_juego(centro : int, fuente_base) -> dict:
    """Crea los elementos de la pantalla de juego."""

    ancho_input = 700
    alto_input = 75
    posicion_y_input = 875

    input_palabra = crear_input(centro - 350 , posicion_y_input, ancho_input, alto_input, fuente_base, max_len=7)

    elementos_juego = {
        "input_palabra": input_palabra
    }

    return elementos_juego


def manejar_eventos_juego(event : pygame.event, estado : dict, estado_juego : dict, ventana : pygame.surface) -> None:
    """Maneja los eventos de la pantalla de juego."""

    elementos_juego = estado_juego["elementos_juego"]
    input_palabra = elementos_juego["input_palabra"]
    boton_volver = get_boton_volver_flecha(ventana)

    boton_comodin = get_boton_comodin(ventana, None)

    if estado_juego["comodin_abierto"]:
        manejar_eventos_modal_comodin(event, estado, estado_juego, ventana)

    else:

        if event.type == pygame.MOUSEBUTTONDOWN:
            verificar_collide_points(event.pos, input_palabra, estado, boton_volver, boton_comodin, ventana, estado_juego)

        if event.type == pygame.KEYDOWN:

            estado["tiempo_total_de_juego_str"] = verificar_tecla_presionada(event, input_palabra, estado_juego, estado, estado["tiempo_total_de_juego_str"])


def crear_identificador_letra(color, posicion_x, posicion_y, ventana):
    """Crea un identificador visual para una letra con un color específico en una posición dada."""

    ANCHO = 50
    ALTO = 50

    identificador = {
    }

    identificador["posicion_x"] = posicion_x
    identificador["posicion_y"] = posicion_y
    identificador["ventana"] = ventana
    superficie_cuadrado = pygame.Surface((ANCHO, ALTO))

    superficie_cuadrado.fill(color)
    identificador["superficie"] = superficie_cuadrado
    identificador["rectangulo"] = superficie_cuadrado.get_rect()
    identificador["rectangulo"].center = (posicion_x, posicion_y)

    return identificador


def dibujar_identificador_letra(identificador):
    """Dibuja el identificador de letra en la pantalla."""

    ventana = identificador["ventana"]
    superficie = identificador["superficie"]
    rectangulo = identificador["rectangulo"]

    ventana.blit(superficie, rectangulo)
    pygame.draw.rect(ventana, "black", rectangulo, 2)


def cambiar_letra_por_identificador_cuadrado(ventana : pygame.surface, letra_actual : str, letra_secreta : str, presente : bool, posicion_x : int, posicion_y : int) -> list:
    """Cambia una letra por un identificador visual de color basado en su evaluación."""

    if letra_actual == letra_secreta:
        color = "green"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)
    elif presente:
        color = "yellow"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)
    else:
        color = "red"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)

    return cuadrado


def dibujar_pantalla_juego(ventana : pygame.Surface, estado : dict, fuente_base : pygame.font.Font, fuente_bold : pygame.font.Font, estado_juego : dict, estado_colores : dict) -> None:
    """Dibuja la pantalla de juego."""
    
    colorear_ventana(ventana, estado_colores)
    color_texto = estado_colores["texto"]

    ancho_ventana = ventana.get_width()
    input_palabra = estado_juego["elementos_juego"]["input_palabra"]
    resultados = estado_juego["resultados"]
    boton_volver = get_boton_volver_flecha(ventana)

    boton_comodin = get_boton_comodin(ventana, fuente_base)
    posicion_y_mensaje_error = 850

    dibujar_resultados_palabras(ventana, resultados, fuente_bold)

    dibujar_input(ventana, input_palabra, True)

    crear_mensaje_error(ventana, estado_juego, ancho_ventana // 2, posicion_y_mensaje_error, fuente_base)

    crear_componentes_overlay(ventana, ancho_ventana, fuente_base, estado, estado_juego)
    
    dibujar_boton(boton_volver)
    dibujar_boton(boton_comodin)
    if estado_juego["comodin_abierto"]:
        dibujar_modal_comodin(ventana, estado_juego, fuente_base)


    dibujar_mensaje_comodin(ventana, estado_juego, fuente_base)


def dibujar_resultados_palabras(ventana:pygame.Surface, resultados : list,  fuente_bold : pygame.font.Font) -> None:
    """Dibuja los resultados de las palabras ingresadas en la pantalla de juego."""

    espacio_entre_resultados_y = 60
    posicion_texto_x = 500
    posicion_flecha_X = 625
    desplazamiento_en_x_entre_cuadrados = 65
    posicion_inicial_cuadrados_x = 700
    posicion_inicial_y = 250
    
    for i in range(len(resultados)):

        intento = resultados[i]
        palabra = intento["palabra"]
        palabra_mayuscula = palabra.upper()
        colores = intento["colores"]
        posicion_y = posicion_inicial_y + (espacio_entre_resultados_y * i)

        dibujar_texto(ventana, palabra_mayuscula, posicion_texto_x, posicion_y, fuente_bold, "black")
        dibujar_texto(ventana, "→", posicion_flecha_X, posicion_y, fuente_bold, "black")

        cuadrado_x = posicion_inicial_cuadrados_x

        for color in colores:
            cuadrado = crear_identificador_letra(color, cuadrado_x, posicion_y, ventana)
            dibujar_identificador_letra(cuadrado)
            cuadrado_x += desplazamiento_en_x_entre_cuadrados



def verificar_collide_points(event_pos, input_palabra, estado, boton_volver, boton_comodin, ventana, estado_juego):
    """Verifica si un punto de evento colisiona con elementos interactivos y actualiza el estado en consecuencia."""
    
    if input_palabra["rect"].collidepoint(event_pos):
        input_palabra["activo"] = True
    else:
        input_palabra["activo"] = False

    if boton_volver["rectangulo"].collidepoint(event_pos):
        estado["pantalla"] = "menu"

    if boton_comodin["rectangulo"].collidepoint(event_pos):
        abrir_modal_comodin(estado_juego, ventana)



def verificar_tecla_presionada(event, input_palabra, estado_juego, estado, tiempo_total_str):
    """Verifica la tecla presionada y actualiza el estado del juego en consecuencia."""

    if event.key != pygame.K_RETURN:
        procesar_tecla_input(input_palabra, event, cadena_menos_ultimo_caracter)

    if input_palabra["activo"] and event.key == pygame.K_RETURN:
        intento = input_palabra["texto"]

        if len(intento) == len(estado_juego["palabra_secreta"]):
            actualizar_estado_base(intento, estado_juego["palabra_secreta"], estado_juego, input_palabra)
                    
            if intento.lower() == estado_juego["palabra_secreta"]:
                actualizar_estado_ganador(estado_juego, estado)
            else:
                actualizar_estado_perdedor(estado_juego)


            tiempo_total_str = verificar_fin_partida(estado_juego, estado, tiempo_total_str)

        else:
            actualizar_estado_error_longitud(estado_juego, estado_juego["palabra_secreta"])
        
        return tiempo_total_str



def actualizar_estado_base(intento: str, palabra_secreta: str, estado_juego : dict, input_palabra:dict):
    """Actualiza el estado base del juego con el intento realizado."""

    estado_juego["ultimo_intento_palabra"] = intento
    estado_juego["intentos_realizados"] += 1
    if estado_juego["intentos_realizados"] >= estado_juego["max_filas_resultado"]:
        resetear_tablero(estado_juego)
    colores = evaluar_palabra_colores(intento, palabra_secreta)
    diccionario_resultado = {
        "palabra": intento,
        "colores": colores
    }
                    
    estado_juego["resultados"].append(diccionario_resultado)
    input_palabra["texto"] = ""



def actualizar_estado_ganador(estado_juego : dict, estado : dict):
    """Actualiza el estado del juego cuando el jugador gana una ronda."""

    estado_juego["ronda_actual"] += 1
    if estado_juego["ronda_actual"] > 3:
        estado_juego["nivel_actual"] += 1
        estado_juego["ronda_actual"] = 1

    estado["puntaje"] += 50
    if estado_juego["nivel_actual"] < 4:
        avanzar_a_siguiente_palabra(estado_juego)


def actualizar_estado_perdedor(estado_juego : dict):
    """Actualiza el estado del juego cuando el jugador pierde una ronda."""

    estado_juego["vidas_restantes"] -= 1
            


def verificar_fin_partida(estado_juego : dict, estado : dict, tiempo_total_str : str) -> str:
    """Verifica si la partida ha terminado y actualiza el estado en consecuencia."""
    
    if estado_juego["vidas_restantes"] == 0:
        estado["gano_partida"] = False
        estado["pantalla"] = "pantalla_final"
        tiempo_fin = pygame.time.get_ticks() // 1000
        duracion = tiempo_fin - estado_juego["tiempo_inicio_partida"]

        tiempo_total_str = formatear_tiempo_a_str(duracion)
        estado_juego["tiempos_partidas"].append(tiempo_total_str)

    elif estado_juego["nivel_actual"] > 3:
        estado["gano_partida"] = True
        estado["pantalla"] = "pantalla_final"
        tiempo_fin = pygame.time.get_ticks() // 1000
        duracion = tiempo_fin - estado_juego["tiempo_inicio_partida"]

        tiempo_total_str = formatear_tiempo_a_str(duracion)
        estado_juego["tiempos_partidas"].append(tiempo_total_str)
    
    return tiempo_total_str
    



def dibujar_mensaje_comodin(ventana: pygame.Surface, estado_juego: dict, fuente_base: pygame.font.Font) -> None:
    """Dibuja el mensaje del comodín en la pantalla si está activo."""

    mensaje = estado_juego["mensaje_comodin"]
    if mensaje != "":
        ahora = pygame.time.get_ticks()
        inicio = estado_juego["duracion_comodin_miliseg"]
        if ahora - inicio < 2000:  # 2 segundos visible
            ancho_ventana = ventana.get_width()
            x_centro = ancho_ventana // 2
            y_mensaje = 150
            dibujar_texto(ventana, mensaje, x_centro, y_mensaje, fuente_base, "darkgreen")
        else:
            estado_juego["mensaje_comodin"] = ""
            estado_juego["duracion_comodin_miliseg"] = 0


def actualizar_estado_error_longitud(estado_juego : dict, palabra_secreta : str):
    """Actualiza el estado del juego cuando la longitud del intento no coincide con la palabra secreta."""

    mensaje_error = "La palabra debe tener " + str(len(palabra_secreta)) + " letras."
    estado_juego["mensaje_error"] = mensaje_error
    estado_juego["duracion_mensaje_miliseg"] = pygame.time.get_ticks()

