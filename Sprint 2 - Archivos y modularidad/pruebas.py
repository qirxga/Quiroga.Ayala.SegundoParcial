from funciones import *

def iniciar_juego_completo() -> None:
    """Inicia el juego completo, manejando niveles, sesión y puntaje."""

    mensaje_inicio = get_mensaje_inicio_juego()
    print(mensaje_inicio)

    usuario = iniciar_sesion()
    #primera_palabra = seleccionar_palabra(lista_categorias)

    puntaje = 0 
    finalizo = False

    if usuario != {}:

        nivel = 1
        while nivel <= 5:
            nivel_completo = jugar_nivel(nivel, seleccionar_palabra(lista_categorias))
            if nivel_completo:
                puntaje += 100
                nivel += 1

            else:
                break

        if nivel > 5:
                finalizo = True

        mostrar_resultado(finalizo, puntaje)
        guardar_datos_partida(usuario, puntaje)


""" def juego():
    usuario = iniciar_sesion()

    
    if usuario != {}:
        nivel = 1

        while nivel <= 3: #Se empiezan a jugar 3 niveles

            ronda = 0 #Se inician las rondas
            nivel_completado = False #Se fija si se completo el nivel

            if not nivel_completado: #Si no completo el nivel, juega la ronda

                while ronda <= 3: #Mientras haya rondas por jugar
                    
                    palabra = seleccionar_palabra(lista_categorias) #Elige la palabra secreta
                    intento_user = input("Ingresa tu intento: ") #Intento usuario
                    gano_ronda = evaluar_palabra(palabra, intento_user) #Se fija si gano la ronda
                    if gano_ronda: #Si gano la ronda
                        ronda += 1 #Se avanza de ronda


                    if ronda > 3: #Si se acabaron las rondas
                        nivel_completado = True #Se completa el nivel
                        nivel += 1 #Se sube de nivel
                
            
"""

def juego():
    usuario = iniciar_sesion()

    if usuario != {}:
        nivel = 1

        while nivel <= 3:   # Se empiezan a jugar 3 niveles

            ronda = 1
            nivel_completado = False

            # Elegimos la primera palabra del nivel / primera ronda
            palabra = seleccionar_palabra(lista_categorias)

            while ronda <= 3 and not nivel_completado:

                print("Nivel:", nivel, "| Ronda:", ronda)
                intento_user = input("Ingresa tu intento: ")

                gano_ronda = evaluar_palabra(palabra, intento_user)

                if gano_ronda:
                    # ✅ Solo acá avanzamos de ronda y cambiamos de palabra
                    ronda += 1

                    if ronda <= 3:
                        # Pasó de ronda → nueva palabra
                        palabra = seleccionar_palabra(lista_categorias)
                    else:
                        # Completó todas las rondas del nivel
                        nivel_completado = True
                        nivel += 1
                else:
                    # ❌ No acertó → NO cambiamos la palabra
                    print("Fallaste, la palabra sigue siendo la misma. Intentá de nuevo.")



juego()




