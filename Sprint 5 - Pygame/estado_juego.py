from archivos_json5 import *
from botones import *
from utilidades_pygame import *
from pantalla_login import *
from pantalla_menu import *
from pantalla_estadisticas import *
from pantalla_juego import *
from archivos_csv5 import *

def get_estado_juego(ventana : pygame.surface, ancho : int, fuente_base, path_palabras, path_usuarios, estado_colores) -> dict:
    """Inicializa y devuelve el estado inicial del juego."""
    
    palabras = seleccionar_palabras_nivel(path_palabras)
    indice_palabra = 0
    palabra_secreta = palabras[indice_palabra]["palabra"]
    datos_usuarios = get_datos_usuarios(path_usuarios)
    elementos_login = crear_elementos_login(ventana, ancho, fuente_base, estado_colores)
    elementos_menu = crear_elementos_menu(ventana, ancho, fuente_base)
    elementos_juego = crear_elementos_juego(ancho // 2, fuente_base, estado_colores)
    tiempo_juego = pygame.time.get_ticks()

    estado = {
    "pantalla": "login",
    "usuario": None,
    "puntaje": 0,
    "gano_partida": None,
    "tiempo_total_de_juego_str": "",

    "estado_login":{
        "datos_usuarios": datos_usuarios,
        "elementos_login": elementos_login,
        "mensaje_error": "",
        "duracion_mensaje_miliseg": 0,
    },

    "estado_menu":{
        "elementos_menu": elementos_menu,
    },

    "estado_juego": {
        "elementos_juego": elementos_juego,
        "nivel_actual": 1,
        "ronda_actual": 1,
        "vidas_maximas" : 9,
        "vidas_restantes": 9,
        "palabras": palabras,
        "indice_palabra": indice_palabra,
        "palabra_secreta": palabra_secreta,
        "resultados": [],
        "intentos_realizados": 0,
        "resultado_y_inicial": 200,
        "aumento_en_posicion_y_resultado": 60,
        "max_filas_resultado": 8,
        "mensaje_error": "",
        "duracion_mensaje_miliseg": 0,
        "tiempo_inicio_partida": 0.0,
        "tiempos_partidas": [],
        "comodin_abierto": False,
        "botones_comodin": [],
        "mensaje_comodin": "",
        "duracion_comodin_miliseg": 0,
        "ultimo_intento_palabra": ""
    }
    }
    return estado
