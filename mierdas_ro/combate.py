import random

def calcular_efectividad(tipo_ataque, tipo_defensor1, tipo_defensor2, matriz_efectividad):
    efectividad1 = matriz_efectividad.at[tipo_ataque, tipo_defensor1] if tipo_ataque in matriz_efectividad.index and tipo_defensor1 in matriz_efectividad.columns else 1.0
    efectividad2 = matriz_efectividad.at[tipo_ataque, tipo_defensor2] if tipo_ataque in matriz_efectividad.index and tipo_defensor2 in matriz_efectividad.columns else 1.0
    return efectividad1 * efectividad2

def calcular_dano(ataque, atacante, defensor, matriz_efectividad):
    Nivel = 50  # Nivel del atacante
    Bonificacion = 1.5 if ataque['Tipo'] in [atacante['Tipo1'], atacante['Tipo2']] else 1  # Bonificacion del mismo tipo
    Variacion = random.randint(85, 100)  # Variacion del dano
    Potencia = ataque['Potencia']
    Efectividad = calcular_efectividad(ataque['Tipo'], defensor['Tipo1'], defensor['Tipo2'], matriz_efectividad)

    if ataque['Categoria'] == 'Physical':
        Ataque = atacante['Ataque']
        Defensa = defensor['Defensa']
    else:
        Ataque = atacante['Ataque_Especial']
        Defensa = defensor['Defensa_Especial']

    dano = 0.01 * Bonificacion * Efectividad * Variacion * (((0.2 * Nivel + 1) * Ataque * Potencia) / (25 * Defensa) + 2)
    return max(1, int(dano))

def turno(atacante, defensor, matriz_efectividad):
    ataque = random.choice([atk for atk in atacante['Ataques'] if atk['PP'] > 0])
    if ataque:
        if random.random() <= ataque['Precision']:
            dano = calcular_dano(ataque, atacante, defensor, matriz_efectividad)
            defensor['HP'] -= dano
            return f"{atacante['Nombre']} uso {ataque['Nombre']} y causo {dano} puntos de dano!"
        else:
            return f"{atacante['Nombre']} uso {ataque['Nombre']} pero fallo!"
    return f"{atacante['Nombre']} no tiene ataques disponibles!"

def batalla(pokemon1, pokemon2, matriz_efectividad):
    while pokemon1['HP'] > 0 and pokemon2['HP'] > 0:
        if pokemon1['Velocidad'] >= pokemon2['Velocidad']:
            print(turno(pokemon1, pokemon2, matriz_efectividad))
            if pokemon2['HP'] > 0:
                print(turno(pokemon2, pokemon1, matriz_efectividad))
        else:
            print(turno(pokemon2, pokemon1, matriz_efectividad))
            if pokemon1['HP'] > 0:
                print(turno(pokemon1, pokemon2, matriz_efectividad))
    ganador = pokemon1 if pokemon1['HP'] > 0 else pokemon2
    return f"El ganador es {ganador['Nombre']}!"
