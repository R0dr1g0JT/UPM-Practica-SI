import pygame
from src.menus.button import*

# Configuración básica
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Fuente
font = pygame.font.Font(None, 40)

class MenuInicio:
    def __init__(self):
        # Botones de inicio y salida
        self.fight_button = Button(
            image=None,
            pos=(400, 250),
            text_input="Iniciar Combate",
            font=font,
            base_color=BLACK,
            hovering_color=RED,
        )

        self.exit_button = Button(
            image=None,
            pos=(400, 350),
            text_input="Salir",
            font=font,
            base_color=BLACK,
            hovering_color=RED,
        )

    def dibujar(self, mouse_pos):
        screen.fill(WHITE)
        self.fight_button.changeColor(mouse_pos)
        self.fight_button.update(screen)
        self.exit_button.changeColor(mouse_pos)
        self.exit_button.update(screen)

    def manejar_eventos(self, event, mouse_pos, cambiar_escena):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.fight_button.checkForInput(mouse_pos):
                cambiar_escena("seleccion_pokemon")
            elif self.exit_button.checkForInput(mouse_pos):
                pygame.quit()
                exit()
