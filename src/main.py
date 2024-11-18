import pygame
import sys
from src.menus.button import Button
from src.turn import cargar_csv, elegir_pokemon_aleatorio  # Importa las funciones necesarias
import os

pygame.init()
SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Menu")
BG = pygame.image.load("../assets/menu/Background.png")
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))
base_dir = os.path.dirname(os.path.abspath(__file__))
csv_path_pokemons = os.path.join(base_dir, "../pokemons/gen01only3.csv")

# Cargar los Pokémon desde el CSV
pokemons = cargar_csv(csv_path_pokemons)

# Extraer las columnas necesarias
pokemons_list = pokemons[['ID_p', 'Name']].values.tolist()  # Extract ID and Name as a list of tuples
pokemons_list.append(['?', 'Random'])  # Añadir el Pokémon aleatorio a la lista

# Variables de desplazamiento para ambas listas
scroll_y_1 = 0
scroll_y_2 = 0
scroll_speed = 30  # Velocidad de desplazamiento
scrollbar_width = 20  # Ancho de la barra de desplazamiento vertical
scrollbar_height = 100  # Tamaño de la barra de desplazamiento vertical
scroll_y_max_1 = len(pokemons_list) * 30  # Máximo desplazamiento para la lista 1
scroll_y_max_2 = len(pokemons_list) * 30  # Máximo desplazamiento para la lista 2

def get_font(size):  # Devuelve la fuente Press-Start-2P en el tamaño deseado
    return pygame.font.Font("../assets/menu/font.ttf", size)

def draw_scrollbar(scroll_y, max_scroll_y, list_pos_x):
    """Dibuja la barra de desplazamiento vertical al lado de cada lista."""
    scrollbar_height = SCREEN.get_height() * (SCREEN.get_height() / max_scroll_y)  # Ajusta la altura de la barra
    pygame.draw.rect(SCREEN, (169, 169, 169), (list_pos_x + 200, 0, scrollbar_width, SCREEN.get_height()))  # Fondo de la barra
    scrollbar_position = (SCREEN.get_height() - scrollbar_height) * (scroll_y / max_scroll_y)
    pygame.draw.rect(SCREEN, (0, 0, 0), (list_pos_x + 200, scrollbar_position, scrollbar_width, scrollbar_height))  # Barra de desplazamiento

def move_scrollbars():
    """Mueve las barras de desplazamiento según las entradas del mouse."""
    global scroll_y_1, scroll_y_2

    # Obtén las posiciones del mouse
    mouse_x, mouse_y = pygame.mouse.get_pos()

    # Movimiento de la barra vertical de la lista 1
    if mouse_x >= SCREEN.get_width() - scrollbar_width - 200:
        if pygame.mouse.get_pressed()[0]:  # Si se presiona el botón izquierdo del ratón
            scroll_y_1 = max(0, min(mouse_y - scrollbar_height // 2, scroll_y_max_1 - SCREEN.get_height()))

    # Movimiento de la barra vertical de la lista 2
    if mouse_x >= SCREEN.get_width() - scrollbar_width:
        if pygame.mouse.get_pressed()[0]:  # Si se presiona el botón izquierdo del ratón
            scroll_y_2 = max(0, min(mouse_y - scrollbar_height // 2, scroll_y_max_2 - SCREEN.get_height()))

def play():
    global scroll_y_1, scroll_y_2  # Usamos las variables globales para controlar los desplazamientos
    while True:
        PLAY_MOUSE_POS = pygame.mouse.get_pos()
        SCREEN.fill("black")

        # Mostrar la lista de Pokémon en la parte izquierda (Lista 1) con scroll
        pokemon_texts_1 = [
            get_font(20).render(f"{pokemon[0]}: {pokemon[1]}", True, "White")
            for pokemon in pokemons_list
        ]
        # Limitar el número de Pokémon visibles en la pantalla para la lista 1
        visible_pokemons_1 = pokemon_texts_1[max(0, scroll_y_1 // 30):min((scroll_y_1 + SCREEN.get_height()) // 30, len(pokemon_texts_1))]
        for i, text in enumerate(visible_pokemons_1):
            SCREEN.blit(text, (20, 20 + i * 30))  # Ajustar la posición según la cantidad de Pokémon

        # Mostrar la lista de Pokémon en la parte derecha (Lista 2) con scroll
        pokemon_texts_2 = [
            get_font(20).render(f"{pokemon[0]}: {pokemon[1]}", True, "White")
            for pokemon in pokemons_list
        ]
        # Limitar el número de Pokémon visibles en la pantalla para la lista 2
        visible_pokemons_2 = pokemon_texts_2[max(0, scroll_y_2 // 30):min((scroll_y_2 + SCREEN.get_height()) // 30, len(pokemon_texts_2))]
        for i, text in enumerate(visible_pokemons_2):
            SCREEN.blit(text, (SCREEN.get_width() // 2 + 20, 20 + i * 30))  # Ajustar la posición de la lista 2

        # Dibujar las barras de desplazamiento
        draw_scrollbar(scroll_y_1, scroll_y_max_1, list_pos_x=0)  # Barra de desplazamiento para la lista 1
        draw_scrollbar(scroll_y_2, scroll_y_max_2, list_pos_x=SCREEN.get_width() // 2)  # Barra de desplazamiento para la lista 2

        # Botón de retroceder
        PLAY_BACK = Button(image=None, pos=(640, 660),
                           text_input="BACK", font=get_font(65), base_color="White", hovering_color="Green")
        PLAY_BACK.changeColor(PLAY_MOUSE_POS)
        PLAY_BACK.update(SCREEN)

        # Control de eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            # Movimiento con la rueda del ratón
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4:  # Rueda del ratón hacia arriba
                    scroll_y_1 = max(0, scroll_y_1 - scroll_speed)
                    scroll_y_2 = max(0, scroll_y_2 - scroll_speed)
                if event.button == 5:  # Rueda del ratón hacia abajo
                    scroll_y_1 = min(scroll_y_max_1 - SCREEN.get_height(), scroll_y_1 + scroll_speed)
                    scroll_y_2 = min(scroll_y_max_2 - SCREEN.get_height(), scroll_y_2 + scroll_speed)

                move_scrollbars()  # Movimiento cuando se hace clic en la barra

                # Botón de retroceder
                if PLAY_BACK.checkForInput(PLAY_MOUSE_POS):  # Si se hace clic en "BACK"
                    main_menu()

        pygame.display.update()


def main_menu():
    while True:
        # Dibujar el fondo redimensionado
        SCREEN.blit(BG, (0, 0))
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        MENU_TEXT = get_font(100).render("", True, "#b68f40")
        MENU_RECT = MENU_TEXT.get_rect(center=(640, 100))
        PLAY_BUTTON = Button(image=pygame.image.load("../assets/menu/Play Rect.png"), pos=(640, 250),
                             text_input="JUGAR", font=get_font(65), base_color="#d7fcd4", hovering_color="White")
        QUIT_BUTTON = Button(image=pygame.image.load("../assets/menu/Quit Rect.png"), pos=(640, 400),
                             text_input="SALIR", font=get_font(65), base_color="#d7fcd4", hovering_color="White")
        SCREEN.blit(MENU_TEXT, MENU_RECT)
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


main_menu()
