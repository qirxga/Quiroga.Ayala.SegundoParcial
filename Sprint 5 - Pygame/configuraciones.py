import pygame
import sys


def setear_dimensiones_ventana(ancho : int, alto : int):
    ventana = pygame.display.set_mode((ancho, alto))
    return ventana

def setear_caption(caption : str):
    pygame.display.set_caption(caption)

def get_color_ventana():
    COLOR_VENTANA = (205,205,205)
    
    return COLOR_VENTANA

def get_fuente_base():
    fuente = pygame.font.SysFont("arial", 40)

    return fuente
def get_fuente_base_bold():
    fuente = pygame.font.SysFont("arial", 32, bold=True)

    return fuente
def get_fuente_titulo():
    fuente = pygame.font.SysFont("arial", 54, bold=True)

    return fuente
def get_fuente_overlay():
    fuente = pygame.font.SysFont("arial", 25, bold=True)

    return fuente

