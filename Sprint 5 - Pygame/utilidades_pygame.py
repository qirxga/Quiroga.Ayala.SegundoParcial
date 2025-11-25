import pygame

def dibujar_texto(surface : pygame.Surface, texto, posicion_x, posicion_y, font, color):
    superficie = font.render(str(texto), True, color)
    
    rectangulo = superficie.get_rect(center=(posicion_x,posicion_y))

    surface.blit(superficie, rectangulo)