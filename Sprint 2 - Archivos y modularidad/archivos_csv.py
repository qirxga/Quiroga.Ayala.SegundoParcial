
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
def seleccionar_palabras_nivel(palabras_usadas : list) -> list:

    lista_palabras = get_palabras_juego(path)
    palabras_seleccionadas = []
    categorias_usadas = set()

    
    while len(palabras_seleccionadas) < 3:
        numero_random = randint(0, len(lista_palabras) - 1)
        palabra = lista_palabras[numero_random]

        if not esta_elemento_en_array(palabra["palabra"], palabras_usadas) and not esta_elemento_en_array(palabra["categoria"], categorias_usadas):
            palabras_seleccionadas.append(palabra)
            categorias_usadas.add(palabra["categoria"])


    return palabras_seleccionadas
#print(x)

usadas = ["LIMON", "UVAS", "PERAS"]

x = seleccionar_palabras_nivel(usadas)
print(x)