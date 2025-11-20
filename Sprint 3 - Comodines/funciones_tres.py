import random
from datos_tres import *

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


def buscar_usuario(nombre: str) -> int:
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

#region comodines
def mostrar_menu_comodin() -> None:
    """Muestra el menú de comodines disponible."""
    print("=== COMODINES DISPONIBLES === \n1 - Revelar una letra \n2 - Revelar categoría \n3 - Recuperar vidas \n==============================")


def pedir_opcion_comodin() -> int:
    """Solicita al jugador que elija un comodín."""
    opcion = input("Elige una opción (1-3): ")
    resultado = 0

    if comparar_cadenas(opcion, "1"):
        resultado = 1
    elif comparar_cadenas(opcion, "2"):
        resultado = 2
    elif comparar_cadenas(opcion, "3"):
        resultado = 3
    else:
        print("Opción inválida.")

    return resultado


def revelar_letra(palabra: str, intento_actual: str) -> None:
    """Revela una letra aleatoria que el jugador aún no haya acertado."""
    letras_faltantes = []

    i = 0
    while i < len(palabra):
        if i < len(intento_actual):
            if palabra[i] != intento_actual[i]:
                letras_faltantes.append(i)
        else:
            letras_faltantes.append(i)
        i += 1

    if len(letras_faltantes) > 0:
        indice = random.randint(0, len(letras_faltantes) - 1)
        posicion = letras_faltantes[indice]
        print("Pista: La letra en la posición", posicion + 1, "es", palabra[posicion])
    else:
        print("Ya descubriste todas las letras posibles.")


def revelar_categoria(palabra: str, lista: list) -> None:
    """Indica a qué categoría pertenece la palabra."""
    i = 0
    categoria_encontrada = "DESCONOCIDA"
    while i < len(lista):
        categoria = lista[i]
        j = 0
        while j < len(categoria):
            if comparar_cadenas(categoria[j], palabra):
                if comparar_cadenas(lista[i], ARRAY_PROGRAMACION):
                    categoria_encontrada = "Programación"
                elif comparar_cadenas(lista[i], ARRAY_ANIMALES):
                    categoria_encontrada = "Animales"
                elif comparar_cadenas(lista[i], ARRAY_COLORES):
                    categoria_encontrada = "Colores"
            j += 1
        i += 1
    print("Pista: La palabra pertenece a la categoría:", categoria_encontrada)


def recuperar_vidas() -> int:
    """Restaura todas las vidas a su valor máximo."""
    print("¡Tus vidas han sido restauradas!")
    return 3


def activar_comodin(palabra: str, lista: list, vidas: int, intento_actual: str) -> int:
    """Activa el sistema de comodines y devuelve las vidas actualizadas."""
    mostrar_menu_comodin()
    opcion = pedir_opcion_comodin()

    if opcion == 1:
        revelar_letra(palabra, intento_actual)
    elif opcion == 2:
        revelar_categoria(palabra, lista)
    elif opcion == 3:
        vidas = recuperar_vidas()

    return vidas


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


def jugar_ronda(palabra_secreta: str, lista_categorias: list) -> str:
    """Juega una ronda del juego, solicitando al jugador que ingrese una palabra y evaluándola."""
    resultado_final = "PERDIO"
    intento = input("(Escribe 'comodin' para acceder a ellos) \nIngresa una palabra: ")
    intento = intento.upper()

    if comparar_cadenas(intento, "COMODIN"):
        print("Abriendo menú de comodines...")
        resultado_final = "COMODIN"
    else:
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

        if valido:
            if comparar_cadenas(intento, palabra_secreta):
                resultado_final = "GANO"

    return resultado_final



def jugar_nivel(nivel: int, comodin_disponible: bool) -> bool:
    """Juega un nivel completo del juego, manejando rondas, vidas y comodines."""
    vidas = 3
    reiniciar = 0
    completado = False

    # Elegir la primera palabra del nivel
    palabra = seleccionar_palabra(LISTA_CATEGORIAS)
    ronda = 0

    while ronda < 3:
        print("Nivel:", nivel, " | Ronda:", ronda+1, " | Vidas:", vidas)
        resultado_ronda = jugar_ronda(palabra, LISTA_CATEGORIAS)

        if comparar_cadenas(resultado_ronda, "COMODIN"):
            if comodin_disponible:
                intento_actual = input("Ingresa tu último intento (para analizar tus letras): ")
                intento_actual = intento_actual.upper()
                vidas = activar_comodin(palabra, LISTA_CATEGORIAS, vidas, intento_actual)
                comodin_disponible = False
            else:
                print("⚠️ Ya usaste el comodín en esta partida.")
            # Volver a pedir la misma ronda (no cambiamos la palabra)
            continue

        elif comparar_cadenas(resultado_ronda, "GANO"):
            # Cambiar la palabra PARA LA SIGUIENTE RONDA
            palabra = seleccionar_palabra(LISTA_CATEGORIAS)
            ronda += 1

        else:
            vidas -= 1
            if vidas == 0:
                reiniciar += 1
                vidas = 3
                ronda = 0  # reinicia nivel

        if reiniciar == 3:
            ronda = 3

    if reiniciar < 3:
        completado = True

    return completado, comodin_disponible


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
    comodin_disponible = True

    if login != False:
        nivel = 1
        while nivel <= 5:
            paso, comodin_disponible = jugar_nivel(nivel, comodin_disponible)
            if paso:
                puntaje += 100
                nivel += 1
            else:
                break

        if nivel > 5:
            finalizo = True

        mostrar_resultado(finalizo, puntaje)



#endregion
