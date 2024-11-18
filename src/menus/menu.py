import pygame
import sys
from src.menus.button import Button
from src.fight.turn import cargar_csv
from src.menus.scrollbar import*
import os
import random

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Menu")
base_dir = os.path.dirname(os.path.abspath(__file__))
bg_path = os.path.join(base_dir, "../../assets/menu/Background.png")
if not os.path.exists(bg_path):
    raise FileNotFoundError(f"No se encontró la imagen de fondo en la ruta: {bg_path}")
BG = pygame.image.load(bg_path)
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))
csv_path_pokemons = os.path.join(base_dir, "../../pokemons/gen01only3.csv")

pokemons = cargar_csv(csv_path_pokemons)
pokemons_list = pokemons[['ID_p', 'Name']].values.tolist()  # Extraer ID y Nombre
pokemons_list.append(['?', 'Random'])  # Añadir el Pokémon aleatorio a la lista
scroll_y_max = max(0, len(pokemons_list) * 30 - SCREEN.get_height())  # Máximo desplazamiento ajustado

def get_font(size):
    font_path = os.path.join(base_dir, "../../assets/menu/font.ttf")
    if not os.path.exists(font_path):
        raise FileNotFoundError(f"No se encontró la imagen del font en la ruta: {font_path}")
    return pygame.font.Font(font_path, size)

def play():
    global scroll_y_max  # Usamos esta variable para manejar el desplazamiento
    scroll_y = 0  # Inicializamos el desplazamiento local
    equipo = []  # Lista para guardar los Pokémon seleccionados
    while True:
        SCREEN.fill("black")
        pokemon_texts = []
        rect_positions = []  # Guardar las áreas clicables de los Pokémon visibles
        start_idx = max(0, scroll_y // 30)
        end_idx = min((scroll_y + SCREEN.get_height()) // 30 + 1, len(pokemons_list))
        for i, pokemon in enumerate(pokemons_list[start_idx:end_idx]):
            text_color = "White"
            rect = pygame.Rect(10, 20 + i * 30, 200, 30)  # Área clicable
            rect_positions.append((rect, pokemon))  # Guardar el rectángulo y el Pokémon
            if rect.collidepoint(pygame.mouse.get_pos()):
                text_color = "Green"
            text = get_font(15).render(f"{pokemon[0]}: {pokemon[1]}", True, text_color)
            pokemon_texts.append(text)
            SCREEN.blit(text, rect.topleft)
        # Dibujar la barra de desplazamiento
        draw_scrollbar(SCREEN, scroll_y, scroll_y_max, list_pos_x=90)
        # Mostrar los Pokémon seleccionados (equipo)
        for idx, pokemon in enumerate(equipo):
            # Construir la ruta correcta de la imagen
            image_path = os.path.join(base_dir, "../../assets/pokemons", f"{pokemon}.png")
            if os.path.exists(image_path):
                image = pygame.image.load(image_path)
                image = pygame.transform.scale(image, (100, 100))  # Redimensionar la imagen
                x_pos = 300 + idx * 110
                y_pos = 0
                SCREEN.blit(image, (x_pos, y_pos))
            else:
                # Depuración: si no se encuentra la imagen
                print(f"Imagen no encontrada: {image_path}")

        # Dibujar el botón "BACK"
        PLAY_BACK = Button(image=None, pos=(640, 660),
                           text_input="BACK", font=get_font(25), base_color="White", hovering_color="Green")
        PLAY_BACK.changeColor(pygame.mouse.get_pos())
        PLAY_BACK.update(SCREEN)
        # Crear el botón "REMOVE" para eliminar el último Pokémon
        REMOVE_BUTTON = Button(image=None, pos=(1150, 660),
                               text_input="REMOVE", font=get_font(25), base_color="White", hovering_color="Green")
        REMOVE_BUTTON.changeColor(pygame.mouse.get_pos())
        REMOVE_BUTTON.update(SCREEN)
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
                # Verificar clic en el botón "REMOVE"
                if REMOVE_BUTTON.checkForInput(pygame.mouse.get_pos()):  # Clic en "REMOVE"
                    if len(equipo) > 0:  # Eliminar el último Pokémon solo si hay alguno en el equipo
                        equipo.pop()  # Eliminar el último Pokémon
                # Detectar clic en un Pokémon
                for rect, pokemon in rect_positions:
                    if rect.collidepoint(event.pos):  # Verificar si el clic está dentro del rectángulo
                        selected_name = pokemon[1]
                        if selected_name == "Random":  # Si es "Random", elegir un Pokémon aleatorio
                            selected_name = random.choice([p[1] for p in pokemons_list[:-1]])
                        if len(equipo) < 6:  # Limitar el equipo a 6 Pokémon
                            equipo.append(selected_name)
                        break
        pygame.display.update()

def main_menu():
    while True:
        SCREEN.blit(BG, (0, 0))
        MENU_MOUSE_POS = pygame.mouse.get_pos()
        # Ruta absoluta para los botones
        play_button_path = os.path.join(base_dir, "../../assets/menu/Play Rect.png")
        quit_button_path = os.path.join(base_dir, "../../assets/menu/Quit Rect.png")
        # Verifica la existencia de los archivos
        if not os.path.exists(play_button_path):
            raise FileNotFoundError(f"No se encontró la imagen del botón PLAY en la ruta: {play_button_path}")
        if not os.path.exists(quit_button_path):
            raise FileNotFoundError(f"No se encontró la imagen del botón QUIT en la ruta: {quit_button_path}")
        # Carga las imágenes
        PLAY_BUTTON = Button(image=pygame.image.load(play_button_path), pos=(640, 250),
                             text_input="JUGAR", font=get_font(65), base_color="#d7fcd4", hovering_color="White")
        QUIT_BUTTON = Button(image=pygame.image.load(quit_button_path), pos=(640, 400),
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
