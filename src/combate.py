import os
from src.turn import*

def juego():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path_pokemons = os.path.join(base_dir, "../pokemons/gen01only3.csv")
    csv_path_attacks = os.path.join(base_dir, "../pokemons/attacks01.csv")
    csv_tabla_tipos = os.path.join(base_dir, "../pokemons/tabla_tipos_gen1.csv")
    tabla_tipos = cargar_tabla_tipos(csv_tabla_tipos)

    jugador1 = {
        "nombre": input("Jugador 1, ingresa tu nombre: "),
        "pokemon": elegir_pokemon_aleatorio(csv_path_pokemons, csv_path_attacks),
    }
    jugador2 = {
        "nombre": "IA malévola",
        "pokemon": elegir_pokemon_aleatorio(csv_path_pokemons, csv_path_attacks),
    }
    jugador1['vida'] = jugador1['pokemon'].hp_max
    jugador2['vida'] = jugador2['pokemon'].hp_max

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
