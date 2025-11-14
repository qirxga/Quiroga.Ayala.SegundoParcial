def capitalizar_palabra(palabra : str) -> str:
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
    mensaje = "-------------------- Bienvenido a Wordle! --------------------"
    return mensaje

def validar_largo_palabra(cadena : str, tope : int, cantidad_exacta : bool, solo_letras : bool) -> str:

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
    verificado = False

    for i in array:
        if i == elemento:
            verificado = True
            break

    return verificado

def es_cadena_alfabetica(palabra: str):
    es_alfabetico = True
    palabra_minuscula = pasar_a_miniscula(palabra)
    
    for letra in palabra_minuscula:
        if letra < "a" or letra > "z": 
            es_alfabetico = False
            break

    return es_alfabetico

def burbujeo_diccionarios(lista : list):
    
    for i in range(0, len(lista)): #9 diccionarios, range del 0 al 9
        for j in range(i+1, len(lista)):#9 diccionarios, range del i+1 al 9
            if lista[i]["nivel"] > lista[j]["nivel"]: 
                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux

    