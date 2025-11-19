from random import randint
from datos import *
from archivos_json import *
from utlidadades import *
from archivos_csv import *


#region login
def iniciar_sesion(data_usuarios : list) -> dict:
    """Inicia sesión de usuario. Devuelve el nombre de usuario si es exitoso, 'ERROR' en caso contrario."""

    contraseñas_usuarios = get_array_dato_sobre_usuario(data_usuarios, "contrasena") #convierte data usuarios en un array con las passwords de los users
    nombre, clave = solicitar_datos_login()


    indice = buscar_usuario(nombre, data_usuarios) #busca el usuario por su nombre en la lista de nombres
    usuario = {} #inicia el diccionario de usuario

    nombre_usuario = data_usuarios[indice]["nombre"]
    contrasenia_usuario = data_usuarios[indice]["contrasena"]

    if indice != -1: #si se encontro el usuario
        if comparar_cadenas(contraseñas_usuarios[indice], clave): #si la clave coincide
            usuario = data_usuarios[indice] #se guarda el user para retonarlo
        else: #sino
            while contraseñas_usuarios[indice] != clave: #mientras la clave esta mal pero el user bien
                clave = validar_largo_palabra(input("Ingresaste mal tu contrasenia, intenta nuevamente: "), tope=8, cantidad_exacta=False, solo_letras=False) #vuelve a pedir la clave
            usuario = data_usuarios[indice]# una vez es la clave correcta se guarda
    else: #si el user no existe
        respuesta = validar_largo_palabra(input("El usuario ingresado no existe. Deseas crear uno? (s/n): "),tope=1,cantidad_exacta=True, solo_letras=True) # pregunta si crear un nuevo user o no
        if respuesta == "s": #si quiere crearlo
            usuario = agregar_usuario(nombre, clave) #guarda el user en la db y lo guarda en la variable para retornarlo
            print("Se ha registrado su usuario correctamente.") #mensaje de confirmacion
        
    
    return usuario #retorna diccionario de usuario

#endregion

#region game
def seleccionar_palabra(lista_palabras : list, indice : int ) -> str:
    """Selecciona una categoría y luego una palabra dentro de ella."""

    palabra = lista_palabras[indice]["palabra"] 
    print(palabra)
    print(len(palabra))

    return palabra


def evaluar_palabra(secreta: str, intento: str) -> str:
    """Evalúa el intento del jugador comparándolo con la palabra secreta y devuelve una cadena de resultados."""
    resultado = ""
    
    for i in range(len(secreta)):
        letra_actual = intento[i] 
        letra_secreta = secreta[i]  
        presente = ver_si_esta_letra_en_palabra(letra_actual, secreta)
        resultado += cambiar_letra_por_identificador(letra_actual, letra_secreta, presente)

    return resultado


def jugar_ronda(palabra_secreta: str) -> bool:
    """Juega una ronda del juego, solicitando al jugador que ingrese una palabra y evaluándola."""
    largo_palabra = len(palabra_secreta)
    ingreso_usuario = input("Ingresa una palabra: ")
    intento = validar_largo_palabra(ingreso_usuario, tope=largo_palabra, cantidad_exacta=True, solo_letras=True)
    intento = intento.lower()

    resultado = evaluar_palabra(palabra_secreta, intento)

    print(resultado)

    gano = False
    if comparar_cadenas(intento, palabra_secreta):
        gano = True

    return gano



def mostrar_resultado(finalizo: bool, puntaje: int) -> None: 
    """Muestra mensaje final según si el jugador ganó o perdió."""
    if finalizo:
        print("Felicitaciones, completaste el juego. Puntaje final:", puntaje)
    else:
        print("Juego terminado. Puntaje final:", puntaje)



def jugar_nivel(nivel: int, primera_palabra : str, lista_palabras : list, indice : int) -> bool: 
    """Juega un nivel completo del juego, manejando rondas y vidas."""
    vidas = 3
    reiniciar = 0
    completado = False
    ronda = 0

    while ronda < 3:
        print("Nivel:", nivel, " | Ronda:", ronda + 1, " | Vidas:", vidas)
        gano = jugar_ronda(primera_palabra)
        
        if gano:
            ronda += 1
            if ronda < 3:
                indice += 1
                primera_palabra = seleccionar_palabra(lista_palabras, indice)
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
        indice += 2
    
    return completado








#endregion
