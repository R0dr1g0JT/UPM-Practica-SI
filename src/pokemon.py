import time
import sys
import random
import pandas as pd

def imprimir_con_retraso(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.05)

class Pokemon:
    def __init__(self, id_poke, type1, type2, total, hp_max, attack, defense, sp_attack, sp_defense, speed):
        self.id_poke = id_poke
        self.type1 = type1
        self.type2 = type2
        self.evs = total
        self.hp_max = hp_max
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.sumar_evs()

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
        return evs_distribuidos

    def sumar_evs(self):
        evs_distribuidos = self.distribuir_evs()
        self.hp_max += evs_distribuidos[0]
        self.attack =+ evs_distribuidos[1]
        self.defense += evs_distribuidos[2]
        self.sp_attack += evs_distribuidos[3]
        self.sp_defense += evs_distribuidos[4]
        self.speed += evs_distribuidos[5]

