import pygame

pygame.mixer.init()


def cargar_musica(estado_audio: dict):
    """Carga los archivos de música en memoria."""
    pygame.mixer.music.load("musica_juego.mp3")
    estado_audio[0] = True


def iniciar_musica_juego(estado_audio: dict):
    """Inicia la música del juego con loop infinito."""
    if estado_audio[0] and not estado_audio[1]:
        pygame.mixer.music.play(-1)
        estado_audio[1] = True


def detener_musica_juego(estado_audio: dict):
    """Detiene la música del juego."""
    if estado_audio[1]:
        pygame.mixer.music.stop()
        estado_audio[1] = False


def manejar_musica(estado: dict, estado_audio: dict):
    """Maneja la música según el estado de la pantalla."""
    if estado["pantalla"] == "juego":
        iniciar_musica_juego(estado_audio)
    else:
        detener_musica_juego(estado_audio)


def crear_estado_audio():
    """Crea el diccionario de estado de audio."""
    estado_audio = [False, False]
    
    return estado_audio

def definir_e_iniciar_musica():
    """Define e inicia la música del juego."""
    estado_audio = crear_estado_audio()
    cargar_musica(estado_audio)

    return estado_audio