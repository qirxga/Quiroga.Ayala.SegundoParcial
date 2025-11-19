
import re
from random import *
from utlidadades import *

path = "palabras.csv"

def get_palabras_juego(path : str) -> list:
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


""" def get_palabras_por_nivel():
    lista_diccionario_palabras = parser_csv(path)
    i = 0
    set_diccionario = set()
    while i < 5:
        numero_random = randint(0,30)
        palabra_dicccionario = lista_diccionario_palabras[numero_random]
        palabra_tupla = (palabra_dicccionario["palabra"], palabra_dicccionario["categoria"], palabra_dicccionario["nivel"])

        set_diccionario.add(palabra_tupla)
        i += 1
    return set_diccionario """

#x = get_palabras_por_nivel()

def seleccionar_palabras_nivel() -> list:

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




#x = seleccionar_palabras_nivel()
#burbujeo_diccionarios(x)
#for i in x:
#    print(i) 