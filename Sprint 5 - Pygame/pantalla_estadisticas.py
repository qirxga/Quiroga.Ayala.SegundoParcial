import pygame
from configuraciones import *
from utilidades_pygame import *
from utlidadades5 import *
from funciones5 import *
from archivos_csv5 import *
from archivos_json5 import *
from botones import *
from estado_juego import *

ventana = pygame.display.set_mode((300, 200))
x =ventana.get_rect()

def crear_boton_volver(ventana : pygame.Surface) -> dict:
    tamaño_boton_volver = (100, 50)
    posicion_boton_volver = (100, 100)
    path_imagen = get_path_image_volver()
    boton_volver = crear_boton(ventana, tamaño_boton_volver, posicion_boton_volver, path_image=path_imagen, centrado=True)

    return boton_volver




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
    
    superficie_render = fuente.render(texto, True, color_fuente) #renderiza el texto

    
    texto_alto = superficie_render.get_height() #toma el alto del texto

    ancho_total =  padding_x * 2 + 700 #toma el ancho y suma el padding mas un extra
    alto_total = texto_alto + padding_y * 2 #toma el alto y suma el padding

    
    superficie_componente = pygame.Surface((ancho_total, alto_total)) #crea la superficie del componente
    superficie_componente.fill(color_fondo) #le da el color de fondo

    rect_texto = superficie_render.get_rect(midleft = (20, alto_total // 2)) #crea el rect del texto con 20 de margin en X y centrado en Y

    superficie_componente.blit(superficie_render, rect_texto) #dibuja el texto en la superficie del componente


    rect_final = superficie_componente.get_rect(center=(posicion_x, posicion_y)) #crea el rect final del componente centrado en la posicion dada

    
    surface.blit(superficie_componente, rect_final) #dibuja la superficie del componente en la surface dada

    pygame.draw.rect(surface, "black", rect_final, 2) #dibuja el borde del rectangulo del componente



def manejar_eventos_estadisticas(event : pygame.event, estado : dict, estado_estadisticas : dict) : 
    boton_volver = estado_estadisticas["boton_volver"]

    if event.type == pygame.MOUSEBUTTONDOWN:
        if boton_volver["rectangulo"].collidepoint(event.pos):
            estado["pantalla"] = "menu"





def dibujar_componentes_rectangulos_estadisticas(estadisticas: dict, ventana : pygame.Surface, fuente_base : pygame.font.Font, centro_x : int):
    
    array_textos = [
        f"Partidas jugadas: {estadisticas["partidas_jugadas"]}", 
        f"Mejor puntaje: {estadisticas["mejor_puntaje"]}", 
        f"Partidas ganadas: {estadisticas["partidas_ganadas"]}", 
        f"Partidas perdidas: {estadisticas["partidas_perdidas"]}", 
        f"Porcentaje victorias: {estadisticas["porcentaje_victorias"]}%", 
        f"Mejor tiempo: {estadisticas["mejor_tiempo"]}"
    ]
    
    i = 0
    posicion_y = 250
    while i < 6:
        dibujar_componente_rectangulo_estadisticas(ventana, array_textos[i], centro_x, posicion_y, fuente_base, "black", "white")
        posicion_y += 100
        i += 1



def dibujar_pantalla_estadisticas(ventana : pygame.Surface, estado : dict, fuente_base : pygame.font.Font, estado_estadisticas : dict = None) -> None:
    ventana.fill("white")
    usuario = estado["usuario"]
    nombre = usuario["nombre"]
    estadisticas = usuario["estadisticas"]
    ancho_ventana = ventana.get_width()
    centro_x = ancho_ventana // 2
    boton_volver = estado_estadisticas["boton_volver"]

    dibujar_boton(boton_volver)
    dibujar_texto(ventana, f"Estadísticas de {nombre}", centro_x, 100, get_fuente_titulo(), "black")
    dibujar_componentes_rectangulos_estadisticas(estadisticas, ventana, fuente_base, centro_x)
    






