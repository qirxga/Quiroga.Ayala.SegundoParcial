from archivos_json5 import *
from time import *


def cadena_menos_ultimo_caracter(cadena):
    """Devuelve la cadena ingresada sin su ultimo caracter"""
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


def verificar_comodin(nombre_comodin, usuario):
    """Verifica si un comodin esta disponible para el usuario ingresado"""
    path = get_path_usuarios()
    usuarios = get_datos_usuarios(path)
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