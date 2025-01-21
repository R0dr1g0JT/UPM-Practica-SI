import random
import pandas as pd
from src.fight.carga_datos import *
from src.fight.pokemon import *
from src.ia.estrategias import *


# Algoritmo genético

def calcular_fitness(pokemon, rival, tabla_tipos):


    efectividad1 = calcular_efectividad(pokemon['Type1'], rival['Type1']) * (calcular_efectividad(pokemon['Type1'], rival['Type2']) if pd.notna(rival['Type2']) else 1)
    efectividad2 = calcular_efectividad(pokemon['Type2'], rival['Type1']) * (calcular_efectividad(pokemon['Type2'], rival['Type2']) if pd.notna(pokemon['Type2']) and pd.notna(rival['Type2']) else 1)

    efectividad = max(efectividad1, efectividad2)
    daño = max((pokemon['Attack'] * efectividad - rival['Defense']), 1)

    turnos_para_vencer = rival['HP'] / daño
    turnos_para_ser_vencido = pokemon['HP'] / max((rival['Attack'] - pokemon['Defense']), 1)

    return 1 / turnos_para_vencer if turnos_para_vencer < turnos_para_ser_vencido else 0

def algoritmo_genetico(rival, dataframe_p, tabla_tipos, generaciones=6000, poblacion_size=50):
    poblacion = dataframe_p.sample(n=poblacion_size).to_dict(orient='records')

    for generacion in range(generaciones):
        # Evaluar fitness
        fitness = [calcular_fitness(pokemon, rival, tabla_tipos) for pokemon in poblacion]

        # Seleccionar los mejores (elitismo)
        mejores_indices = sorted(range(len(fitness)), key=lambda i: fitness[i], reverse=True)[:poblacion_size // 2]
        padres = [poblacion[i] for i in mejores_indices]

        # Cruce: Selección de mejores sin modificación
        poblacion = padres * 2

    # Retornar el mejor Pokémon
    fitness = [calcular_fitness(pokemon, rival, tabla_tipos) for pokemon in poblacion]
    mejor_pokemon = poblacion[fitness.index(max(fitness))]
    return mejor_pokemon

# Ejemplo de uso
if __name__ == "__main__":

    # Validar si hay espacios vacíos o inconsistencias en la tabla de tipos
    if ' ' in tabla_tipos.index or ' ' in tabla_tipos.columns:
        print("Advertencia: Se encontraron espacios vacíos en la tabla de tipos. Verifica los datos.")
        tabla_tipos = tabla_tipos.rename(index=lambda x: x.strip() if isinstance(x, str) else x, columns=lambda x: x.strip() if isinstance(x, str) else x)

    # Seleccionar un Pokémon rival
    rival_id = 1  # Cambiar ID según el Pokémon rival
    rival = dataframe_p[dataframe_p['ID_p'] == rival_id].iloc[0].to_dict()

    print("Rival:", rival)

    mejor_pokemon = algoritmo_genetico(rival, dataframe_p, tabla_tipos)
    print("Mejor Pokémon generado:", mejor_pokemon)
