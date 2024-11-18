import random
import pandas as pd
import os
from src.pokemon import crear_pokemon_por_id

def cargar_csv(csv_file):
    return pd.read_csv(csv_file, delimiter=';')

def cargar_tabla_tipos(csv_path):
    tabla = pd.read_csv(csv_path, delimiter=';', index_col=0)
    tabla.index = tabla.index.str.strip()  # Limpiar espacios en índices
    tabla.columns = tabla.columns.str.strip()  # Limpiar espacios en columnas
    return tabla

def elegir_pokemon(csv_file_p, csv_file_a):
    df_pokemon = cargar_csv(csv_file_p)
    df_attack = cargar_csv(csv_file_a)
    pokemon_nombres = df_pokemon['Name'].tolist()  # Nombre de los Pokémon en el CSV
    print("Elige tu Pokémon:")
    for i, nombre in enumerate(pokemon_nombres, 1):
        print(f"{i}. {nombre}")
    eleccion = int(input("Ingresa el número de tu elección: "))
    if 1 <= eleccion <= len(pokemon_nombres):
        pokemon_elegido = crear_pokemon_por_id(df_pokemon, df_attack, eleccion)
        return pokemon_elegido
    else:
        print("Elección inválida.")
        return None

def calcular_efectividad(tabla_tipos, ataque, defensor):
    tipo_ataque = ataque.typ.strip()  # Limpiar espacios
    tipo1 = defensor.type1.strip()
    tipo2 = defensor.type2.strip() if defensor.type2 else None
    print(f"Tipo de ataque: {tipo_ataque}, Tipo defensor: {tipo1}, {tipo2}")
    try:
        efectividad1 = tabla_tipos.loc[tipo1, tipo_ataque]
        efectividad2 = tabla_tipos.loc[tipo2, tipo_ataque] if tipo2 else 1.0
        return float(efectividad1) * float(efectividad2)
    except KeyError as e:
        print(f"Error: Tipo no encontrado: {e}")
        raise

def calcular_dano(atacante, defensor, ataque, tabla_tipos):
    Lvl = 50  # Nivel del Pokémon atacante
    B = 1.5 if ataque.typ in [atacante.type1, atacante.type2] else 1  # Bonificación del mismo tipo
    V = random.randint(85, 100)  # Variación de daño
    P = ataque.power  # Potencia del ataque
    E = calcular_efectividad(tabla_tipos, ataque, defensor) # Efectividad del ataque

    if ataque.category == 'Physical':
        A = atacante.attack
        D = defensor.defense
    else:  # ataque.category == 'Special'
        A = atacante.sp_attack
        D = defensor.sp_defense

    if E == 2:
        print("¡El ataque es muy efectivo!")
    elif E == 0.5:
        print("¡El ataque es poco eficaz!")

    dano = 0.01 * B * E * V * (((0.2 * Lvl + 1) * A * P) / (25 * D) + 2)
    return int(dano)

def turno(jugador, enemigo, tabla_tipos):
    atacante = jugador['pokemon']
    defensor = enemigo['pokemon']
    print(f"\nTurno de {jugador['nombre']} ({atacante.nombre}):")
    print("Elige un ataque:")
    for i, ataque in enumerate(atacante.attack_list, 1):
        print(f"{i}. {ataque.name} ({ataque.typ} - {ataque.category}): Potencia {ataque.power}")

    while True:
        eleccion = int(input("\nIngresa el número del ataque: "))
        if 1 <= eleccion <= len(atacante.attack_list):
            ataque_seleccionado = atacante.attack_list[eleccion - 1]
            break
        else:
            print("Elección inválida. Intenta de nuevo.")

    print(f"\n{jugador['nombre']} ({atacante.nombre}) usa {ataque_seleccionado.name}!")
    accuracy = ataque_seleccionado.accuracy
    if random.uniform(0, 100) > accuracy:
        print(f"¡{atacante.nombre} usó {ataque_seleccionado.name} pero falló!")
        return False
    ataque_seleccionado.pp -= 1  # Reducir PP del ataque
    dano = calcular_dano(atacante, defensor, ataque_seleccionado, tabla_tipos)
    enemigo['vida'] -= dano
    print(f"¡{atacante.nombre} usó {ataque_seleccionado.name} e infligió {dano} de daño!")
    if enemigo['vida'] <= 0:
        print(f"¡{enemigo['pokemon'].nombre} ha sido derrotado!")
        return True
    else:
        print(f"¡{enemigo['nombre']} le queda {enemigo['vida']} de vida!")
    return False


def juego():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path_pokemons = os.path.join(base_dir, "../pokemons/gen01only3.csv")
    csv_path_attacks = os.path.join(base_dir, "../pokemons/attacks01.csv")
    csv_tabla_tipos = os.path.join(base_dir, "../pokemons/tabla_tipos_gen1.csv")

    tabla_tipos = cargar_tabla_tipos(csv_tabla_tipos)
    print("Índices (Tipos Defensores):", tabla_tipos.index.tolist())
    print("Columnas (Tipos Ataques):", tabla_tipos.columns.tolist())

    jugador1 = {
        "nombre": input("Jugador 1, ingresa tu nombre: "),
        "pokemon": elegir_pokemon(csv_path_pokemons, csv_path_attacks),
    }
    jugador2 = {
        "nombre": "IA malévola",
        "pokemon": elegir_pokemon(csv_path_pokemons, csv_path_attacks),
    }

    jugador1['vida'] = jugador1['pokemon'].hp_max
    jugador2['vida'] = jugador2['pokemon'].hp_max

    # Decidir quién inicia
    if jugador1['pokemon'].speed >= jugador2['pokemon'].speed:
        turno_actual, siguiente_turno = jugador1, jugador2
    else:
        turno_actual, siguiente_turno = jugador2, jugador1

    print(f"\n¡Comienza la batalla entre {jugador1['pokemon'].nombre} y {jugador2['pokemon'].nombre}!")
    while True:
        if turno(turno_actual, siguiente_turno, tabla_tipos):
            print(f"\n¡{turno_actual['nombre']} gana!")
            break
        turno_actual, siguiente_turno = siguiente_turno, turno_actual


# Ejecutar el juego
if __name__ == "__main__":
    juego()
