#region imports
import pygame
from configuraciones import *
from utilidades_pygame import *
from utlidadades5 import *
from funciones5 import *
from archivos_csv5 import *
from archivos_json5 import *
from botones import *
from pantalla_login import *
from estado_juego import *
#endregion

def crear_elementos_menu(ventana : pygame.surface, ancho : int, fuente_base) -> dict:
    tamaño_boton_iniciar_juego = (300, 80)
    posicion_boton_iniciar_juego = (ancho // 2, 300)
    tamaño_boton_ver_estadisticas = (300, 80)
    posicion_boton_ver_estadisticas = (ancho // 2, 400)

    boton_iniciar_juego = crear_boton(ventana, tamaño_boton_iniciar_juego, posicion_boton_iniciar_juego, fuente_base, "Iniciar Juego", centrado=True)
    boton_ver_estadisticas = crear_boton(ventana, tamaño_boton_ver_estadisticas, posicion_boton_ver_estadisticas, fuente_base, "Ver Estadísticas", centrado=True)

    elementos_menu = {
        "boton_iniciar_juego": boton_iniciar_juego,
        "boton_ver_estadisticas": boton_ver_estadisticas,
    }

    return elementos_menu


def pantalla_menu(ventana : pygame.surface, estado : dict) -> None:
    nombre = estado["usuario"]["nombre"]
    ANCHO = ventana.get_width()
    ALTO = ventana.get_height()

    fuente_base = get_fuente_base()
    mensaje_bienvenida = f"¡Bienvenido, {estado['usuario']['nombre']}!"
    texto_bienvenida = fuente_base.render(mensaje_bienvenida, True, pygame.color.Color("black"))
    rect_bienvenida = texto_bienvenida.get_rect(center=(ANCHO // 2, 100))

    ventana.fill(pygame.color.Color("lightblue"))
    ventana.blit(texto_bienvenida, rect_bienvenida)


def dibujar_pantalla_menu(ventana : pygame.surface, estado : dict, fuente_base, estado_menu) -> None:
    ventana.fill(get_color_ventana())

    ANCHO = ventana.get_width()
    ALTO = ventana.get_height()
    boton_iniciar = estado_menu["elementos_menu"]["boton_iniciar_juego"]
    boton_ver_stats = estado_menu["elementos_menu"]["boton_ver_estadisticas"]
    nombre = estado["usuario"]["nombre"]
    CENTRO_X = ANCHO // 2
    POSICION_TITULO_Y = 100
    POSICION_SUBTITULO_Y = 200

    dibujar_boton(boton_iniciar)
    dibujar_boton(boton_ver_stats)

    dibujar_texto(ventana, f"¡Bienvenido, {nombre}!", CENTRO_X, POSICION_TITULO_Y, fuente_base, "black")
    dibujar_texto(ventana, "Selecciona una opcion", CENTRO_X, POSICION_SUBTITULO_Y, fuente_base, "black")


def manejar_eventos_menu(event : pygame.event, estado : dict, estado_menu : dict):
    elementos_menu = estado_menu["elementos_menu"]
    boton_iniciar_juego = elementos_menu["boton_iniciar_juego"]
    boton_ver_estadisticas = elementos_menu["boton_ver_estadisticas"]

    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if boton_iniciar_juego["rectangulo"].collidepoint(event.pos):
            estado["pantalla"] = "juego"
            print("Iniciar juego")
        elif boton_ver_estadisticas["rectangulo"].collidepoint(event.pos):
            estado["pantalla"] = "estadisticas"
            print("Ver estadísticas")

