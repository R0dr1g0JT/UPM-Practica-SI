import time
import sys
import random
import pandas as pd
import os
from src.pokemon import Pokemon

def cargar_pokemon(csv_file):
    return pd.read_csv(csv_file)

base_dir = os.path.dirname(os.path.abspath(__file__))  # Carpeta actual del archivo python
csv_path = os.path.join(base_dir, "../pokemons/gen01.csv")  # Ruta relativa al CSV

# Cargar el archivo CSV
df_pokemon = cargar_pokemon(csv_path)


# Crear un Pokémon de tipo Agua
#pokemon_agua = crear_pokemon_por_nombre(df_pokemon, "Water")

# Mostrar los datos del Pokémon generado
#print(f"Nombre: {pokemon_agua.nombre}, Tipo1: {pokemon_agua.type1}, Tipo2: {pokemon_agua.type2}")
#print(f"HP: {pokemon_agua.hp_max}, Atk: {pokemon_agua.attack}, Def: {pokemon_agua.defense}, "
#      f"Sp.Atk: {pokemon_agua.sp_attack}, Sp.Def: {pokemon_agua.sp_defense}, Speed: {pokemon_agua.speed}")