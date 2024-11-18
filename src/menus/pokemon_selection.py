import pygame
import random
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
pygame.display.set_caption("Menú de Selección de Pokémon")

# Lista de Pokémon
pokemons = [f"Pokémon {i + 1}" for i in range(83)] + ["?"]
# Estados
selected_pokemons = [[], []]  # Equipos de Jugador 1 y Jugador 2
current_player = 0  # Índice del jugador seleccionando Pokémon (0 o 1)

class SeleccionPokemon:
    def __init__(self):
        # Inicializamos los botones y el estado de los jugadores
        self.selected_pokemons = [[], []]
        self.current_player = 0

    def dibujar(self):
        screen.fill(WHITE)

        # Mostrar Pokémon seleccionados
        for i, equipo in enumerate(self.selected_pokemons):
            equipo_text = font.render(f"Equipo Jugador {i + 1}: {', '.join(equipo)}", True, RED if i == 0 else BLUE)
            screen.blit(equipo_text, (50, 50 + i * 50))

        # Rectángulos de selección
        char_width, char_height = 100, 50
        margin = 10
        cols = WIDTH // (char_width + margin)

        for i, pokemon in enumerate(pokemons):
            x = (i % cols) * (char_width + margin) + margin
            y = HEIGHT - 200 + (i // cols) * (char_height + margin)
            char_rect = pygame.Rect(x, y, char_width, char_height)
            pygame.draw.rect(screen, GRAY, char_rect)

            pokemon_text = font.render(pokemon, True, BLACK)
            screen.blit(pokemon_text, (x + 5, y + 5))

    def manejar_eventos(self, event, mouse_pos, cambiar_escena):
        if event.type == pygame.MOUSEBUTTONDOWN:
            char_width, char_height = 100, 50
            margin = 10
            cols = WIDTH // (char_width + margin)
            for i, pokemon in enumerate(pokemons):
                x = (i % cols) * (char_width + margin) + margin
                y = HEIGHT - 200 + (i // cols) * (char_height + margin)
                char_rect = pygame.Rect(x, y, char_width, char_height)
                if char_rect.collidepoint(mouse_pos):
                    if len(self.selected_pokemons[self.current_player]) < 6:
                        if pokemon == "?":
                            self.selected_pokemons[self.current_player].append(random.choice(pokemons[:-1]))
                        else:
                            self.selected_pokemons[self.current_player].append(pokemon)

                        # Cambiar al otro jugador cuando se seleccionen 6 Pokémon
                        if len(self.selected_pokemons[self.current_player]) == 6:
                            self.current_player = (self.current_player + 1) % 2

        # Comprobar si ambos jugadores han seleccionado sus Pokémon
        if all(len(equipo) == 6 for equipo in self.selected_pokemons):
            print("Equipos finalizados:")
            print(f"Jugador 1: {self.selected_pokemons[0]}")
            print(f"Jugador 2: {self.selected_pokemons[1]}")
            cambiar_escena("menu_inicio")

