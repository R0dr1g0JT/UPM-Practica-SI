import random
import pandas as pd
class Attack:
    def __init__(self, name, type, category, power, accuracy, pp):
        self.name = name
        self.type = type
        self.category = category
        self.power = power
        self.accuracy = accuracy
        self.pp = pp


class Pokemon:
    def __init__(self, nombre, type1, type2, total, hp_max, attack, defense, sp_attack, sp_defense, speed):
        self.nombre = nombre
        self.type1 = type1
        self.type2 = type2
        self.evs = total  #-----> Para más adelante
        self.hp_max = hp_max
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.sumar_evs()  #-----> Para más adelante
        self.attack_list = [None] * 4

    def distribuir_evs(self):
        # Generar 6 números aleatorios iniciales
        numeros = [random.random() for _ in range(6)]
        # Calcular el factor de escala para ajustar la suma a evs
        suma_actual = sum(numeros)
        factor = self.evs / suma_actual
        # Escalar los números para que la suma sea exactamente evs
        numeros = [num * factor for num in numeros]
        # Ajustar para garantizar que los valores sean enteros
        evs_distribuidos = [round(num) for num in numeros]
        diferencia = self.evs - sum(evs_distribuidos)
        # Corregir la diferencia distribuyendo uniformemente
        for i in range(abs(diferencia)):
            if diferencia > 0:
                evs_distribuidos[i % 6] += 1
            elif diferencia < 0:
                evs_distribuidos[i % 6] -= 1
        # Ajustar para que ningún valor exceda 255
        for i in range(len(evs_distribuidos)):
            if evs_distribuidos[i] > 255:
                exceso = evs_distribuidos[i] - 255
                evs_distribuidos[i] = 255
                # Redistribuir el exceso entre los demás valores
                for j in range(exceso):
                    # Evitar distribuir a la misma posición que estamos ajustando
                    index = (i + j + 1) % 6
                    if evs_distribuidos[index] < 255:
                        evs_distribuidos[index] += 1
        return evs_distribuidos

    def sumar_evs(self):
        evs_distribuidos = self.distribuir_evs()
        self.hp_max += int(evs_distribuidos[0]/4)
        self.attack =+ int(evs_distribuidos[1]/4)
        self.defense += int(evs_distribuidos[2]/4)
        self.sp_attack += int(evs_distribuidos[3]/4)
        self.sp_defense += int(evs_distribuidos[4]/4)
        self.speed += int(evs_distribuidos[5]/4)


def crear_pokemon_por_id(dataframe_p, dataframe_a, id_poke):
    # Obtener datos del Pokémon por ID
    datos_pokemon = dataframe_p[dataframe_p['ID_p'] == id_poke].iloc[0]
    nombre = datos_pokemon['Name']
    type1 = datos_pokemon['Type1']
    type2 = datos_pokemon['Type2']
    total = datos_pokemon['Total']
    hp_max = datos_pokemon['HP']
    attack = datos_pokemon['Attack']
    defense = datos_pokemon['Defense']
    sp_attack = datos_pokemon['Sp.Atk']
    sp_defense = datos_pokemon['Sp.Def']
    speed = datos_pokemon['Speed']

    # Crear objeto de tipo Pokémon
    nuevo_pokemon = Pokemon(nombre, type1, type2, total, hp_max, attack, defense, sp_attack, sp_defense, speed)

    # Selección de ataques por tipo
    ataques_tipo1 = dataframe_a[dataframe_a['Type'] == type1]
    ataques_tipo2 = dataframe_a[dataframe_a['Type'] == type2] if type2 else dataframe_a[dataframe_a['Type'] == 'Normal']

    # Seleccionar al azar hasta 2 ataques de cada tipo
    ataques_tipo1 = ataques_tipo1.sample(min(2, len(ataques_tipo1)))
    ataques_tipo2 = ataques_tipo2.sample(min(2, len(ataques_tipo2)))

    # Concatenar los ataques
    ataques = pd.concat([ataques_tipo1, ataques_tipo2]).reset_index(drop=True)

    # Asignar los ataques al Pokémon
    for i, (_, ataque) in enumerate(ataques.iterrows()):
        # Desempaquetar la fila del ataque
        name = ataque['Name']
        type = ataque['Type']
        category = ataque['Category']
        power = ataque['Power']
        accuracy = ataque['Accuracy']
        pp = ataque['PP']

        # Crear el objeto ataque y asignarlo al Pokémon
        nuevo_ataque = Attack(name, type, category, power, accuracy, pp)

        # Asegurarse de no sobrescribir None en attack_list
        if i < len(nuevo_pokemon.attack_list):
            nuevo_pokemon.attack_list[i] = nuevo_ataque
        else:
            nuevo_pokemon.attack_list.append(nuevo_ataque)

    # Rellenar con ataques válidos si attack_list tiene menos de 4
    while len(nuevo_pokemon.attack_list) < 4:
        nuevo_pokemon.attack_list.append(Attack("Vacío", "Normal", "Special", 0, 0, 0))

    return nuevo_pokemon

