from src.fight.carga_datos import *
from src.ia.estrategias import *
from src.fight.pokemon import *

def calcular_fitness(pokemon, rival, tabla_tipos, estrategia):
    # Aqui escogemos la estrategia
    ataque_p = seleccionar_estrategia(estrategia, pokemon, rival, tabla_tipos)
    dano_p = calcular_dano(pokemon, rival, ataque_p, tabla_tipos)

    # Suponemos que el rival siempre hará el máximo daño
    ataque_r = estrategia_mejor_dano(rival, pokemon, tabla_tipos)
    dano_r = calcular_dano(rival, pokemon, ataque_r, tabla_tipos)

    turnos_para_vencer = rival.hp_max / dano_p if dano_p > 0 else 1000000000
    turnos_para_ser_vencido = pokemon.hp_max / dano_r if dano_r > 0 else 1000000000

    return 1 / turnos_para_vencer if turnos_para_vencer + 1 <= turnos_para_ser_vencido else 0


def algoritmo_genetico(rival, tabla_tipos, estrategia, generaciones=100, num_individuos=150):
    # Crear la población inicial de 83 Pokémon
    poblacion = []

    for i in range(num_individuos):
        poblacion.append(elegir_pokemon_aleatorio(dataframe_p, dataframe_a))

    for generacion in range(generaciones):
        # Evaluar fitness
        fitness = [calcular_fitness(pokemon, rival, tabla_tipos, estrategia) for pokemon in poblacion]

        # Seleccionar el mejor (elitismo)
        mejor_indice = max(range(len(fitness)), key=lambda i: fitness[i])
        mejor_pokemon = poblacion[mejor_indice]

        # Cruce: Reemplazar la población con clones del mejor Pokémon
        poblacion = [mejor_pokemon] * num_individuos

    # Evaluar de nuevo el fitness para los Pokémon de la población
    fitness = [calcular_fitness(pokemon, rival, tabla_tipos, estrategia) for pokemon in poblacion]

    # Seleccionar el mejor Pokémon final
    mejor_indice_final = max(range(len(fitness)), key=lambda i: fitness[i])
    mejor_pokemon_final = poblacion[mejor_indice_final]

    print("Mejor Pokemon contra: ", rival.nombre , " es : " , mejor_pokemon_final.nombre)
    # Retornar el mejor Pokémon
    return mejor_pokemon_final


# Ejemplo de uso
if __name__ == "__main__":
    # Seleccionar un Pokémon rival
    rival = elegir_pokemon_aleatorio(dataframe_p, dataframe_a)
    print("Rival:", rival.nombre)

    estrategia = 'mejor_dano'
    algoritmo_genetico(rival, tabla_tipos, estrategia)


