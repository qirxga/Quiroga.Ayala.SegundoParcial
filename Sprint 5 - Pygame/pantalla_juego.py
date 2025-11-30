import pygame
from utilidades_pygame import *
from utlidadades5 import *

def crear_elementos_juego(ventana : pygame.surface, ancho : int, fuente_base) -> dict:

    elementos_juego = {   }

    return elementos_juego

def componente_elemento_overlay(ventana : pygame.surface, posicion_x : int, posicion_y :int , fuente_base , titulo_elemento: str, valor : int) :
    titulo_elemento +=" : "+ str(valor)
    dibujar_texto(ventana, titulo_elemento, posicion_x, posicion_y, fuente_base, "black")

def crear_componentes_overlay(ventana : pygame.surface, ancho, fuente, fuente_bold, estado, estado_juego):
    textos_componentes = ["Nivel", "Ronda", "Vidas", "Puntaje"]
    valores_componentes = [estado_juego["nivel_actual"], estado_juego["ronda_actual"], estado_juego["vidas_restantes"], estado["puntaje"]]

    primer_posicion_x = ancho // 3
    posicion_y = 50
    i = 0
    while i < len(textos_componentes):
        componente_elemento_overlay(ventana,  primer_posicion_x, posicion_y, fuente, textos_componentes[i], valores_componentes[i])
        primer_posicion_x += 150
        i += 1


def crear_elementos_juego(ventana : pygame.surface, centro : int, fuente_base) -> dict:
    
    ancho_input = 700
    alto_input = 75
    posicion_y_input = 875

    input_palabra = crear_input(centro - 350 , posicion_y_input, ancho_input, alto_input, fuente_base, max_len=7)

    elementos_juego = {
        "input_palabra": input_palabra
    }

    return elementos_juego


def manejar_eventos_juego(event : pygame.event, estado : dict, estado_juego : dict):
    elementos_juego = estado_juego["elementos_juego"]
    input_palabra = elementos_juego["input_palabra"]
    palabra_secreta = estado_juego["palabra_secreta"]

    if event.type == pygame.MOUSEBUTTONDOWN:
        if input_palabra["rect"].collidepoint(event.pos):
            input_palabra["activo"] = True
        else:
            input_palabra["activo"] = False

    if event.type == pygame.KEYDOWN:

        if input_palabra["activo"] and event.key == pygame.K_RETURN:
            intento = input_palabra["texto"]

            if len(intento) == len(palabra_secreta):
                colores = evaluar_palabra_colores(intento, palabra_secreta)
                diccionario_resultado = {
                    "palabra": intento,
                    "colores": colores
                    }
                
                estado_juego["resultados"].append(diccionario_resultado)
                estado_juego["intentos_realizados"] += 1
                input_palabra["texto"] = ""


#                numero_fila = estado_juego["intentos_realizados"]
#                posicion_y_resultado = estado_juego["resultado_y_inicial"] + (estado_juego["aumento_en_posicion_y_resultado"] * numero_fila)
#                diccionario_resultado = {
#                    "palabra": intento,
#                    "posicion_y": posicion_y_resultado
#                    }

#                estado_juego["resultados"].append(diccionario_resultado)
#                estado_juego["intentos_realizados"] += 1

                if intento.lower() == palabra_secreta:
                    estado_juego["ronda_actual"] += 1
                    if estado_juego["ronda_actual"] > 3:
                        estado_juego["nivel_actual"] += 1
                        estado_juego["ronda_actual"] = 1

                    estado["puntaje"] += 50
                    avanzar_a_siguiente_palabra(estado_juego)
                else:
                    estado_juego["vidas_restantes"] -= 1
                    if estado_juego["intentos_realizados"] >= estado_juego["max_filas_resultado"]:
                        resetear_tablero(estado_juego)
            else:
                print("La palabra ingresada no tiene la longitud correcta.")
                #falta mensaje de error en pantalla
        procesar_tecla_input(input_palabra, event, cadena_menos_ultimo_caracter)


def crear_identificador_letra(color, posicion_x, posicion_y, ventana):
    ANCHO = 50
    ALTO = 50

    identificador = {
    }

    identificador["posicion_x"] = posicion_x
    identificador["posicion_y"] = posicion_y
    identificador["ventana"] = ventana
    superficie_cuadrado = pygame.Surface((ANCHO, ALTO))

    superficie_cuadrado.fill(color)
    identificador["superficie"] = superficie_cuadrado
    identificador["rectangulo"] = superficie_cuadrado.get_rect()
    identificador["rectangulo"].center = (posicion_x, posicion_y)

    return identificador


def dibujar_identificador_letra(identificador):
    ventana = identificador["ventana"]
    superficie = identificador["superficie"]
    rectangulo = identificador["rectangulo"]

    ventana.blit(superficie, rectangulo)
    pygame.draw.rect(ventana, "black", rectangulo, 2)


def cambiar_letra_por_identificador_cuadrado(ventana : pygame.surface, letra_actual : str, letra_secreta : str, presente : bool, posicion_x : int, posicion_y : int) -> list:

    if letra_actual == letra_secreta:
        color = "green"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)
    elif presente:
        color = "yellow"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)
    else:
        color = "red"
        cuadrado = crear_identificador_letra(color, posicion_x, posicion_y, ventana)

    return cuadrado


def evaluar_palabra_pygame(ventana : pygame.surface, palabra : str, palabra_secreta : str, posicion_y : int) -> list:
    lista_cuadrados = []
    posicion_x_inicial = 700
    desplazamiento_x = 65

    for i in range(len(palabra)):
        letra_actual = palabra[i]
        letra_secreta = palabra_secreta[i]
        presente = ver_si_esta_letra_en_palabra(letra_actual, palabra_secreta)

        cuadrado = cambiar_letra_por_identificador_cuadrado(ventana, letra_actual, letra_secreta, presente, posicion_x_inicial, posicion_y)
        lista_cuadrados.append(cuadrado)

        posicion_x_inicial += desplazamiento_x

    return lista_cuadrados


def dibujar_resultado(ventana : pygame.surface, palabra : str, palabra_secreta : str, fuente, posicion_y : int) -> None:
    posicion_texto_x = 500
    posicion_flecha_X = 625
    texto_flecha_2 = "→"
    intento_usuario_mayusculas = palabra.upper()

    dibujar_texto(ventana, intento_usuario_mayusculas, posicion_texto_x, posicion_y, fuente, "black")

    dibujar_texto(ventana, texto_flecha_2, posicion_flecha_X, posicion_y, fuente, "black")
    
    lista_cuadrados = evaluar_palabra_pygame(ventana, palabra, palabra_secreta, posicion_y)

    for cuadrado in lista_cuadrados:
        dibujar_identificador_letra(cuadrado)


def avanzar_a_siguiente_palabra(estado_juego : dict) -> None:
    palabras = estado_juego["palabras"]
    indice = estado_juego["indice_palabra"] + 1

    estado_juego["indice_palabra"] = indice
    nueva_secreta = palabras[indice]["palabra"]
    estado_juego["palabra_secreta"] = nueva_secreta
    input_palabra = estado_juego["elementos_juego"]["input_palabra"]
    input_palabra["texto"] = ""


def resetear_tablero(estado_juego : dict) -> None:
    estado_juego["elementos_juego"]["input_palabra"]["texto"] = ""
    estado_juego["intentos_realizados"] = 0
    estado_juego["resultados"] = []


def resetear_estado_juego(estado_juego : dict) -> None:
    estado_juego["nivel_actual"] = 1
    estado_juego["ronda_actual"] = 1
    estado_juego["vidas_restantes"] = 9
    estado_juego["indice_palabra"] = 0
    palabras = estado_juego["palabras"]
    estado_juego["palabra_secreta"] = palabras[0]["palabra"]
    estado_juego["resultados"] = []
    estado_juego["intentos_realizados"] = 0


def evaluar_palabra_colores(palabra : str, palabra_secreta : str) -> list:
    lista_colores = []

    for i in range(len(palabra)):
        letra_actual = palabra[i]
        letra_secreta = palabra_secreta[i]
        presente = ver_si_esta_letra_en_palabra(letra_actual, palabra_secreta)

        if letra_actual == letra_secreta:
            lista_colores.append("green")
        elif presente:
            lista_colores.append("yellow")
        else:
            lista_colores.append("red")

    return lista_colores


def dibujar_pantalla_juego(ventana : pygame.Surface, estado : dict, fuente_base : pygame.font.Font, fuente_bold : pygame.font.Font, estado_juego : dict = None) -> None:
    ventana.fill("white")
    ancho_ventana = ventana.get_width()
    input_palabra = estado_juego["elementos_juego"]["input_palabra"]
    resultados = estado_juego["resultados"]
    posicion_inicial_y = 250
    espacio_entre_resultados_y = 60
    posicion_texto_x = 500
    posicion_flecha_X = 625
    desplazamiento_en_x_entre_cuadrados = 65
    posicion_inicial_cuadrados_x = 700

    for i in range(len(resultados)):

        intento = resultados[i]
        palabra = intento["palabra"]
        palabra_mayuscula = palabra.upper()
        colores = intento["colores"]
        posicion_y = posicion_inicial_y + (espacio_entre_resultados_y * i)

        dibujar_texto(ventana, palabra_mayuscula, posicion_texto_x, posicion_y, fuente_bold, "black")
        dibujar_texto(ventana, "→", posicion_flecha_X, posicion_y, fuente_bold, "black")

        cuadrado_x = posicion_inicial_cuadrados_x

        for color in colores:
            cuadrado = crear_identificador_letra(color, cuadrado_x, posicion_y, ventana)
            dibujar_identificador_letra(cuadrado)
            cuadrado_x += desplazamiento_en_x_entre_cuadrados

    dibujar_input(ventana, input_palabra, True)

    crear_componentes_overlay(ventana, ancho_ventana, fuente_base, fuente_bold, estado, estado_juego)