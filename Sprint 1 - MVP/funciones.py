import random
from datos import *


#region utils
def comparar_cadenas(primer_str: str, segundo_str: str) -> bool:
    """Compara dos cadenas de caracteres y devuelve True si son iguales, False en caso contrario."""
    resultado = True
    if len(primer_str) != len(segundo_str):
        resultado = False
    else:
        i = 0
        while i < len(primer_str):
            if primer_str[i] != segundo_str[i]:
                resultado = False
                i = len(primer_str)
            i += 1
    
    return resultado

#endregion

#region login
usuarios = []
contraseñas = []


def buscar_usuario(nombre: str, usuarios : list) -> int:
    """Busca un usuario en la lista de usuarios. Devuelve el índice si lo encuentra, -1 en caso contrario."""
    indice_encontrado = -1
    i = 0
    while i < len(usuarios):
        if comparar_cadenas(usuarios[i], nombre):
            indice_encontrado = i
            i = len(usuarios)
        i += 1
    

    
    return indice_encontrado


def iniciar_sesion() -> bool:
    """Inicia sesión de usuario. Devuelve el nombre de usuario si es exitoso, 'ERROR' en caso contrario."""
    nombre = input("Ingrese usuario: ")
    clave = input("Ingrese contraseña: ")

    indice = buscar_usuario(nombre)
    verificar = False

    if indice != -1:
        if comparar_cadenas(contraseñas[indice], clave):
            verificar = True
    else:
        respuesta = input("Usuario no existe. Crear? (s/n): ")
        if respuesta == "s":
            usuarios.append(nombre)
            contraseñas.append(clave)
            verificar = True
    
    return verificar

#endregion

#region game
def seleccionar_palabra(lista: list) -> str:
    """Selecciona una categoría y luego una palabra dentro de ella."""
    cantidad_categorias = 0
    i = 0
    while i < len(lista):
        cantidad_categorias += 1
        i += 1

    indice_categoria = random.randint(0, cantidad_categorias - 1)
    categoria = lista[indice_categoria]

    limite = 0
    i = 0
    while i < len(categoria):
        limite += 1
        i += 1

    numero = random.randint(0, limite-1)
    palabra = categoria[numero]

    return palabra


def evaluar_palabra(secreta: str, intento: str) -> str:
    """Evalúa el intento del jugador comparándolo con la palabra secreta y devuelve una cadena de resultados."""
    resultado = ""
    i = 0
    while i < len(secreta):
        actual = intento[i]
        presente = False
        j = 0
        while j < len(secreta):
            if actual == secreta[j]:
                presente = True
            j += 1
        if actual == secreta[i]:
            resultado += "🟩"
        else:
            if presente:
                resultado += "🟨"
            else:
                resultado += "⬛"
        i += 1
    
    return resultado


def jugar_ronda(palabra_secreta: str) -> bool:
    """Juega una ronda del juego, solicitando al jugador que ingrese una palabra y evaluándola."""
    intento = input("Ingresa una palabra: ")
    intento = intento.upper()

    valido = True
    if len(intento) != len(palabra_secreta):
        valido = False

    resultado = ""
    if valido:
        resultado = evaluar_palabra(palabra_secreta, intento)
    else:
        i = 0
        while i < len(palabra_secreta):
            resultado += "⬛"
            i += 1

    print(resultado)

    gano = False
    if valido:
        if comparar_cadenas(intento, palabra_secreta):
            gano = True

    return gano


def jugar_nivel(nivel: int) -> bool:
    """Juega un nivel completo del juego, manejando rondas y vidas."""
    vidas = 3
    reiniciar = 0
    completado = False

    palabra = seleccionar_palabra(LISTA_CATEGORIAS)

    ronda = 0
    while ronda < 3:
        print("Nivel:", nivel, " | Ronda:", ronda+1, " | Vidas:", vidas)
        gano = jugar_ronda(palabra)

        if gano:
            ronda += 1
        else:
            vidas -= 1
            if vidas == 0:
                reiniciar += 1
                vidas = 3
                ronda = 0

        if reiniciar == 3:
            ronda = 3

    if reiniciar < 3:
        completado = True
    
    return completado



def mostrar_resultado(finalizo: bool, puntaje: int) -> None:
    """Muestra mensaje final según si el jugador ganó o perdió."""
    if finalizo:
        print("Felicitaciones, completaste el juego. Puntaje final:", puntaje)
    else:
        print("Juego terminado. Puntaje final:", puntaje)


def iniciar_juego_completo() -> None:
    """Inicia el juego completo, manejando niveles, sesión y puntaje."""
    login = iniciar_sesion()

    puntaje = 0
    finalizo = False

    if login != False:
        nivel = 1
        while nivel <= 5:
            paso = jugar_nivel(nivel)
            if paso:
                puntaje += 100
                nivel += 1
            else:
                break

        if nivel > 5:
            finalizo = True

        mostrar_resultado(finalizo, puntaje)


#endregion
