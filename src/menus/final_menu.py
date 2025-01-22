from src.ia.seleccionar_pokemon import *
from src.menus.combat_menu import *

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("IA Selection")

# Configuración de música
music_path = os.path.join("assets/sound/File_Select_Medley.flac")
if not os.path.exists(music_path):
    raise FileNotFoundError(f"No se encontró el archivo de música en la ruta: {music_path}")
sound_select = pygame.mixer.Sound("assets/sound/sonido_de_pokemon.flac")
base_dir = os.path.dirname(os.path.abspath(__file__))
bg_white_path = os.path.join(base_dir, "../../assets/menu/fondo_blanco.png")
BG = pygame.image.load(bg_white_path)
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))

def final_menu(hp_text):
    while True:
        SCREEN.blit(BG, (0, 0))
        font = get_font(25)  # Fuente para el texto
        text_surface = font.render(hp_text, True, "Black")  # Renderizar el texto
        text_x = 700
        text_y = 325
        SCREEN.blit(text_surface, (text_x, text_y))  # Dibujar el texto en pantalla
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return