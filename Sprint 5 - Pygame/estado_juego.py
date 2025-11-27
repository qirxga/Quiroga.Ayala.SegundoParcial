from archivos_json5 import *
from botones import *
from utilidades_pygame import *
from pantalla_login import *


def get_estado_juego(ventana : pygame.surface, ancho : int) -> dict:
    estado = {
    "pantalla": "login",
    "estado_login":{
        "usuario": None,
        "datos_usuarios": get_datos_usuarios(),
        "elementos_login": crear_elementos_login(ventana, ancho),
        "mensaje_error": "",
        "duracion_mensaje_miliseg": 2000,
    }
    }
    
    return estado