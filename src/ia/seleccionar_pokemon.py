from src.fight.carga_datos import *
from src.ia.estrategias import *
from src.fight.pokemon import *


def calcular_fitness(pokemon, rival, tabla_tipos):
    #Aqui escogemos la estrategia
    ataque_p = estrategia_mejor_dano(pokemon, rival, tabla_tipos)
    dano_p = calcular_dano(pokemon, rival, ataque_p, tabla_tipos)

    ataque_r = estrategia_mejor_dano(rival, pokemon, tabla_tipos)
    dano_r = calcular_dano(rival, pokemon, ataque_r, tabla_tipos)

    turnos_para_vencer = rival.hp_max / dano_p
    turnos_para_ser_vencido = pokemon.hp_max / dano_r

    return 1 / turnos_para_vencer if turnos_para_vencer < turnos_para_ser_vencido else 0

# Suponiendo que 'elegir_pokemon_aleatorio' devuelve un objeto Pokemon
def algoritmo_genetico(rival, dataframe_p, tabla_tipos, generaciones=200):
    poblacion = [crear_pokemon_por_id(dataframe_p, dataframe_a, i) for i in range(1,83)]

    for generacion in range(generaciones):
        # Evaluar fitness
        fitness = [calcular_fitness(pokemon, rival, tabla_tipos) for pokemon in poblacion]

        # Seleccionar los mejores (elitismo)
        mejores_indices = sorted(range(len(fitness)), key=lambda i: fitness[i], reverse=True)[:83 // 2]
        padres = [poblacion[i] for i in mejores_indices]

        # Cruce: Selección de mejores sin modificación
        poblacion = padres * 2

    # Retornar el mejor Pokémon
    fitness = [calcular_fitness(pokemon, rival, tabla_tipos) for pokemon in poblacion]
    mejor_pokemon = poblacion[fitness.index(max(fitness))]
    return mejor_pokemon


# Ejemplo de uso
if __name__ == "__main__":
    # Seleccionar un Pokémon rival
    rival = elegir_pokemon_aleatorio(dataframe_p, dataframe_a)
    print("Rival:", rival.nombre)

    mejor_pokemon = algoritmo_genetico(rival, dataframe_p, tabla_tipos)
    print("Mejor Pokémon generado:", mejor_pokemon.nombre)
