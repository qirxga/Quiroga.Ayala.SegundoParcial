import pygame
import sys


def setear_dimensiones_ventana(ancho : int, alto : int):
    """Setea las dimensiones de la ventana de pygame y la devuelve."""
    ventana = pygame.display.set_mode((ancho, alto))
    return ventana

def setear_caption(caption : str):
    """Setea el caption de la ventana de pygame."""
    pygame.display.set_caption(caption)

def get_color_ventana():
    """Devuelve el color de fondo de la ventana."""
    COLOR_VENTANA = (205,205,205)
    
    return COLOR_VENTANA

def get_fuente(nombre_de_la_fuente : str, tamanio : int, bold : bool = False):
    """Devuelve una fuente personalizada."""
    fuente = pygame.font.SysFont(nombre_de_la_fuente, tamanio, bold=bold)

    return fuente

def get_estado_fuentes() -> dict:
    """Devuelve un diccionario con las fuentes utilizadas en el juego."""
    fuente_base = get_fuente("arial", 40)
    fuente_base_bold = get_fuente("arial", 32, bold=True)
    fuente_titulo = get_fuente("arial", 54, bold=True)
    fuente_chica_bold = get_fuente("arial", 25, bold=True)

    estado_fuentes = {
        "base": fuente_base,
        "base_bold": fuente_base_bold,
        "titulo": fuente_titulo,
        "chica_bold": fuente_chica_bold
    }

    return estado_fuentes