from random import randint
from archivos_json5 import *
from utlidadades5 import *
from archivos_csv5 import *
from time import *
from botones import *



#region comodines

def abrir_modal_comodin(estado_juego: dict, ventana: pygame.Surface):
    """Prepara el estado para abrir el modal con botones (se llama cuando se pulsa 'Comodines')."""
    estado_juego["comodin_abierto"] = True
    
    ancho = 600
    alto = 320
    centro_x = ventana.get_width() // 2
    centro_y = ventana.get_height() // 2

    
    fuente_btn = pygame.font.SysFont("arial", 22)

    
    btn1 = crear_boton(ventana, (180, 50), (centro_x, centro_y - 20), fuente=fuente_btn, texto="1 - Revelar letra", centrado=True)
    btn2 = crear_boton(ventana, (220, 50), (centro_x, centro_y + 40), fuente=fuente_btn, texto="2 - Revelar categoría", centrado=True)
    btn3 = crear_boton(ventana, (160, 50), (centro_x, centro_y + 100), fuente=fuente_btn, texto="3 - Recuperar vidas", centrado=True)

    estado_juego["botones_comodin"] = [btn1, btn2, btn3]


def cerrar_modal_comodin(estado_juego: dict):
    """Cierra el modal de comodines y limpia los botones."""

    estado_juego["comodin_abierto"] = False
    estado_juego["botones_comodin"] = []


def revelar_letra_pygame(estado_juego: dict) -> str:
    """Revela una letra no descubierta y devuelve un mensaje listo para mostrar en pantalla."""
    palabra_secreta = estado_juego["palabra_secreta"]
    intento_actual = estado_juego["ultimo_intento_palabra"]
    respuesta_final = ""

    letras_faltantes = get_array_letras_faltantes(intento_actual, palabra_secreta)

    
    if len(letras_faltantes) == 0:
        respuesta_final = "Ya descubriste todas las letras posibles."
    else:
        indice = randint(0, len(letras_faltantes) - 1)
        posicion = letras_faltantes[indice]
        letra = palabra_secreta[posicion]
        respuesta_final = f"Pista: La letra en la posición {posicion + 1} es '{letra}'."

    return respuesta_final



def get_array_letras_faltantes(intento_actual: str, palabra_secreta: str) -> list:
    """Devuelve un array con los índices de las letras que faltan descubrir."""
    letras_faltantes = []

    for i in range(len(palabra_secreta)):
        if i < len(intento_actual):
            if palabra_secreta[i] != intento_actual[i]:
                letras_faltantes.append(i)
        else:
            letras_faltantes.append(i)

    return letras_faltantes


def revelar_categoria_pygame(estado_juego: dict) -> str:
    """Devuelve la categoria de la palabra actual."""
    palabras = estado_juego["palabras"]
    indice = estado_juego["indice_palabra"]
    diccionario_palabra_oculta = palabras[indice]
    categoria = diccionario_palabra_oculta["categoria"]
    
    respuesta_final = f"Pista: La palabra pertenece a la categoría: {categoria}"

    return respuesta_final

def recuperar_vidas_pygame(estado_juego: dict) -> int:
    """Restaura las vidas al máximo definido (vidas_max)."""
    vidas_recuperadas = 3
    estado_juego["vidas_restantes"] += vidas_recuperadas


def obtener_modal_rect(ventana: pygame.Surface) -> pygame.Rect:
    """Calcula el rect del modal si no está proporcionado."""

    centro_x = ventana.get_width() // 2
    centro_y = ventana.get_height() // 2
    modal_rect = pygame.Rect(centro_x - 300, centro_y - 160, 600, 320)
    
    return modal_rect


def buscar_boton_clickeado(botones: list, posicion: tuple) -> int:
    """Busca si se clickeó algún botón y devuelve su número, devuelve 0 si no se clickeo ninguno."""
    opcion_encontrada = 0
    i = 0
    while i < len(botones):
        boton = botones[i]
        rect_boton = boton["rectangulo"]
        if rect_boton and rect_boton.collidepoint(posicion):
            opcion_encontrada = i + 1
            i = len(botones)
        else:
            i += 1

    return opcion_encontrada


def manejar_click_modal_comodin(posicion: tuple, estado: dict, estado_juego: dict, modal_rect: pygame.Rect):
    """Maneja el click dentro o fuera del modal."""
    botones = estado_juego["botones_comodin"]
    
    if not modal_rect.collidepoint(posicion):
        cerrar_modal_comodin(estado_juego)
    else:
        opcion_encontrada = buscar_boton_clickeado(botones, posicion)
        if opcion_encontrada:
            manejar_seleccion_comodin(opcion_encontrada, estado, estado_juego)


def manejar_seleccion_comodin(opcion: int, estado: dict, estado_juego: dict):
    """Aplica la acción del comodín seleccionado, maneja disponibilidad y guarda el uso en archivo.
    Además actualiza el usuario en memoria para mantener consistencia."""
    usuario = estado["usuario"]
    tiempo_actual = pygame.time.get_ticks()
    path_usuarios = get_path_usuarios()

    mensaje = ejecutar_opciones_comodin(usuario, estado_juego, opcion)


    usuarios = get_datos_usuarios(path_usuarios)
    if usuario:
        for user in usuarios:
            if user["nombre"] == usuario["nombre"]:
                estado["usuario"] = user 
                break 

    
    estado_juego["mensaje_comodin"] = mensaje
    estado_juego["duracion_comodin_miliseg"] = tiempo_actual + 2000
    
    cerrar_modal_comodin(estado_juego)


def ejecutar_opciones_comodin(usuario : dict, estado_juego : dict, opcion : int) -> str:
    """Ejecuta la opción del comodín seleccionada y devuelve un mensaje para mostrar."""
    
    if opcion == 1:
        if verificar_comodin("comodin_letra", usuario):
            mensaje = revelar_letra_pygame(estado_juego)
            registrar_uso_comodin(usuario, "comodin_letra")
        else:
            mensaje = "Comodín 'revelar letra' ya usado."
    elif opcion == 2:
        if verificar_comodin("comodin_categoria", usuario):
            mensaje = revelar_categoria_pygame(estado_juego)
            registrar_uso_comodin(usuario, "comodin_categoria")
        else:
            mensaje = "Comodín 'revelar categoría' ya usado."
    elif opcion == 3:
        if verificar_comodin("comodin_vidas", usuario):
            recuperar_vidas_pygame(estado_juego)
            registrar_uso_comodin(usuario, "comodin_vidas")
            mensaje = "Vidas restauradas."
        else:
            mensaje = "Comodín 'recuperar vidas' ya usado."
    else:
        mensaje = "Opción inválida."
    return mensaje


#2
def procesar_click_modal_comodin(posicion: tuple, estado: dict, estado_juego: dict, ventana: pygame.Surface, modal_rect: pygame.Rect | None):
    """Procesa el click del ratón en el modal."""
    modal_rect = obtener_modal_rect(ventana)
    manejar_click_modal_comodin(posicion, estado, estado_juego, modal_rect)

#1
def manejar_eventos_modal_comodin(event: pygame.event, estado: dict, estado_juego: dict, ventana: pygame.Surface, modal_rect: pygame.Rect | None = None):
    """Maneja clicks dentro del modal de comodines."""
    if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
        cerrar_modal_comodin(estado_juego)
    if event.type == pygame.MOUSEBUTTONDOWN:
        botones = estado_juego.get("botones_comodin", [])
        if botones != []:
            posicion = event.pos
            procesar_click_modal_comodin(posicion, estado, estado_juego, ventana, modal_rect)


#endregion



