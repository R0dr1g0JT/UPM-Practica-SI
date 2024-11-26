import sys
from src.menus.button import *
from src.fight.combate import juego
from src.fight.turn import cargar_csv
from src.fight.pokemon import *
from src.fight.turn import *

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Combat")

# Configuración de música
music_path_back = os.path.join("assets/sound/battle.flac")
if not os.path.exists(music_path_back):
    raise FileNotFoundError(f"No se encontró el archivo de música en la ruta: {music_path_back}")
sound_select = pygame.mixer.Sound("assets/sound/sonido_de_pokemon.flac")
# sound_pokemon = pygame.mixer.Sound(f"assets/sound/{pok_sound_path}.wav")

# Cargar fondo del menú principal
base_dir = os.path.dirname(os.path.abspath(__file__))
bg_path = os.path.join(base_dir, "../../assets/menu/bg_combat.png")
if not os.path.exists(bg_path):
    raise FileNotFoundError(f"No se encontró la imagen de fondo en la ruta: {bg_path}")
BG = pygame.image.load(bg_path)
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))



csv_path_pokemons = os.path.join(base_dir, "../../dataheets/gen01only3.csv")
csv_path_ataques = os.path.join(base_dir, "../../dataheets/attacks01.csv")
csv_tabla_tipos = os.path.join(base_dir, "../../dataheets/tabla_tipos_gen1.csv")

tabla_tipos = cargar_tabla_tipos(csv_tabla_tipos)

def combat_menu(equipo):
    while True:
        # Cargar y reproducir música al entrar al menú
        if not pygame.mixer.music.get_busy():
            pygame.mixer.music.load(music_path_back)
            pygame.mixer.music.set_volume(0.3)  # Ajusta el volumen (0.0 a 1.0)
            pygame.mixer.music.play(-1)  # Reproduce en bucle infinito

        SCREEN.blit(BG, (0, 0))

        # Mostrar la imagen del Pokémon
        for idx, pokemon in enumerate(equipo):
            # Mostrar la imagen del Pokémon
            image_path = os.path.join(base_dir, "../../assets/pokemons", f"{pokemon.nombre}_back.png")
            if os.path.exists(image_path):
                image = pygame.image.load(image_path)
                image = pygame.transform.scale(image, (90, 90))
                image_x = 350
                image_y = 60 + idx * 100
                SCREEN.blit(image, (image_x, image_y))

        # Botón para volver al menú principal
        RETIRARSE_BUTTON = Button(image=None, pos=(1100, 650),
                             text_input="RENDIRSE", font=get_font(25), base_color="White", hovering_color="Green")
        RETIRARSE_BUTTON.changeColor(pygame.mouse.get_pos())
        RETIRARSE_BUTTON.update(SCREEN)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if RETIRARSE_BUTTON.checkForInput(pygame.mouse.get_pos()):
                    sound_select.play()
                    pygame.mixer.music.stop()
                    return

        pygame.display.update()

