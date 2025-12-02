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

def get_fuente_base():
    """Devuelve la fuente base para textos."""
    fuente = pygame.font.SysFont("arial", 40)

    return fuente

def get_fuente_base_bold():
    """Devuelve la fuente base en negrita para textos."""
    fuente = pygame.font.SysFont("arial", 32, bold=True)

    return fuente

def get_fuente_titulo():
    """Devuelve la fuente para títulos."""
    fuente = pygame.font.SysFont("arial", 54, bold=True)

    return fuente

def get_fuente_overlay():
    """Devuelve la fuente para overlays."""
    fuente = pygame.font.SysFont("arial", 25, bold=True)

    return fuente

