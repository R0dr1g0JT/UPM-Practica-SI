import numpy as np
import random
from src.fight.pokemon import *
from mierdas_ro.carga_datos import *

class Individuo:
    def __init__(self, pokemon, tabla_tipos=np.zeros((14, 14), dtype=float)):
        self.pokemon = pokemon
        self.tabla_tipos = tabla_tipos


    def get_pokemon(self):
        return self.pokemon

    def get_tabla_tipos(self):
        return self.tabla_tipos

    def set_pokemon(self, pokemon):
        self.pokemon = pokemon

    def set_tabla_tipos(self, tabla_tipos):
        if isinstance(tabla_tipos, np.ndarray) and tabla_tipos.shape == (14, 14):
            self.tabla_tipos = tabla_tipos
        else:
            print("Error: La tabla de tipos debe ser una matriz 14x14 de tipo float.")



def generar_individuo():

    pokemon_aleatorio = random.choice(pokemon_lista)
    pokemon_objeto = Pokemon(
        nombre=pokemon_aleatorio['Nombre'],
        type1=pokemon_aleatorio['Tipo1'],
        type2=pokemon_aleatorio['Tipo2'],
        hp_max=pokemon_aleatorio['HP'],
        attack=pokemon_aleatorio['Ataque'],
        defense=pokemon_aleatorio['Defensa'],
        sp_attack=pokemon_aleatorio['Ataque_Especial'],
        sp_defense=pokemon_aleatorio['Defensa_Especial'],
        speed=pokemon_aleatorio['Velocidad']
        #falta ataques lista
    )

    return Individuo(pokemon_objeto)