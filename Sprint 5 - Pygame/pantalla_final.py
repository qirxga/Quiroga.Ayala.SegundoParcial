import pygame
from utilidades_pygame import *
from utlidadades5 import *
from colores import *

def dibujar_pantalla_final(ventana : pygame.surface, ancho_ventana : int, alto_ventana : int, fuente_titulo : pygame.font.Font, estado : dict, estado_juego : dict, fuente_base : pygame.font.Font, estado_colores : dict) :
    """Dibuja la pantalla final del juego."""

    centro_x = ancho_ventana // 2
    centro_y = alto_ventana // 2
    
    colorear_ventana(ventana, estado_colores)
    color_texto = estado_colores["texto"]
    color_victoria = estado_colores["correcto"]
    color_derrota = estado_colores["incorrecto"]

    puntaje = estado["puntaje"]
    gano = estado["gano_partida"]
    mensaje_puntaje = f"Tu puntaje final es: {puntaje}"
    boton_volver_texto = get_boton_volver_texto(ventana, fuente_base, 700, 550)
    posicion_puntaje_y = centro_y - 40
    posicion_mensaje_final_y = centro_y - 125

    mensaje_final, color_mensaje = determinar_mensaje_final_y_color(gano, color_victoria, color_derrota)

    dibujar_texto(ventana, mensaje_final, centro_x, posicion_mensaje_final_y, fuente_titulo, color_mensaje)
    dibujar_texto(ventana, mensaje_puntaje, centro_x, posicion_puntaje_y, fuente_base, color_texto)
    dibujar_boton(boton_volver_texto)


def determinar_mensaje_final_y_color(gano: bool, color_victoria: pygame.color.Color, color_derrota : pygame.color.Color) -> tuple:
    """Determina el mensaje final y su color según si el jugador ganó o perdió."""

    tupla_resultado = ()
    if gano:
        mensaje_final = "¡Felicidades! ¡Has ganado la partida!"
        color_mensaje = color_victoria
        tupla_resultado = (mensaje_final, color_mensaje)
    else:
        mensaje_final = "Lo siento, has perdido la partida."
        color_mensaje = color_derrota
        tupla_resultado = (mensaje_final, color_mensaje)
    
    return tupla_resultado


def manejar_eventos_pantalla_final(event : pygame.event, estado : dict, ventana: pygame.Surface, fuente_base: pygame.font.Font, path_palabras, path_usuarios) -> None:
    """Maneja los eventos de la pantalla final del juego."""
    
    boton_volver_texto = get_boton_volver_texto(ventana, fuente_base, 700, 550)
    estado_juego = estado["estado_juego"]
    usuario = estado["usuario"]
    puntaje = estado["puntaje"]
    gano = estado["gano_partida"]
    tiempo_total_str = estado["tiempo_total_de_juego_str"]

    if event.type == pygame.MOUSEBUTTONDOWN:
        if boton_volver_texto["rectangulo"].collidepoint(event.pos):
            usuario_actualizado = guardar_datos_partida(usuario, puntaje, gano, tiempo_total_str, path_usuarios)
            estado["usuario"] = usuario_actualizado

            resetear_estado_juego(estado_juego, estado, path_palabras)
            estado["pantalla"] = "menu"