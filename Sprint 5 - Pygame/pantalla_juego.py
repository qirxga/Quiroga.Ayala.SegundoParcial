import pygame
from utilidades_pygame import *
from utlidadades5 import *

def crear_elementos_juego(ventana : pygame.surface, ancho : int, fuente_base) -> dict:

    elementos_juego = {   }

    return elementos_juego

def componente_elemento_overlay(ventana : pygame.surface, posicion_x : int, posicion_y :int , fuente_base , titulo_elemento: str, valor : int) :
    titulo_elemento +=" : "+ str(valor)
    dibujar_texto(ventana, titulo_elemento, posicion_x, posicion_y, fuente_base, "black")

def crear_componentes_overlay(ventana : pygame.surface, ancho, fuente, estado, estado_juego):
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

def crear_elementos_juego(ventana : pygame.surface, centro : int, fuente_base) -> dict:
    
    ancho_input = 700
    alto_input = 75
    posicion_y_input = 875

    input_palabra = crear_input(centro - 350 , posicion_y_input, ancho_input, alto_input, fuente_base, max_len=7)

    elementos_juego = {
        "input_palabra": input_palabra
    }

    return elementos_juego


def evaluar_intento():
    pass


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
                evaluar_intento()
            

