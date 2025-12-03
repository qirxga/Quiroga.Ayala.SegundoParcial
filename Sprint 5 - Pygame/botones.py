import pygame

def crear_boton(ventana : pygame.surface, dimensiones : tuple, posiciones : tuple, fuente: tuple = None, texto : str = None,  path_image : str = None, padding_x : int = 20, padding_y : int = 10, color_fuente : str = "black", color_fondo : str = "white", centrado : bool = False) -> dict:
    """Crea un botón y devuelve un diccionario con su información."""

    boton = {}
    boton["ventana"] = ventana
    boton["dimesiones"] = dimensiones
    boton["posicion"] = posiciones
    boton["presionado"] = False

    if path_image != None:
        imagen_boton = pygame.image.load(path_image)
        imagen_escalada = pygame.transform.scale(imagen_boton, dimensiones)
        boton["superficie"] = imagen_escalada
    else:
        if fuente == None:
            fuente = pygame.font.SysFont("arial", 24)
            
        superficie_texto = fuente.render(texto, True, color_fuente)

        texto_ancho = superficie_texto.get_width()
        texto_alto = superficie_texto.get_height()
        ancho_total = texto_ancho + padding_x * 2
        alto_total = texto_alto + padding_y * 2

        superficie_boton = pygame.Surface((ancho_total, alto_total), pygame.SRCALPHA)

        rect = superficie_boton.get_rect()
        pygame.draw.rect(superficie_boton, color_fondo, rect, border_radius=15)

        #superficie_boton.fill(color_fondo)

        rect_texto = superficie_texto.get_rect(center=(ancho_total // 2, alto_total // 2))
        superficie_boton.blit(superficie_texto, rect_texto)


        boton["superficie"] = superficie_boton


    boton["rectangulo"] = boton["superficie"].get_rect()
    if centrado:
        boton["rectangulo"].center = boton['posicion']
    else: 
        boton["rectangulo"].topleft = boton['posicion']

    return boton

def dibujar_boton(boton : dict):
    """Dibuja el botón en la ventana."""
    ventana : pygame.Surface = boton["ventana"]
    ventana.blit(boton["superficie"], boton["rectangulo"])
    pygame.draw.rect(ventana, "black", boton["rectangulo"], 3, border_radius=15)