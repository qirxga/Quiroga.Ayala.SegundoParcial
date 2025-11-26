from random import randint
from archivos_json4 import *
from utlidadades4 import *
from archivos_csv4 import *
from time import *


#region login
def iniciar_sesion(data_usuarios : list) -> dict:
    """Inicia sesión de usuario. Devuelve el nombre de usuario si es exitoso, 'ERROR' en caso contrario."""

    nombre_ingresado, clave_ingresada = solicitar_datos_login() #Datos ingresados por el usuario validados
    indice = buscar_usuario(nombre_ingresado, data_usuarios) #busca el usuario por su nombre en la lista de nombres
    contrasenia_usuario = data_usuarios[indice]["contrasena"]
    usuario =  validar_datos_usuario(indice,  data_usuarios, contrasenia_usuario, nombre_ingresado, clave_ingresada)#inicia el diccionario de usuario
    
    return usuario #retorna diccionario de usuario

#endregion


def validar_user(data_usuarios : list):
    for user in data_usuarios:
        if user["nombre"] == "nombre" and user["contrasena"] == "clave":
            es_user_valido = True
    




    return es_user_valido














#region comodines
def mostrar_menu_comodin() -> None:
    """Muestra el menú de comodines disponible."""
    mensaje = "=== COMODINES DISPONIBLES === \n1 - Revelar una letra \n2 - Revelar categoría \n3 - Recuperar vidas \n=============================="

    print(mensaje)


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


def revelar_letra(palabra_secreta: str) -> None:
    """Revela una letra aleatoria que el jugador aún no haya acertado."""
    letras_faltantes = []
    intento_actual = get_ultimo_intento()

    if intento_actual == "":
        print(palabra_secreta)
        intento_actual = input("Todavia no ingresaste ninguna palabra, ingresa una para poder usar el comodin: ")
        intento_actual = validar_largo_palabra(intento_actual, tope=len(palabra_secreta),cantidad_exacta=True, solo_letras=True)


    i = 0
    while i < len(palabra_secreta):
        if i < len(intento_actual):
            if palabra_secreta[i] != intento_actual[i]:
                letras_faltantes.append(i)
        else:
            letras_faltantes.append(i)
        i += 1

    if len(letras_faltantes) > 0:
        indice = randint(0, len(letras_faltantes) - 1)
        posicion = letras_faltantes[indice]
        resultado = ("Pista: La letra en la posición", posicion + 1, "es", palabra_secreta[posicion])
    else:
        resultado = ("Ya descubriste todas las letras posibles.")

    print(resultado)


def revelar_categoria( diccionario: dict) -> None:
    """Indica a qué categoría pertenece la palabra usando un diccionario cargado desde CSV."""
    categoria_encontrada = diccionario["categoria"]

    print("Pista: La palabra pertenece a la categoría:", categoria_encontrada)


def recuperar_vidas() -> int:
    """Restaura todas las vidas a su valor máximo."""
    print("¡Tus vidas han sido restauradas!")
    return 3


##Va en jugar nivel##
def activar_comodin(vidas: int, indice : int, palabra_secreta : str, lista_palabras : list, usuario : dict) -> int:
    """Activa el sistema de comodines y devuelve las vidas actualizadas."""
    mostrar_menu_comodin()
    opcion = pedir_opcion_comodin()
    
    diccionario_palabra = lista_palabras[indice]

    if opcion == 1 and verificar_comodin("comodin_letra", usuario):
        revelar_letra(palabra_secreta) 
        registrar_uso_comodin(usuario, "comodin_letra")
    elif opcion == 2 and verificar_comodin("comodin_categoria", usuario):
        revelar_categoria(diccionario_palabra) #Listo
        registrar_uso_comodin(usuario, "comodin_categoria")
    elif opcion == 3 and verificar_comodin("comodin_vidas", usuario):
        vidas = recuperar_vidas()#Listo
        registrar_uso_comodin(usuario, "comodin_vidas")
    else:
        print("El comodin seleccionado ya fue utilizado.")
    return vidas
    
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


def jugar_ronda(palabra_secreta: str, indice: int, vidas : int, lista_palabras : list, usuario : dict) -> bool | int:
    """Juega una ronda del juego, solicitando al jugador que ingrese una palabra y evaluándola."""
    largo_palabra = len(palabra_secreta)
    ingreso_usuario = input("Ingresa una palabra: ")
    resultado_ronda = None
    

    if ingreso_usuario == "comodin":
        resultado_ronda = activar_comodin(vidas, indice, palabra_secreta, lista_palabras, usuario)   
    else:
        intento = validar_largo_palabra(ingreso_usuario, tope=largo_palabra, cantidad_exacta=True, solo_letras=True).lower()
        resultado = evaluar_palabra(palabra_secreta, intento)
        print(resultado)
        resultado_ronda = False
        if comparar_cadenas(intento, palabra_secreta):
            resultado_ronda = True
        else:
            guardar_ultimo_intento(intento)

    return resultado_ronda



def mostrar_resultado(finalizo: bool, puntaje: int) -> None: 
    """Muestra mensaje final según si el jugador ganó o perdió."""
    if finalizo:
        print("Felicitaciones, completaste el juego. Puntaje final:", puntaje)
    else:
        print("Juego terminado. Puntaje final:", puntaje)



def jugar_nivel(nivel: int, primera_palabra : str, lista_palabras : list, indice : int, usuario : dict) -> bool: 
    """Juega un nivel completo del juego, manejando rondas y resultado_ronda."""
    vidas = 3
    reiniciar = 0
    completado = False
    ronda = 0
    tiempo_al_iniciar = time()

    while ronda < 3:
        print("Nivel:", nivel, " | Ronda:", ronda + 1, " | Vidas:", vidas)
        resultado_ronda = jugar_ronda(primera_palabra, indice, vidas, lista_palabras, usuario )
        
        if type(resultado_ronda) == bool:
            if resultado_ronda:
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
        else:
            vidas = resultado_ronda
            

        if reiniciar == 3:
            ronda = 3

    if reiniciar < 3:
        completado = True
        indice += 2
    
    tiempo_final = time()
    tiempo_partida = tiempo_final - tiempo_al_iniciar

    conjunto_nivel = (completado, tiempo_partida)

    return conjunto_nivel








#endregion
