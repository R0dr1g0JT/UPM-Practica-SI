import sys
import pygame
import os
from src.menus.button import Button, get_font

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Combat")

# Configuración de música
music_path_back = os.path.join("assets/sound/battle.flac")
if not os.path.exists(music_path_back):
    raise FileNotFoundError(f"No se encontró el archivo de música en la ruta: {music_path_back}")

sound_select = pygame.mixer.Sound("assets/sound/sonido_de_pokemon.flac")

# Cargar fondo del menú principal
base_dir = os.path.dirname(os.path.abspath(__file__))
bg_ini_path = os.path.join(base_dir, "../../assets/menu/bg_combat_ini.png")
bg_at_path = os.path.join(base_dir, "../../assets/menu/bg_combat_at.png")

if not os.path.exists(bg_ini_path) or not os.path.exists(bg_at_path):
    raise FileNotFoundError("No se encontraron las imágenes de fondo en las rutas proporcionadas.")

BG = pygame.image.load(bg_ini_path)
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))
BG_ALTERNATE = pygame.image.load(bg_at_path)
BG_ALTERNATE = pygame.transform.scale(BG_ALTERNATE, (SCREEN.get_width(), SCREEN.get_height()))


def show_attack_options(pok, equipo, equipo_ia):
    while True:
        SCREEN.blit(BG_ALTERNATE, (0, 0))
        show_currently(equipo)
        show_enemy(equipo_ia)

        # Botones con ataques
        BUTTON_ATK1 = Button(image=None, pos=(475, 575), text_input=f"{pok.attack_list[0].name}", font=get_font(20),
                             base_color="Black", hovering_color="Purple")
        BUTTON_ATK2 = Button(image=None, pos=(160, 575), text_input=f"{pok.attack_list[1].name}", font=get_font(20),
                             base_color="Black", hovering_color="Purple")
        BUTTON_ATK3 = Button(image=None, pos=(475, 650), text_input=f"{pok.attack_list[2].name}", font=get_font(20),
                             base_color="Black", hovering_color="Purple")
        BUTTON_ATK4 = Button(image=None, pos=(160, 650), text_input=f"{pok.attack_list[3].name}", font=get_font(20),
                             base_color="Black", hovering_color="Purple")

        buttons = [BUTTON_ATK1, BUTTON_ATK2, BUTTON_ATK3, BUTTON_ATK4]

        # Dibujar botones
        for button in buttons:
            button.changeColor(pygame.mouse.get_pos())
            button.update(SCREEN)

        # Mostrar texto de PP al pasar el mouse sobre un botón
        font = get_font(20)  # Obtener fuente
        mouse_pos = pygame.mouse.get_pos()
        text1 = font.render("", True, "Black")
        text2 = font.render("", True, "Black")

        if BUTTON_ATK1.checkForInput(mouse_pos):
            text1 = font.render(f"PP: {pok.attack_list[0].pp}", True, "Black")
            text2 = font.render(f"Tipo: {pok.attack_list[0].typ}", True, "Black")
        elif BUTTON_ATK2.checkForInput(mouse_pos):
            text1 = font.render(f"PP: {pok.attack_list[1].pp}", True, "Black")
            text2 = font.render(f"Tipo: {pok.attack_list[1].typ}", True, "Black")
        elif BUTTON_ATK3.checkForInput(mouse_pos):
            text1 = font.render(f"PP: {pok.attack_list[2].pp}", True, "Black")
            text2 = font.render(f"Tipo: {pok.attack_list[2].typ}", True, "Black")
        elif BUTTON_ATK4.checkForInput(mouse_pos):
            text1 = font.render(f"PP: {pok.attack_list[3].pp}", True, "Black")
            text2 = font.render(f"Tipo: {pok.attack_list[3].typ}", True, "Black")

        # Dibujar el texto en pantalla
        SCREEN.blit(text1, (975, 575))
        SCREEN.blit(text2, (960, 650))

        # Manejo de eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if any(button.checkForInput(mouse_pos) for button in buttons):
                    sound_select.play()

        pygame.display.update()



def show_currently(equipo):
    image_path = os.path.join(base_dir, "../../assets/pokemons", f"{equipo[0].nombre}_back.png")
    if os.path.exists(image_path):
        image = pygame.image.load(image_path).convert_alpha()
        image = pygame.transform.scale(image, (360, 360))
        image_x = 100
        image_y = 145
        SCREEN.blit(image, (image_x, image_y))

def show_enemy(equipo_ia):
    image_path = os.path.join(base_dir, "../../assets/pokemons", f"{equipo_ia[0].nombre}.png")
    if os.path.exists(image_path):
        image = pygame.image.load(image_path).convert_alpha()
        image = pygame.transform.scale(image, (280, 280))
        image_x = 720
        image_y = 0
        SCREEN.blit(image, (image_x, image_y))

def combat_menu(equipo, seleccionados, equipo_ia):
    while True:
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load(music_path_back)
            pygame.mixer.music.set_volume(0.3)
            pygame.mixer.music.play(-1)

        SCREEN.blit(BG, (0, 0))

        # Mostrar el Pokémon que esté en combate
        show_currently(equipo)
        show_enemy(equipo_ia)

        # Botones "RENDIRSE" y "ATACAR"
        RENDIRSE_BUTTON = Button(image=None, pos=(1000, 650), text_input="RENDIRSE", font=get_font(25), base_color="Black", hovering_color="Green")
        ATACAR_BUTTON = Button(image=None, pos=(1050, 575), text_input="ATACAR", font=get_font(25), base_color="Black", hovering_color="Green")

        for button in [RENDIRSE_BUTTON, ATACAR_BUTTON]:
            button.changeColor(pygame.mouse.get_pos())
            button.update(SCREEN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if RENDIRSE_BUTTON.checkForInput(pygame.mouse.get_pos()):
                    equipo.clear()
                    seleccionados.clear()
                    sound_select.play()
                    pygame.mixer.music.stop()
                    return
                if ATACAR_BUTTON.checkForInput(pygame.mouse.get_pos()):
                    sound_select.play()
                    show_attack_options(equipo[0], equipo, equipo_ia)

        pygame.display.update()
