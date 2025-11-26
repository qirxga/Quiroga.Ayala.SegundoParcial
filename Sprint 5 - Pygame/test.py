# main_pygame.py
# Interfaz gráfica para tu juego Wordle usando Pygame.
# Requiere los archivos proporcionados: archivos_json4.py, archivos_csv4.py, utlidadades4.py, funciones4.py
# Ejecutar: python main_pygame.py

import pygame
import sys
import math
from time import time, gmtime, strftime


# Importo tus utilidades / datos
from archivos_json5 import get_datos_usuarios, agregar_usuario, guardar_datos_partida, formatear_tiempo_a_str, iniciar_datos_partida
from archivos_csv5 import seleccionar_palabras_nivel
from utlidadades5 import comparar_cadenas, es_cadena_alfabetica
from funciones5 import evaluar_palabra, ver_si_esta_letra_en_palabra  # reutilizo evaluar_palabra aunque espera strings

pygame.init()
pygame.font.init()

# --- Configuración básica ---
WIDTH, HEIGHT = 1280, 1084
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wordle - GUI (Pygame)")
CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 24)
FONT_BIG = pygame.font.SysFont("consolas", 36)
FONT_TITLE = pygame.font.SysFont("consolas", 48)

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_GRAY = (230, 230, 230)
GREEN = (50, 200, 50)
RED = (220, 50, 50)
YELLOW = (230, 200, 50)
BLUE = (50, 120, 220)

# --- UI Helpers ---
def draw_text(surface, text, x, y, font=FONT, color=BLACK):
    surf = font.render(str(text), True, color)
    surface.blit(surf, (x, y))

class TextBox:
    def __init__(self, rect, text=""):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.active = False
        self.cursor_visible = True
        self.cursor_timer = 0

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                return "ENTER"
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                # limit char length for safety
                if len(self.text) < 20 and event.unicode.isprintable():
                    self.text += event.unicode
        return None

    def update(self, dt):
        self.cursor_timer += dt
        if self.cursor_timer > 500:
            self.cursor_timer = 0
            self.cursor_visible = not self.cursor_visible

    def draw(self, surface):
        pygame.draw.rect(surface, WHITE, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2 if self.active else 1)
        txt = FONT.render(self.text, True, BLACK)
        surface.blit(txt, (self.rect.x + 8, self.rect.y + 8))
        # cursor
        if self.active and self.cursor_visible:
            cur_x = self.rect.x + 8 + txt.get_width() + 1
            pygame.draw.line(surface, BLACK, (cur_x, self.rect.y + 6), (cur_x, self.rect.y + self.rect.h - 6), 2)

class Button:
    def __init__(self, rect, text):
        self.rect = pygame.Rect(rect)
        self.text = text

    def draw(self, surface):
        pygame.draw.rect(surface, LIGHT_GRAY, self.rect)
        pygame.draw.rect(surface, BLACK, self.rect, 2)
        txt = FONT.render(self.text, True, BLACK)
        surface.blit(txt, (self.rect.centerx - txt.get_width() // 2, self.rect.centery - txt.get_height() // 2))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)

# --- App State ---
STATE = "login"  # login | menu | new_game | stats
current_user = None

# Login UI elements
input_user = TextBox((WIDTH//2 - 200, 220, 400, 40))
input_pass = TextBox((WIDTH//2 - 200, 280, 400, 40))
btn_login = Button((WIDTH//2 - 100, 340, 200, 40), "Iniciar sesión / Crear")
login_message = ""

# Menu UI
btn_new_game = Button((WIDTH//2 - 150, 300, 300, 50), "Nueva partida")
btn_stats = Button((WIDTH//2 - 150, 380, 300, 50), "Ver estadísticas")
btn_back_menu = Button((50, HEIGHT - 80, 140, 40), "Volver")

# Game state variables
game_words = []  # lista de diccionarios (9)
current_index = 0
current_secret = ""
current_round = 0
current_level = 1
lives = 3
guesses_history = []  # list of tuples (guess, emoji_result)
start_time = 0
game_over = False
game_won = False
message_center = ""
# comodines availability copied from user partida dict per login
comodines = {"comodin_letra": True, "comodin_categoria": True, "comodin_vidas": True}

# Stats
stats_list = []

# Utility functions integrating tu lógica
def find_user(nombre):
    usuarios = get_datos_usuarios()
    for usr in usuarios:
        if usr["nombre"] == nombre:
            return usr
    return None

def login_or_create(nombre, clave):
    """Si existe, valida la clave; si no existe, crea el usuario."""
    usuarios = get_datos_usuarios()
    usuario = find_user(nombre)
    if usuario:
        if usuario["contrasena"] == clave:
            return usuario, "OK"
        else:
            return None, "Clave incorrecta."
    else:
        # crear nuevo
        nuevo = agregar_usuario(nombre, clave)
        return nuevo, "Usuario creado y logueado."

def start_new_game_for_user(user):
    global game_words, current_index, current_secret, current_round, current_level, lives, guesses_history, start_time, game_over, game_won, message_center, comodines
    game_words = seleccionar_palabras_nivel()  # usa tu csv
    current_index = 0
    current_round = 1
    current_level = 1
    lives = 3
    guesses_history = []
    start_time = time()
    game_over = False
    game_won = False
    message_center = ""
    current_secret = game_words[current_index]["palabra"].lower()
    # cargar comodines del usuario (si tiene campo partida)
    comodines = {"comodin_letra": True, "comodin_categoria": True, "comodin_vidas": True}
    if "partida" in user:
        comodines.update(user["partida"])

def finish_game_and_save(user, puntaje, gano, tiempo_segundos):
    tiempo_str = strftime("%M:%S", gmtime(int(tiempo_segundos)))
    guardar_datos_partida(user, puntaje, gano, tiempo_str)

# Small helper to compute emoji result using your evaluate logic (but your evaluar_palabra returns emoji string)
def evaluate_guess(secret, guess):
    # asegurar mismo largo
    guess = guess.lower()
    # Reimplement evaluation using your utlidadades mapping for emoji to replicate behavior
    # For each position: green if same, yellow if present elsewhere, red otherwise
    res = ""
    for i in range(len(secret)):
        actual = guess[i]
        letra_secreta = secret[i]
        presente = ver_si_esta_letra_en_palabra(actual, secret)
        if actual == letra_secreta:
            res += "🟩"
        else:
            if presente:
                res += "🟨"
            else:
                res += "🟥"
    return res

# --- Game GUI elements for playing ---
input_guess = TextBox((WIDTH//2 - 240, HEIGHT - 160, 480, 40))
btn_submit_guess = Button((WIDTH//2 + 260, HEIGHT - 160, 140, 40), "Probar")
btn_comodin_letra = Button((60, HEIGHT - 240, 200, 40), "Comodín: letra")
btn_comodin_categoria = Button((60, HEIGHT - 290, 200, 40), "Comodín: categoría")
btn_comodin_vidas = Button((60, HEIGHT - 340, 200, 40), "Comodín: vidas")

def draw_login():
    SCREEN.fill((245, 245, 250))
    draw_text(SCREEN, "WORDLE - Iniciar sesión", WIDTH//2 - 200, 120, FONT_TITLE)
    draw_text(SCREEN, "Usuario:", WIDTH//2 - 320, 228)
    draw_text(SCREEN, "Contraseña:", WIDTH//2 - 320, 288)
    input_user.draw(SCREEN)
    input_pass.draw(SCREEN)
    btn_login.draw(SCREEN)
    draw_text(SCREEN, login_message, WIDTH//2 - 300, 420, FONT, RED if "incorrect" in login_message.lower() or "mal" in login_message.lower() else BLUE)

def draw_menu():
    SCREEN.fill((250, 250, 245))
    draw_text(SCREEN, f"Usuario: {current_user['nombre']}", 40, 40, FONT_BIG)
    draw_text(SCREEN, "Selecciona una opción:", WIDTH//2 - 200, 240, FONT_BIG)
    btn_new_game.draw(SCREEN)
    btn_stats.draw(SCREEN)

def draw_stats():
    SCREEN.fill(WHITE)
    draw_text(SCREEN, f"Estadísticas de {current_user['nombre']}", 40, 20, FONT_TITLE)
    stats = current_user.get("estadisticas", {})
    y = 120
    for k, v in stats.items():
        draw_text(SCREEN, f"{k}: {v}", 60, y)
        y += 36
    btn_back_menu.draw(SCREEN)

def draw_game():
    SCREEN.fill((245, 250, 255))
    # header
    draw_text(SCREEN, f"Jugador: {current_user['nombre']}", 30, 20, FONT_BIG)
    draw_text(SCREEN, f"Nivel: {current_level}  Ronda: {current_round}  Vidas: {lives}", WIDTH//2 - 200, 20, FONT)
    # palabra oculta (mostrar guiones)
    ocultas = "_" * len(current_secret)
    draw_text(SCREEN, f"Palabra (long {len(current_secret)}): {ocultas}", WIDTH//2 - 300, 80, FONT_BIG)
    # historial de intentos
    y = 160
    draw_text(SCREEN, "Historial (intento -> resultado):", WIDTH//2 - 300, y, FONT)
    y += 36
    for guess, res in guesses_history[-8:]:
        draw_text(SCREEN, f"{guess}  ->  {res}", WIDTH//2 - 300, y)
        y += 34

    # comodines left
    draw_text(SCREEN, "Comodines:", 60, HEIGHT - 380)
    draw_text(SCREEN, f"Letra: {'✅' if comodines.get('comodin_letra', False) else '❌'}", 80, HEIGHT - 350)
    draw_text(SCREEN, f"Categoría: {'✅' if comodines.get('comodin_categoria', False) else '❌'}", 80, HEIGHT - 320)
    draw_text(SCREEN, f"Vidas: {'✅' if comodines.get('comodin_vidas', False) else '❌'}", 80, HEIGHT - 290)

    # input
    input_guess.draw(SCREEN)
    btn_submit_guess.draw(SCREEN)

    # comodín botones
    btn_comodin_letra.draw(SCREEN)
    btn_comodin_categoria.draw(SCREEN)
    btn_comodin_vidas.draw(SCREEN)

    # messages
    if message_center:
        draw_text(SCREEN, message_center, WIDTH//2 - 300, HEIGHT//2, FONT_BIG, RED if "perd" in message_center.lower() else BLUE)

    # finalizar
    if game_over:
        text = "GANASTE!" if game_won else "PERDISTE"
        draw_text(SCREEN, f"Resultado: {text}", WIDTH//2 - 200, HEIGHT//2 - 60, FONT_TITLE)
        draw_text(SCREEN, "Presiona Volver para regresar al menú.", WIDTH//2 - 250, HEIGHT//2 + 10, FONT)

# --- Event handlers and game logic for GUI ---
def handle_login_events(event):
    global login_message, current_user, STATE
    res1 = input_user.handle_event(event)
    res2 = input_pass.handle_event(event)
    if event.type == pygame.MOUSEBUTTONDOWN:
        if btn_login.clicked(event.pos):
            nombre = input_user.text.strip()
            clave = input_pass.text.strip()
            if not nombre or not clave:
                login_message = "Completa usuario y contraseña."
                return
            user, msg = login_or_create(nombre, clave)
            if user is None:
                login_message = msg
            else:
                current_user = user
                login_message = msg
                STATE = "menu"

def handle_menu_events(event):
    global STATE
    if event.type == pygame.MOUSEBUTTONDOWN:
        if btn_new_game.clicked(event.pos):
            start_new_game_for_user(current_user)
            STATE = "new_game"
        elif btn_stats.clicked(event.pos):
            STATE = "stats"

def use_comodin_letra():
    global message_center, comodines, guesses_history
    if not comodines.get("comodin_letra", False):
        message_center = "Comodín letra no disponible."
        return
    # Revelar una letra aleatoria no descubierta
    uncovered = []
    last_guess = ""
    if guesses_history:
        last_guess = guesses_history[-1][0]
    # buscar index de letras no acertadas comparando last_guess y secret
    for i in range(len(current_secret)):
        if i < len(last_guess) and last_guess[i] == current_secret[i]:
            continue
        uncovered.append(i)
    if uncovered:
        pos = uncovered[0]  # revelo la primera no descubierta para simplicidad
        message_center = f"Pista: posición {pos+1} = '{current_secret[pos]}'"
    else:
        message_center = "No hay letras por revelar."
    comodines["comodin_letra"] = False

def use_comodin_categoria():
    global message_center, comodines
    if not comodines.get("comodin_categoria", False):
        message_center = "Comodín categoría no disponible."
        return
    categoria = game_words[current_index].get("categoria", "N/D")
    message_center = f"Pista: categoría = {categoria}"
    comodines["comodin_categoria"] = False

def use_comodin_vidas():
    global message_center, comodines, lives
    if not comodines.get("comodin_vidas", False):
        message_center = "Comodín vidas no disponible."
        return
    lives = 3
    message_center = "Vidas restauradas."
    comodines["comodin_vidas"] = False

def handle_game_events(event):
    global current_index, current_secret, current_round, current_level, lives, guesses_history, message_center, game_over, game_won
    input_guess.handle_event(event)
    # botones
    if event.type == pygame.MOUSEBUTTONDOWN:
        if btn_submit_guess.clicked(event.pos):
            submit_guess()
        elif btn_comodin_letra.clicked(event.pos):
            use_comodin_letra()
        elif btn_comodin_categoria.clicked(event.pos):
            use_comodin_categoria()
        elif btn_comodin_vidas.clicked(event.pos):
            use_comodin_vidas()
        elif btn_back_menu.clicked(event.pos) and game_over:
            # volver al menu luego de juego
            global STATE
            STATE = "menu"

def submit_guess():
    global input_guess, current_secret, guesses_history, lives, current_index, current_round, current_level, game_over, game_won, message_center
    guess = input_guess.text.strip().lower()
    if not guess:
        message_center = "Ingresa una palabra."
        return
    if len(guess) != len(current_secret) or not es_cadena_alfabetica(guess):
        message_center = f"La palabra debe tener {len(current_secret)} letras y ser alfabetica."
        return
    # evaluar
    res = evaluate_guess(current_secret, guess)
    guesses_history.append((guess, res))
    input_guess.text = ""  # limpiar
    # victoria de ronda
    if guess == current_secret:
        # si completa 3 rondas pasa a siguiente nivel
        if current_round < 3:
            current_round += 1
            current_index += 1
            current_secret = game_words[current_index]["palabra"].lower()
            message_center = "¡Ronda completada! Nueva palabra."
        else:
            # completó nivel
            if current_level < 3:
                current_level += 1
                current_round = 1
                current_index += 1
                current_secret = game_words[current_index]["palabra"].lower()
                message_center = f"¡Nivel {current_level} iniciado!"
            else:
                # ganó partida
                elapsed = time() - start_time
                puntaje = 300  # simple: 100 por nivel completado
                game_over = True
                game_won = True
                finish_game_and_save(current_user, puntaje, True, elapsed)
                message_center = f"Felicitaciones, completaste la partida. Puntaje: {puntaje}"
    else:
        lives -= 1
        message_center = "No acertaste."
        if lives <= 0:
            # se reinicia (simulando tu lógica: 3 reinicios permitidos -> but here, simplifico: fin de partida)
            elapsed = time() - start_time
            puntaje = len([g for g,r in guesses_history if "🟩" in r]) * 10
            game_over = True
            game_won = False
            finish_game_and_save(current_user, puntaje, False, elapsed)
            message_center = f"Juego terminado. Puntaje: {puntaje}"

# --- Main loop ---
def main_loop():
    global STATE, login_message, current_user
    running = True
    while running:
        dt = CLOCK.tick(30)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # routing events by state
            if STATE == "login":
                handle_login_events(event)
                input_user.update(dt)
                input_pass.update(dt)
            elif STATE == "menu":
                handle_menu_events(event)
            elif STATE == "stats":
                if event.type == pygame.MOUSEBUTTONDOWN and btn_back_menu.clicked(event.pos):
                    STATE = "menu"
            elif STATE == "new_game":
                handle_game_events(event)
                input_guess.update(dt)
                # enable Back button to go to menu even during game
                if event.type == pygame.MOUSEBUTTONDOWN and btn_back_menu.clicked(event.pos) and not game_over:
                    STATE = "menu"

        # draw by state
        if STATE == "login":
            draw_login()
        elif STATE == "menu":
            draw_menu()
        elif STATE == "stats":
            draw_stats()
        elif STATE == "new_game":
            draw_game()

        pygame.display.flip()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main_loop()
