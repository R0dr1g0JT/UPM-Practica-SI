import pygame
import sys
from src.menus.button import Button
from src.turn import cargar_csv
from src.scrollbar import draw_scrollbar, handle_scroll
import os

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Menu")
BG = pygame.image.load("../assets/menu/Background.png")
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path_pokemons = os.path.join(base_dir, "../pokemons/gen01only3.csv")

pokemons = cargar_csv(csv_path_pokemons)
pokemons_list = pokemons[['ID_p', 'Name']].values.tolist()  # Extraer ID y Nombre
pokemons_list.append(['?', 'Random'])  # Añadir el Pokémon aleatorio a la lista
scroll_y_max = max(0, len(pokemons_list) * 30 - SCREEN.get_height())  # Máximo desplazamiento ajustado

def get_font(size):
    return pygame.font.Font("../assets/menu/font.ttf", size)

def play():
    global scroll_y_max  # Usamos esta variable para manejar el desplazamiento
    scroll_y = 0  # Inicializamos el desplazamiento local
    while True:
        SCREEN.fill("black")

        # Mostrar la lista de Pokémon con scroll
        pokemon_texts = [
            get_font(15).render(f"{pokemon[0]}: {pokemon[1]}", True, "White")
            for pokemon in pokemons_list
        ]
        start_idx = max(0, scroll_y // 30)
        end_idx = min((scroll_y + SCREEN.get_height()) // 30 + 1, len(pokemon_texts))
        visible_pokemons = pokemon_texts[start_idx:end_idx]
        for i, text in enumerate(visible_pokemons):
            SCREEN.blit(text, (10, 20 + i * 30))
        # Dibujar la barra de desplazamiento
        draw_scrollbar(SCREEN, scroll_y, scroll_y_max, list_pos_x=90)
        # Dibujar el botón "BACK"
        PLAY_BACK = Button(image=None, pos=(640, 660),
                           text_input="BACK", font=get_font(25), base_color="White", hovering_color="Green")
        PLAY_BACK.changeColor(pygame.mouse.get_pos())
        PLAY_BACK.update(SCREEN)
        # Manejo de eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            # Manejar el desplazamiento
            scroll_y = handle_scroll(event, scroll_y, scroll_y_max)
            # Verificar clic en el botón "BACK"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BACK.checkForInput(pygame.mouse.get_pos()):  # Clic en "BACK"
                    main_menu()
        pygame.display.update()

def main_menu():
    while True:
        SCREEN.blit(BG, (0, 0))
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        PLAY_BUTTON = Button(image=pygame.image.load("../assets/menu/Play Rect.png"), pos=(640, 250),
                             text_input="JUGAR", font=get_font(65), base_color="#d7fcd4", hovering_color="White")
        QUIT_BUTTON = Button(image=pygame.image.load("../assets/menu/Quit Rect.png"), pos=(640, 400),
                             text_input="SALIR", font=get_font(65), base_color="#d7fcd4", hovering_color="White")
        for button in [PLAY_BUTTON, QUIT_BUTTON]:
            button.changeColor(MENU_MOUSE_POS)
            button.update(SCREEN)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if PLAY_BUTTON.checkForInput(MENU_MOUSE_POS):
                    play()
                if QUIT_BUTTON.checkForInput(MENU_MOUSE_POS):
                    pygame.quit()
                    sys.exit()
        pygame.display.update()
