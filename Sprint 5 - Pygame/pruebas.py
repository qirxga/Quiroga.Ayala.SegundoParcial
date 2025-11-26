import pygame

def crear_boton(
    ventana: pygame.Surface,
    dimensiones: tuple,
    posiciones: tuple,
    fuente=None,
    texto: str = None,
    path_image: str = None,
    padding_x: int = 20,
    padding_y: int = 10,
    color_fuente: str = "black",
    color_fondo: str = "white"
) -> dict:

    boton = {}
    boton["ventana"] = ventana
    boton["posicion"] = posiciones
    boton["presionado"] = False

    # Si viene una imagen → escala y listo
    if path_image:
        imagen = pygame.image.load(path_image)
        imagen = pygame.transform.scale(imagen, dimensiones)
        boton["superficie"] = imagen
        boton["rectangulo"] = imagen.get_rect(topleft=posiciones)
        return boton

    # ------------------------------
    # Caso texto → padding real
    # ------------------------------

    # Render del texto
    superficie_texto = fuente.render(texto, True, color_fuente)

    # Obtener tamaño del texto
    texto_ancho = superficie_texto.get_width()
    texto_alto = superficie_texto.get_height()

    # Crear superficie más grande (texto + padding)
    ancho_total = texto_ancho + padding_x * 2
    alto_total = texto_alto + padding_y * 2

    superficie_boton = pygame.Surface((ancho_total, alto_total))
    superficie_boton.fill(color_fondo)

    # Dibujar el texto centrado dentro del botón
    rect_texto = superficie_texto.get_rect(center=(ancho_total // 2, alto_total // 2))
    superficie_boton.blit(superficie_texto, rect_texto)

    # Guardar en el diccionario
    boton["superficie"] = superficie_boton
    boton["rectangulo"] = superficie_boton.get_rect(topleft=posiciones)

    return boton


def dibujar(boton: dict):
    boton["ventana"].blit(boton["superficie"], boton["posicion"])
    pygame.draw.rect(boton["ventana"], "black", boton["rectangulo"], 2)