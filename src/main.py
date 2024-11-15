import time
import numpy as np
import sys
import random

def imprimir_con_retraso(s):
    for c in s:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.05)

class Pokemon:
    def distribuir_evs(self, evs, hp_max, attack, defense, sp_attack, sp_defense, speed):
        return 0

    import random

    def generar_numeros_aleatorios_con_suma(evs, N):
        # Generar 6 números aleatorios iniciales
        numeros = [random.random() for _ in range(6)]

        # Calcular el factor de escala para ajustar la suma a evs
        suma_actual = sum(numeros)
        factor = evs / suma_actual

        # Escalar los números para que la suma sea exactamente M
        numeros = [num * factor for num in numeros]

        # Ajustar para garantizar que los valores sean enteros (opcional)
        numeros_enteros = [round(num) for num in numeros]
        diferencia = M - sum(numeros_enteros)

        # Corregir la diferencia distribuyendo uniformemente
        for i in range(abs(diferencia)):
            if diferencia > 0:
                numeros_enteros[i % N] += 1
            elif diferencia < 0:
                numeros_enteros[i % N] -= 1

    def __init__(self, id, type1, type2, total, hp_max, attack, defense, sp_attack, sp_defense, speed):
        self.id = id
        self.type1 = type1
        self.type2 = type2
        self.evs = total
        self.hp_max = hp_max
        self.attack = attack
        self.defense = defense
        self.sp_attack = sp_attack
        self.sp_defense = sp_defense
        self.speed = speed
        self.distribuir_evs(self, self.evs, self.hp_max, self.attack, self.defense, self.sp_attack, self.sp_defense, self.speed)



class Batalla:
    def __init__(self, pokemon1, pokemon2):
        self.pokemon1 = pokemon1
        self.pokemon2 = pokemon2
