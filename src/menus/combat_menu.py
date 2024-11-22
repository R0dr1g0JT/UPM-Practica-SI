import pygame
import sys
import os
from src.menus.button import Button
from src.fight.combate import juego
from src.fight.turn import cargar_csv
from src.fight.pokemon import *
from src.fight.turn import*

pygame.init()

SCREEN = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("Combat")

# Rutas y carga de datos
base_dir = os.path.dirname(os.path.abspath(__file__))
bg_path = os.path.join(base_dir, "../../assets/menu/bg_combat.png")
if not os.path.exists(bg_path):
    raise FileNotFoundError(f"No se encontró la imagen de fondo en la ruta: {bg_path}")
BG = pygame.image.load(bg_path)
BG = pygame.transform.scale(BG, (SCREEN.get_width(), SCREEN.get_height()))
csv_path_pokemons = os.path.join(base_dir, "../../pokemons/gen01only3.csv")
csv_path_ataques = os.path.join(base_dir, "../../pokemons/attacks01.csv")
csv_tabla_tipos = os.path.join(base_dir, "../../pokemons/tabla_tipos_gen1.csv")

ataques = cargar_csv(csv_path_ataques)
pokemons = cargar_csv(csv_path_pokemons)
tabla_tipos = cargar_tabla_tipos(csv_tabla_tipos)
pokemons_list = pokemons[['ID_p', 'Name']].values.tolist()
pokemons_list.append(['?', 'Random'])  # Añadir opción aleatoria
scroll_y_max = max(0, len(pokemons_list) * 30 - SCREEN.get_height())  # Máximo desplazamiento

sound_select = pygame.mixer.Sound("assets/sound/sonido_de_pokemon.flac")
# sound_pokemon = pygame.mixer.Sound(f"assets/sound/{pok_sound_path}.wav")

def combat(equipo):
    jugador1 = {
        "nombre": "Héroe",
        "equipo": equipo,
    }
    jugador2 = {
        "nombre": "IA malévola",
        "equipo": [elegir_pokemon_aleatorio(pokemons, ataques) for _ in range(6)],
    }

    print(f"\n¡{jugador1['nombre']} y {jugador2['nombre']} están listos para el combate!")
    print(f"Equipo de {jugador1['nombre']}: {[p.nombre for p in jugador1['equipo']]}")
    print(f"Equipo de {jugador2['nombre']}: {[p.nombre for p in jugador2['equipo']]}")

    turno_actual, siguiente_turno = decidir_turno(jugador1, jugador2)

    while jugador1["equipo"] and jugador2["equipo"]:
        print(f"\nTurno de {turno_actual['nombre']} con {turno_actual['equipo'][0].nombre}")
        print(f"{siguiente_turno['nombre']} tiene a {siguiente_turno['equipo'][0].nombre}")

        if turno(turno_actual, siguiente_turno, tabla_tipos):
            print(f"\n¡{siguiente_turno['nombre']} perdió a {siguiente_turno['equipo'][0].nombre}!")
            siguiente_turno["equipo"].pop(0)  # Retirar al Pokémon derrotado
            if siguiente_turno["equipo"]:  # Si el jugador tiene más Pokémon
                turno_actual, siguiente_turno = decidir_turno(turno_actual, siguiente_turno)
            continue  # Saltar el intercambio de turnos para respetar la nueva decisión

        turno_actual, siguiente_turno = siguiente_turno, turno_actual

    ganador = jugador1 if jugador1["equipo"] else jugador2
    print(f"\n¡{ganador['nombre']} gana el combate con {len(ganador['equipo'])} Pokémon restantes!")