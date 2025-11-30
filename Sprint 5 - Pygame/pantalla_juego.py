import pygame
from utilidades_pygame import *
from utlidadades5 import *

def crear_elementos_juego(ventana : pygame.surface, ancho : int, fuente_base) -> dict:

    elementos_juego = {   }

    return elementos_juego

def componente_elemento_overlay(ventana : pygame.surface, posicion_x : int, posicion_y :int , fuente_base , titulo_elemento: str, valor : int) :
    titulo_elemento +=" : "+ str(valor)
    dibujar_texto(ventana, titulo_elemento, posicion_x, posicion_y, fuente_base, "black")

def crear_componentes_overlay(ventana : pygame.surface, ancho, fuente, fuente_bold, estado, estado_juego):
    ventana.fill("white") 
    textos_componentes = ["Nivel", "Ronda", "Vidas", "Puntaje"]
    valores_componentes = [estado_juego["nivel_actual"], estado_juego["ronda_actual"], estado_juego["vidas_restantes"], estado["puntaje"]]

    primer_posicion_x = ancho // 3
    posicion_y = 50
    i = 0
    while i < len(textos_componentes):
        componente_elemento_overlay(ventana,  primer_posicion_x, posicion_y, fuente, textos_componentes[i], valores_componentes[i])
        primer_posicion_x += 150
        i += 1

    
    
    ij = estado_juego["elementos_juego"]["input_palabra"]
    dibujar_input(ventana, ij, True)

    dibujar_resultado(ventana, "glorias", "glaciar", fuente_bold, 200)

def crear_elementos_juego(ventana : pygame.surface, centro : int, fuente_base) -> dict:
    
    ancho_input = 700
    alto_input = 75
    posicion_y_input = 875

    input_palabra = crear_input(centro - 350 , posicion_y_input, ancho_input, alto_input, fuente_base, max_len=7)

    elementos_juego = {
        "input_palabra": input_palabra
    }

    return elementos_juego



def manejar_eventos_juego(event : pygame.event, estado : dict, estado_juego : dict):
    elementos_juego = estado_juego["elementos_juego"]
    input_palabra = elementos_juego["input_palabra"]

    if event.type == pygame.MOUSEBUTTONDOWN:
        if input_palabra["rect"].collidepoint(event.pos):
            input_palabra["activo"] = True
        else:
            input_palabra["activo"] = False

    if event.type == pygame.KEYDOWN:
        procesar_tecla_input(input_palabra, event, cadena_menos_ultimo_caracter)

        if input_palabra["activo"]:
            if event.key == pygame.K_RETURN:
                #borrar_intento_usuario()
                #evaluar_intento()
                pass


def crear_identificador_letra(color, posicion_x, posicion_y, ventana):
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
    ventana = identificador["ventana"]
    superficie = identificador["superficie"]
    rectangulo = identificador["rectangulo"]

    ventana.blit(superficie, rectangulo)
    pygame.draw.rect(ventana, "black", rectangulo, 2)


def cambiar_letra_por_identificador_cuadrado(ventana : pygame.surface, letra_actual : str, letra_secreta : str, presente : bool, posicion_x : int, posicion_y : int) -> list:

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


def evaluar_palabra_pygame(ventana : pygame.surface, palabra : str, palabra_secreta : str, posicion_y : int) -> list:
    lista_cuadrados = []
    posicion_x_inicial = 700
    desplazamiento_x = 65

    for i in range(len(palabra)):
        letra_actual = palabra[i]
        letra_secreta = palabra_secreta[i]
        presente = ver_si_esta_letra_en_palabra(letra_actual, palabra_secreta)

        cuadrado = cambiar_letra_por_identificador_cuadrado(ventana, letra_actual, letra_secreta, presente, posicion_x_inicial, posicion_y)
        lista_cuadrados.append(cuadrado)

        posicion_x_inicial += desplazamiento_x

    return lista_cuadrados


def dibujar_resultado(ventana : pygame.surface, palabra : str, palabra_secreta : str, fuente, posicion_y : int) -> None:
    posicion_texto_x = 500
    posicion_flecha_X = 625
    texto_flecha_2 = "→"
    intento_usuario_mayusculas = palabra.upper()

    dibujar_texto(ventana, intento_usuario_mayusculas, posicion_texto_x, posicion_y, fuente, "black")

    dibujar_texto(ventana, texto_flecha_2, posicion_flecha_X, posicion_y, fuente, "black")
    
    lista_cuadrados = evaluar_palabra_pygame(ventana, palabra, palabra_secreta, posicion_y)

    for cuadrado in lista_cuadrados:
        dibujar_identificador_letra(cuadrado)



