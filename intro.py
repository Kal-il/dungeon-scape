import pgzrun
import random
from pygame import Rect

WIDTH = 640
HEIGHT = 480
TITLE = "Dungeon Escape"
TILE_SIZE = 64
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE

music.set_volume(0.3)
sounds_enabled = True

# --- CONFIGURAÇÃO DO HERÓI ---
hero = Actor("hero_idle1", (TILE_SIZE // 2, TILE_SIZE // 2))
hero.grid_x = 0
hero.grid_y = 0
hero.frame = 1
hero.facing = "right"
hero.animation_timer = 0  # Para controlar a velocidade da animação

goal = Actor("portal", (WIDTH - TILE_SIZE//2, HEIGHT - TILE_SIZE//2))
goal.grid_x = GRID_WIDTH - 1
goal.grid_y = GRID_HEIGHT - 1

enemies = []
game_state = "menu"

class Enemy:
    def __init__(self, grid_x, grid_y):
        self.actor = Actor("enemy_walk1", (grid_x * TILE_SIZE + TILE_SIZE // 2, grid_y * TILE_SIZE + TILE_SIZE // 2))
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.frame = 1
        self.counter = 0
        self.animation_timer = 0
        self.facing = "right"

    def update(self):
        self.counter += 1
        # Movimento lógico (mais lento que o update do jogo)
        if self.counter % 60 == 0:
            dx = hero.grid_x - self.grid_x
            dy = hero.grid_y - self.grid_y
            
            # IA simples: Persegue se perto, aleatório se longe
            if abs(dx) + abs(dy) <= 4:
                move_x = 1 if dx > 0 else -1 if dx < 0 else 0
                move_y = 1 if dy > 0 else -1 if dy < 0 else 0
            else:
                move_x, move_y = random.choice([(1,0), (-1,0), (0,1), (0,-1)])

            new_x = self.grid_x + move_x
            new_y = self.grid_y + move_y
            
            # Verifica limites da grelha
            if 0 <= new_x < GRID_WIDTH and 0 <= new_y < GRID_HEIGHT:
                self.grid_x = new_x
                self.grid_y = new_y
            
            # Atualiza direção do olhar
            self.facing = "left" if move_x < 0 else "right"

        # Atualiza posição visual suavemente (pode ser instantâneo em grid puro, mas aqui seguimos a grelha)
        self.actor.x = self.grid_x * TILE_SIZE + TILE_SIZE // 2
        self.actor.y = self.grid_y * TILE_SIZE + TILE_SIZE // 2
        
        self.animate()

    def animate(self):
        # Animação mais lenta (a cada 15 frames)
        self.animation_timer += 1
        if self.animation_timer > 15:
            self.animation_timer = 0
            self.frame = 1 if self.frame == 2 else 2 # Alterna entre 1 e 2
            
            # Define o nome da imagem baseado na direção e frame
            suffix = "_copia" if self.facing == "left" else ""
            self.actor.image = f"enemy_walk{self.frame}{suffix}"

def spawn_enemies():
    enemies.clear()
    for _ in range(3):
        # Evita spawnar em cima do herói (0,0)
        x = random.randint(3, GRID_WIDTH - 1)
        y = random.randint(3, GRID_HEIGHT - 1)
        enemies.append(Enemy(x, y))

moving = False
move_dx = 0
move_dy = 0

def update_hero_animation():
    # Controla velocidade da animação do herói
    hero.animation_timer += 1
    if hero.animation_timer > 10: # Ajuste a velocidade aqui
        hero.animation_timer = 0
        hero.frame = 1 if hero.frame == 2 else 2
        
        base_name = "hero_walk" if moving else "hero_idle" # Usa idle se parado
        
        # TRUQUE: Como só tem hero_idle1, usamos hero_walk1 como segundo frame de "respirar"
        # se estiver parado, ou duplique a imagem hero_idle1 para hero_idle2 manualmente.
        # Aqui no código, se for idle e frame 2, forçamos walk1 para criar movimento.
        if not moving and hero.frame == 2:
             base_name = "hero_walk" 

        suffix = "_copia" if hero.facing == "left" else ""
        hero.image = f"{base_name}{hero.frame}{suffix}"

def update():
    global moving, move_dx, move_dy, game_state
    if game_state != "playing":
        return

    # Input do Jogador
    if not moving:
        dx, dy = 0, 0
        if keyboard.left and hero.grid_x > 0:
            dx, dy = -1, 0
            hero.facing = "left"
        elif keyboard.right and hero.grid_x < GRID_WIDTH - 1:
            dx, dy = 1, 0
            hero.facing = "right"
        elif keyboard.up and hero.grid_y > 0:
            dx, dy = 0, -1
        elif keyboard.down and hero.grid_y < GRID_HEIGHT - 1:
            dx, dy = 0, 1
            
        if dx != 0 or dy != 0:
            move_dx, move_dy = dx, dy
            moving = True
            if sounds_enabled:
                sounds.footstep00.play()

    # Movimento Suave (Smooth movement entre tiles)
    if moving:
        step = 4 # Velocidade do deslize
        hero.x += move_dx * step
        hero.y += move_dy * step
        
        # Verifica se chegou ao destino (centro do próximo tile)
        target_x = (hero.grid_x + move_dx) * TILE_SIZE + TILE_SIZE // 2
        target_y = (hero.grid_y + move_dy) * TILE_SIZE + TILE_SIZE // 2
        
        if abs(hero.x - target_x) < step and abs(hero.y - target_y) < step:
            hero.grid_x += move_dx
            hero.grid_y += move_dy
            hero.x = target_x
            hero.y = target_y
            moving = False

    update_hero_animation()

    # Colisões e Lógica de Jogo
    for e in enemies:
        e.update()
        if hero.grid_x == e.grid_x and hero.grid_y == e.grid_y:
            game_state = "menu"
            music.stop()

    if hero.grid_x == goal.grid_x and hero.grid_y == goal.grid_y:
        game_state = "victory"
        music.stop()

def draw_background():
    for y in range(GRID_HEIGHT):
        for x in range(GRID_WIDTH):
            screen.blit("bg", (x * TILE_SIZE, y * TILE_SIZE))

def draw():
    screen.clear()
    if game_state == "menu":
        screen.fill((20, 20, 40))
        screen.draw.text("DUNGEON ESCAPE", center=(WIDTH//2, 80), fontsize=60, color="yellow")
        for i, button in enumerate(buttons):
            color = ["green", "blue", "gray"][i]
            label = ["Start Game", "Music: ON" if sounds_enabled else "Music: OFF", "Quit"][i]
            screen.draw.filled_rect(button, color)
            screen.draw.text(label, center=button.center, fontsize=30, color="white")
            
    elif game_state == "victory":
        screen.blit("victory", (0, 0)) # Certifique-se que a imagem victory.png cobre a tela ou centralize
        screen.draw.filled_rect(victory_button, "green")
        screen.draw.text("Play Again", center=victory_button.center, fontsize=30, color="white")
        
    else:
        draw_background()
        goal.draw()
        hero.draw()
        for e in enemies:
            e.actor.draw()

# Botões do Menu
buttons = [Rect(220, 180, 200, 50), Rect(220, 250, 200, 50), Rect(220, 320, 200, 50)]
victory_button = Rect(WIDTH//2 - 100, HEIGHT - 100, 200, 50)

def on_mouse_down(pos):
    global game_state, sounds_enabled
    if game_state == "menu":
        if buttons[0].collidepoint(pos):
            game_state = "playing"
            # Reset Hero
            hero.grid_x, hero.grid_y = 0, 0
            hero.x, hero.y = TILE_SIZE // 2, TILE_SIZE // 2
            spawn_enemies()
            if sounds_enabled: music.play("theme")
            
        elif buttons[1].collidepoint(pos):
            sounds_enabled = not sounds_enabled
            if sounds_enabled: music.play("theme")
            else: music.stop()
            
        elif buttons[2].collidepoint(pos):
            exit()
            
    elif game_state == "victory":
        if victory_button.collidepoint(pos):
            game_state = "menu"

pgzrun.go()