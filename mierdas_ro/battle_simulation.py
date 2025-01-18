import random
import pandas as pd
from tipo_learning import actualizar_efectividad, obtener_efectividad, guardar_tabla_efectividad

# Cargar datos desde el data_loader
from carga_datos import pokemon_lista, efectividad_tipos_df

# Limpiar los nombres de tipos (eliminar espacios extra)
efectividad_tipos_df.columns = efectividad_tipos_df.columns.str.strip()
efectividad_tipos_df.index = efectividad_tipos_df.index.str.strip()


# Fórmula de cálculo de daño
def calcular_daño(nivel, ataque, poder, defensa, bonificacion, tipo_ataque, tipo_defensor, tipo_defensor2=None):
    """
    Calcula el daño de un ataque utilizando la fórmula dada, considerando la efectividad del tipo.
    """
    try:
        # Recuperar efectividad del primer tipo
        efectividad = efectividad_tipos_df.loc[tipo_ataque, tipo_defensor]
        # Si el segundo tipo es válido, multiplicar la efectividad
        if tipo_defensor2 and tipo_defensor2.strip():
            efectividad *= efectividad_tipos_df.loc[tipo_ataque, tipo_defensor2]
    except KeyError:
        # Si ocurre un error, asignar efectividad neutra
        efectividad = 1.0

    # Variación aleatoria
    variacion = random.randint(85, 100) / 100

    # Calcular daño
    daño = 0.01 * bonificacion * efectividad * variacion * (((0.2 * nivel + 1) * ataque * poder) / (25 * defensa) + 2)
    return round(daño)

def simular_combate(pokemon_ia, pokemon_rival):
    """
    Simula un combate entre dos Pokémon y actualiza la tabla de efectividad aprendida.
    """
    nivel = 50
    atacante, defensor = (pokemon_ia, pokemon_rival) if pokemon_ia['Velocidad'] > pokemon_rival['Velocidad'] else (pokemon_rival, pokemon_ia)

    max_turnos = 1000  # Limitar el combate a un máximo de 100 turnos
    turnos = 0

    while True:
        # Incrementar contador de turnos
        turnos += 1

        # Forzar la terminación del combate si excede el número máximo de turnos
        if turnos > max_turnos:
            print("Combate finalizado por límite de turnos.")
            return 'Empate'

        ataque = random.choice(atacante['Ataques'])
        tipo_ataque = ataque['Tipo']
        poder = ataque['Potencia']
        categoria = ataque['Categoria']
        ataque_valor = atacante['Ataque'] if categoria == 'Physical' else atacante['Ataque_Especial']
        defensa_valor = defensor['Defensa'] if categoria == 'Physical' else defensor['Defensa_Especial']
        bonificacion = 1.5 if tipo_ataque in [atacante['Tipo1'], atacante['Tipo2']] else 1

        # Calcular daño
        daño = calcular_daño(nivel, ataque_valor, poder, defensa_valor, bonificacion, tipo_ataque, defensor['Tipo1'], defensor['Tipo2'])
        defensor['HP'] -= daño

        # Verificar si el defensor fue derrotado
        if defensor['HP'] <= 0:
            ganador = 'IA' if defensor == pokemon_rival else 'Rival'
            resultado_efectividad = 2 if ganador == 'IA' else 0.5
            actualizar_efectividad(tipo_ataque, defensor['Tipo1'], resultado_efectividad)
            if defensor['Tipo2'] != '':
                actualizar_efectividad(tipo_ataque, defensor['Tipo2'], resultado_efectividad)
            return ganador

        # Cambiar roles atacante-defensor
        atacante, defensor = defensor, atacante


def comparar_tablas():
    coincidencias = 0
    total = 0

    # Iterar por todos los tipos en filas y columnas
    for tipo_ataque in efectividad_tipos_df.index:
        for tipo_defensor in efectividad_tipos_df.columns:
            valor_real = efectividad_tipos_df.loc[tipo_ataque, tipo_defensor]
            valor_aprendido = obtener_efectividad(tipo_ataque, tipo_defensor)

            # Contar como coincidencia si son iguales
            if round(valor_real, 2) == round(valor_aprendido, 2):
                coincidencias += 1
            total += 1

    porcentaje_aprendido = (coincidencias / total) * 100
    return porcentaje_aprendido


def ejecutar_simulaciones(n_simulaciones):
    victorias_ia = 0
    for _ in range(n_simulaciones):
        # Elegir Pokémon de manera aleatoria
        pokemon_rival = random.choice(pokemon_lista)
        pokemon_ia = random.choice(pokemon_lista)  # Inicialmente aleatorio, optimizable después

        # Simular combate
        ganador = simular_combate(pokemon_ia, pokemon_rival)
        if ganador == 'IA':
            victorias_ia += 1

    print(f"Victorias IA: {victorias_ia}/{n_simulaciones} ({(victorias_ia / n_simulaciones) * 100:.2f}%)")
    # Guardar la tabla aprendida tras las simulaciones
    guardar_tabla_efectividad()

    # Comparar las tablas y mostrar el porcentaje aprendido
    porcentaje_aprendido = comparar_tablas()
    print(f"Porcentaje de efectividades aprendidas correctamente: {porcentaje_aprendido:.2f}%")

if __name__ == "__main__":
    ejecutar_simulaciones(100000)


