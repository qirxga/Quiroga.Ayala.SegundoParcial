import re
from random import *
from utlidadades5 import *


def get_palabras_juego(path : str) -> list:
    """Lee el archivo dado mediante el parametro, convierte cada palabra en un diccionario con la informacion de cada palabra y lo mete en un array para retornarlo

    Args:
        path (str): path del archivo que se quiere obtener las palabras, debe tener tres columnas, siendo palabra la primera, categoria la segunda y nivel la tercera

    Returns:
        list: devuelve una lista de diccionarios con todas las posibles palabras del juego
    """
    listas_personas = []

    with open(path, "r") as archivo:
        cabecera = archivo.readline()
        for linea in archivo:   
            diccionario = {}
            lista = re.split( ",|\n", linea)
            diccionario["palabra"] = lista[0]
            diccionario["categoria"] = lista[1]
            diccionario["nivel"] = int(lista[2])
            listas_personas.append(diccionario)

    return listas_personas


def seleccionar_palabras_nivel(path : str) -> list:
    """Elige 3 diccionarios de palabras aleatorias por cada uno de los 3 niveles que hay, los mete en un array y lo retorna

    Returns:
        list: Devuelve una lista de 9 diccionarios, 3 diccionarios por cada uno de los 3 niveles
    """

    lista_palabras = get_palabras_juego(path) #Recibe lista de diccionarios con todas las palabras

    palabras_seleccionadas = [] #Lista de diccionarios de palabras elegidas, tienen que haber 9 diccionarios dentro
    categorias_usadas = set() #Categorias elegidas
    indices_repetidos = set()
    contador_niveles_usados = {
        1: 0,
        2: 0,
        3: 0
    }

    while len(palabras_seleccionadas) < 9:

        indice_random = randint(0, len(lista_palabras) - 1) 
        es_diccionario_repetido = esta_elemento_en_array(indice_random, indices_repetidos)
        
        diccionario_palabra = lista_palabras[indice_random]
        categoria = diccionario_palabra["categoria"]
        nivel = diccionario_palabra["nivel"]

        if not esta_elemento_en_array(categoria, categorias_usadas) and not es_diccionario_repetido and contador_niveles_usados[nivel] < 3:
            contador_niveles_usados[nivel] += 1
            palabras_seleccionadas.append(diccionario_palabra)
            categorias_usadas.add(diccionario_palabra["categoria"])
            indices_repetidos.add(indice_random)

    burbujeo_diccionarios(palabras_seleccionadas)
            
    return palabras_seleccionadas


def get_path_palabras():
    """Devuelve el path del archivo csv de palabras"""
    path = "palabras.csv"
    
    return path

#x = seleccionar_palabras_nivel()
#print(x)
#for i in x:
#    print(i) 