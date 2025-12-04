import pygame

def get_estado_colores():
    """Devuelve un diccionario con los colores usados en el juego."""
    
    # Colores base
    COLOR_FONDO = (238, 239, 224)
    COLOR_PRIMARIO = (90, 130, 126)
    COLOR_SECUNDARIO = (132, 174, 146)
    COLOR_TEXTO = (20, 20, 20)

    # Estados Wordle
    COLOR_CORRECTO = (67, 160, 71)
    COLOR_PRESENTE = (251, 192, 45)
    COLOR_INCORRECTO = (255, 56, 56)

    # UI / Inputs / Botones
    COLOR_INPUT_FONDO = (255, 255, 255)
    COLOR_INPUT_BORDE = (150, 150, 150)
    COLOR_INPUT_ACTIVO = COLOR_PRIMARIO

    

    colores = {
        "fondo": COLOR_FONDO,
        "primario": COLOR_PRIMARIO,
        "secundario": COLOR_SECUNDARIO,
        "texto": COLOR_TEXTO,
        "correcto": COLOR_CORRECTO,
        "presente": COLOR_PRESENTE,
        "incorrecto": COLOR_INCORRECTO,
        "input_fondo": COLOR_INPUT_FONDO,
        "input_borde": COLOR_INPUT_BORDE,
        "input_activo": COLOR_INPUT_ACTIVO
        
    }

    return colores


def colorear_ventana(ventana : pygame.Surface, estado_colores : dict) -> None:
    """Colorea la ventana con el color de fondo definido en estado_colores."""
    color_ventana = estado_colores["fondo"]

    ventana.fill(color_ventana)