from archivos_json5 import *
from botones import *
from utilidades_pygame import *
from pantalla_login import *
from pantalla_menu import *
from pantalla_estadisticas import *

def get_estado_juego(ventana : pygame.surface, ancho : int, fuente_base) -> dict:
    estado = {
    "pantalla": "login",
    "usuario": None,
    "estado_login":{
        "datos_usuarios": get_datos_usuarios(),
        "elementos_login": crear_elementos_login(ventana, ancho, fuente_base),
        "mensaje_error": "",
        "duracion_mensaje_miliseg": 2000,
    },
    "estado_menu":{
        "elementos_menu": crear_elementos_menu(ventana, ancho, fuente_base),
    },
    "estado_estadisticas":{
        "boton_volver": crear_boton_volver(ventana)
    }
    }

    return estado