import time
import sys
import random
import pandas as pd
import os
from src.pokemon import Pokemon, crear_pokemon_por_id


def cargar_pokemon(csv_file):
    return pd.read_csv(csv_file)

def elegir_pokemon(csv_file):
    df_pokemon = cargar_pokemon(csv_file)
    pokemon_nombres = df_pokemon['Name'].tolist()  # Nombre de los Pokémon en el CSV
    print("Elige tu Pokémon:")
    for i, nombre in enumerate(pokemon_nombres, 1):
        print(f"{i}. {nombre}")
    eleccion = int(input("Ingresa el número de tu elección: "))
    if 1 <= eleccion <= len(pokemon_nombres):
        pokemon_elegido = crear_pokemon_por_id(df_pokemon, eleccion)
        return pokemon_elegido
    else:
        print("Elección inválida.")
        return None

def calcular_dano(jugador, enemigo, ataque_fisico=True):
    # Parámetros fijos
    N = 100  # Nivel del Pokemón
    P = 1    # Poder del ataque
    E = 1    # Efectividad
    B = 1    # Bonificación de mismo tipo
    V = random.randint(85, 100)  # Variación entre 85 y 100

    # Determinar el valor de A (ataque)
    if ataque_fisico:
        A = jugador['pokemon'].attack  # Ataque físico
    else:
        A = jugador['pokemon'].sp_attack  # Ataque especial

    # Determinar el valor de D (defensa del enemigo)
    if ataque_fisico:
        D = enemigo['pokemon'].defense  # Defensa física del enemigo
    else:
        D = enemigo['pokemon'].sp_defense  # Defensa especial del enemigo

    # Aplicar la fórmula del daño
    dano = 0.01 * B * E * V * (((0.2 * N + 1) * A * P) / (25 * D) + 2)

    return dano

def turno_jugador(jugador, enemigo):
    print(f"\nTurno de {jugador['nombre']} ({jugador['pokemon'].nombre}):")
    print(f"{jugador['pokemon'].nombre} ataca a {enemigo['pokemon'].nombre}!")
    # El daño está basado en el valor de ataque del Pokémon
    dano = random.randint(5, jugador['pokemon'].attack)  # Usamos el atributo `attack` del Pokémon
    enemigo['vida'] -= dano
    print(f"¡{jugador['pokemon'].nombre} hizo {dano} de daño!")
    # Verifica si el enemigo ha sido derrotado
    if enemigo['vida'] <= 0:
        print(f"¡{enemigo['pokemon'].nombre} ha sido derrotado!")
        return True
    return False


def juego():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "../pokemons/gen01.csv")
    # Configurar jugadores
    jugador1 = {
        "nombre": input("Jugador 1, ingresa tu nombre: "),
        "pokemon": elegir_pokemon(csv_path),
    }
    jugador2 = {
        "nombre": "IA malévola",
        "pokemon": elegir_pokemon(csv_path),
    }
    # Actualizar los jugadores con los atributos del Pokémon elegido
    jugador1['vida'] = jugador1['pokemon']['HP']
    jugador1['ataque'] = jugador1['pokemon']['Attack']
    jugador2['vida'] = jugador2['pokemon']['HP']
    jugador2['ataque'] = jugador2['pokemon']['Attack']
    print(f"\n¡Comienza la batalla entre {jugador1['pokemon']['Name']} y {jugador2['pokemon']['Name']}!")
    # Ciclo de batalla
    while True:
        if turno_jugador(jugador1, jugador2):
            print(f"\n¡{jugador1['nombre']} gana!")
            break
        if turno_jugador(jugador2, jugador1):
            print(f"\n¡{jugador2['nombre']} gana!")
            break

# Ejecutar el juego
if __name__ == "__main__":
    juego()
