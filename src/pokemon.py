import time
import sys
import random
import pandas as pd
import os

def imprimir_con_retraso(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.05)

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
        self.hp_max += int(evs_distribuidos[0] / 4)
        self.attack =+ int(evs_distribuidos[1]/4)
        self.defense += int(evs_distribuidos[2]/4)
        self.sp_attack += int(evs_distribuidos[3]/4)
        self.sp_defense += int(evs_distribuidos[4]/4)
        self.speed += int(evs_distribuidos[5]/4)

def crear_pokemon_por_id(dataframe_p, dataframe_a, id_poke):
    pokemon_filtrados = dataframe_p[(dataframe_p['ID_p'] == id_poke)]
    pokemon_seleccionado = pokemon_filtrados.sample().iloc[0]
    type1 = pokemon_seleccionado['Type1']
    type2 = pokemon_seleccionado['Type2']
    ataques_type1 = dataframe_a[dataframe_a['Type'] == type1].sample(n=2, replace=True)
    if type2 and type2 != "None":  # Si hay un segundo tipo
        ataques_type2 = dataframe_a[dataframe_a['Type'] == type2].sample(n=2, replace=True)
    else:  # Si no hay segundo tipo, usar ataques de tipo Normal
        ataques_type2 = dataframe_a[dataframe_a['Type'] == "Normal"].sample(n=2, replace=True)
    # Combinar ataques seleccionados
    ataques = pd.concat([ataques_type1, ataques_type2]).sample(frac=1).reset_index(drop=True)
    return Pokemon(
        nombre=pokemon_seleccionado['Name'],
        type1=type1,
        type2=type2,
        total=pokemon_seleccionado['Total'],
        hp_max=pokemon_seleccionado['HP'],
        attack=pokemon_seleccionado['Attack'],
        defense=pokemon_seleccionado['Defense'],
        sp_attack=pokemon_seleccionado['Sp.Atk'],
        sp_defense=pokemon_seleccionado['Sp.Def'],
        speed=pokemon_seleccionado['Speed'],
        attack_list=ataques[['Name', 'Type', 'Category', 'Power']].to_dict(orient='records')  # Guardar ataques como lista de diccionarios
    )

