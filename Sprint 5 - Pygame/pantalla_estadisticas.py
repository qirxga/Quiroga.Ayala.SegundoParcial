import pygame
from configuraciones import *
from utilidades_pygame import *
from utlidadades5 import *
from funciones5 import *
from archivos_csv5 import *
from archivos_json5 import *
from botones import *
from estado_juego import *
from colores import *


def dibujar_componente_rectangulo_estadisticas(
    surface : pygame.Surface,
    texto: str,
    posicion_x: int,
    posicion_y: int,
    fuente: pygame.font.Font,
    color_fuente,
    color_fondo,
    padding_x = 20,
    padding_y = 20
):
    """Dibuja un componente rectangular con texto en la pantalla de estadísticas."""

    superficie_render = fuente.render(texto, True, color_fuente) #renderiza el texto

    
    texto_alto = superficie_render.get_height() #toma el alto del texto

    ancho_total =  padding_x * 2 + 700 #toma el ancho y suma el padding mas un extra
    alto_total = texto_alto + padding_y * 2 #toma el alto y suma el padding

    
    superficie_componente = pygame.Surface((ancho_total, alto_total)) #crea la superficie del componente

    rect = superficie_componente.get_rect()
    pygame.draw.rect(superficie_componente, color_fondo, rect, border_radius=15)


    rect_texto = superficie_render.get_rect(midleft = (20, alto_total // 2)) #crea el rect del texto con 20 de margin en X y centrado en Y

    superficie_componente.blit(superficie_render, rect_texto) #dibuja el texto en la superficie del componente


    rect_final = superficie_componente.get_rect(center=(posicion_x, posicion_y)) #crea el rect final del componente centrado en la posicion dada

    
    surface.blit(superficie_componente, rect_final) #dibuja la superficie del componente en la surface dada

    pygame.draw.rect(surface, "black", rect_final, 2, border_radius=15) #dibuja el borde del rectangulo del componente



def manejar_eventos_estadisticas(event : pygame.event, estado : dict, ventana : pygame.Surface) -> None: 
    """Maneja los eventos de la pantalla de estadísticas."""

    boton_volver = get_boton_volver_flecha(ventana)

    if event.type == pygame.MOUSEBUTTONDOWN:
        if boton_volver["rectangulo"].collidepoint(event.pos):
            estado["pantalla"] = "menu"



def dibujar_componentes_rectangulos_estadisticas(estadisticas: dict, ventana : pygame.Surface, fuente_base : pygame.font.Font, centro_x : int, color_texto : pygame.font.Font):
    """Dibuja los componentes rectangulares con las estadísticas del usuario."""

    array_textos = [
        f"Partidas jugadas: {estadisticas["partidas_jugadas"]}", 
        f"Mejor puntaje: {estadisticas["mejor_puntaje"]}", 
        f"Partidas ganadas: {estadisticas["partidas_ganadas"]}", 
        f"Partidas perdidas: {estadisticas["partidas_perdidas"]}", 
        f"Porcentaje victorias: {round(estadisticas["porcentaje_victorias"], 2 )}%", 
        f"Mejor tiempo: {estadisticas["mejor_tiempo"]}"
    ]
    
    i = 0
    posicion_y = 250
    while i < 6:
        dibujar_componente_rectangulo_estadisticas(ventana, array_textos[i], centro_x, posicion_y, fuente_base, color_texto, "white")
        posicion_y += 100
        i += 1



def dibujar_pantalla_estadisticas(ventana : pygame.Surface, estado : dict, fuente_base : pygame.font.Font, fuente_titulo : pygame.font.Font, estado_colores : dict) -> None:
    """Dibuja la pantalla de estadísticas del usuario."""

    colorear_ventana(ventana, estado_colores)
    color_texto = estado_colores["texto"]
    color_titulo = estado_colores["primario"]

    usuario = estado["usuario"]
    nombre = usuario["nombre"]
    estadisticas = usuario["estadisticas"]
    ancho_ventana = ventana.get_width()
    centro_x = ancho_ventana // 2
    boton_volver = get_boton_volver_flecha(ventana)

    dibujar_boton(boton_volver)
    dibujar_texto(ventana, f"Estadísticas de {nombre}", centro_x, 100, fuente_titulo, color_titulo)
    dibujar_componentes_rectangulos_estadisticas(estadisticas, ventana, fuente_base, centro_x, color_texto)
    






