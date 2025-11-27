from archivos_json5 import *
from time import *


def cadena_menos_ultimo_caracter(cadena):
    cadena_final = "" 
    for i in range(len(cadena) - 1):
        cadena_final += cadena[i]
    return cadena_final


def capitalizar_palabra(palabra : str) -> str:
    """Capitaliza la primera letra de la palabra ingresada"""
    primera_letra = palabra[0]
    palabra_capitalizada = ""
    if primera_letra > "a" and primera_letra < "z":
        primera_letra = chr(ord(primera_letra) - 32)
        
    palabra_capitalizada += primera_letra

    for letra in range(1, len(palabra)):
        palabra_capitalizada += palabra[letra]
    
    return palabra_capitalizada

def pasar_a_miniscula(cadena : str) -> str:
    """Pasa a minuscula la cadena ingresada

    Args:
        cadena (str): cadena que se desea convertir a minuscula

    Returns:
        str: la cadena ingresada en minuscula
    """
    cadena_minuscula= ""
    for letra in range(len(cadena)):
        caracter = cadena[letra]
        if caracter >= "A" and caracter <= "Z":
            caracter = chr(ord(caracter) + 32)
        
        cadena_minuscula += caracter

    return cadena_minuscula

def get_mensaje_inicio_juego() -> str:
    """Devuelve el mensaje de bienvenida del juego"""
    mensaje = "-------------------- Bienvenido a Wordle! --------------------"
    return mensaje

def validar_largo_palabra(cadena : str, tope : int, cantidad_exacta : bool, solo_letras : bool) -> str:
    """Valida que la cadena ingresada cumpla con el largo solicitado"""

    cadena_validada = cadena

    if solo_letras:
        if cantidad_exacta:
            while len(cadena_validada) != tope or (not es_cadena_alfabetica(cadena_validada)):
                cadena_validada = input(f"Ingresaste mas o menos de los {tope} caracteres pedidos. Intenta nuevamente: ")
        else:
            while(len(cadena_validada)) > tope or (not es_cadena_alfabetica(cadena_validada)):
                cadena_validada = input("Ingresaste mas caracteres de los permitidos. Intentalo nuevamente : ")
    else:
        if cantidad_exacta:
            while len(cadena_validada) != tope:
                cadena_validada = input(f"Ingresaste mas o menos de los {tope} caracteres pedidos. Intenta nuevamente: ")
        else:
            while(len(cadena_validada)) > tope :
                cadena_validada = input("Ingresaste mas caracteres de los permitidos. Intentalo nuevamente : ")

    return cadena_validada

def esta_elemento_en_array(elemento, array) :
    """Verifica si un elemento se encuentra en un array"""
    verificado = False

    for i in array:
        if i == elemento:
            verificado = True
            break

    return verificado

def es_cadena_alfabetica(palabra: str):
    """Verifica si la palabra ingresada es alfabetica (solo letras)"""
    es_alfabetico = True
    palabra_minuscula = pasar_a_miniscula(palabra)
    
    for letra in palabra_minuscula:
        if letra < "a" or letra > "z": 
            es_alfabetico = False
            break

    return es_alfabetico

def burbujeo_diccionarios(lista : list):
    """Ordena una lista de diccionarios por el valor asociado a la clave 'nivel' utilizando el algoritmo de burbujeo."""
    for i in range(0, len(lista)): #9 diccionarios, range del 0 al 9
        for j in range(i+1, len(lista)):#9 diccionarios, range del i+1 al 9
            if lista[i]["nivel"] > lista[j]["nivel"]: 
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux

def ver_si_esta_letra_en_palabra(actual :str, secreta :str):
    """Verifica si una letra se encuentra en la palabra secreta"""
    presente = False
    for letra in secreta:
        if actual == letra:
            presente = True

    
    return presente


def cambiar_letra_por_identificador(letra_actual : str, letra_secreta : str, presente : bool):
    """Cambia una letra por un identificador (emoji) segun su estado en el juego"""
    caracter = ""
    if letra_actual == letra_secreta:
        caracter = "🟩"
    else:
            if presente:
                caracter += "🟨"
            else:
                caracter += "🟥"
                
    return caracter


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

def buscar_usuario(nombre: str, data_usuarios : list) -> int:
    """Busca un usuario en la lista de usuarios. Devuelve el índice si lo encuentra, -1 en caso contrario."""

    nombres_usuarios = get_array_dato_sobre_usuario(data_usuarios, "nombre")

    indice_encontrado = -1
    i = 0
    while i < len(nombres_usuarios):
        if comparar_cadenas(nombres_usuarios[i], nombre):
            indice_encontrado = i
            i = len(nombres_usuarios)
        i += 1 
    
    return indice_encontrado



def solicitar_datos_login() -> tuple:
    """Pide el nombre y clave del usuario, los valida y retorna

    Returns:
        tuple: tupla con el nombre y la clave ingresada por el usuario
    """
    nombre_ingresado = input("Ingresa tu usuario: ") #el usuario ingresa su nombre
    clave_ingresada =  input("Ingresa tu clave: ") #el usuario ingresa su clave

    nombre = validar_largo_palabra(nombre_ingresado, tope=8, cantidad_exacta=False, solo_letras=False) #se valida el nombre del user
    clave = validar_largo_palabra(clave_ingresada, tope=8, cantidad_exacta=False, solo_letras=False)

    tupla_datos = (nombre, clave)

    return tupla_datos


def validar_datos_usuario(indice : int, data_usuarios : list, contrasenia_usuario : str, nombre_ingresado : str, clave_ingresada : str ):
    """Valida los datos ingresados por el usuario para iniciar sesion o crear uno nuevo"""
    usuario = {}

    if indice != -1: #si se encontro el usuario

        if comparar_cadenas(contrasenia_usuario, clave_ingresada): #si la clave coincide
            usuario = data_usuarios[indice] #se guarda el user para retonarlo

        else: #sino
            while clave_ingresada != contrasenia_usuario: #mientras la clave_ingresada esta mal pero el user bien
                clave_ingresada = validar_largo_palabra(input("Ingresaste mal tu contrasenia, intenta nuevamente: "), tope=8, cantidad_exacta=False, solo_letras=False) #vuelve a pedir la clave_ingresada
            usuario = data_usuarios[indice]# una vez es la clave_ingresada correcta se guarda

    else: #si el user no existe
        respuesta = validar_largo_palabra(input("El usuario ingresado no existe. Deseas crear uno? (s/n): "),tope=1,cantidad_exacta=True, solo_letras=True) # pregunta si crear un nuevo user o no
        if respuesta == "s": #si quiere crearlo
            usuario = agregar_usuario(nombre_ingresado, clave_ingresada) #guarda el user en la db y lo guarda en la variable para retornarlo
            print("Se ha registrado su usuario correctamente.") #mensaje de confirmacion
        
    return usuario

def verificar_comodin(nombre_comodin, usuario):
    """Verifica si un comodin esta disponible para el usuario ingresado"""
    usuarios = get_datos_usuarios()
    esta_disponible = False
    for user in usuarios:
        if usuario["nombre"] == user["nombre"]:
            if user["partida"][nombre_comodin] == True:
                esta_disponible = True
                
    return esta_disponible


#region gitanos
ultimo_intento = {
    "ultima_palabra_intentada": ""
}

def guardar_ultimo_intento(intento: str):
    """Guarda la ultima palabra intentada por el usuario"""
    ultimo_intento["ultima_palabra_intentada"] = intento
    

def get_ultimo_intento():
    """Devuelve la ultima palabra intentada por el usuario"""
    return ultimo_intento["ultima_palabra_intentada"]
#endregion