import pandas as pd

# Inicializar tabla de efectividad con valores tipo float64
tipos = ['Normal', 'Fighting', 'Flying', 'Poison', 'Ground', 'Rock', 'Bug', 'Fire',
         'Water', 'Grass', 'Electric', 'Psychic', 'Ice', 'Dragon']

# Crear la tabla de efectividad inicializada con 1.0 (float)
efectividad_aprendida = pd.DataFrame(1.0, index=tipos, columns=tipos, dtype=float)


def actualizar_efectividad(tipo_ataque, tipo_defensor, resultado_efectividad):
    if tipo_ataque in efectividad_aprendida.index and tipo_defensor in efectividad_aprendida.columns:
        resultado_efectividad = ((efectividad_aprendida.loc[tipo_ataque, tipo_defensor]) + resultado_efectividad) / 2
        if resultado_efectividad >= 1.5:
            resultado_efectividad = 2

        elif resultado_efectividad <= 0.75:
            resultado_efectividad = 0.5

        else:
            resultado_efectividad = 1

        efectividad_aprendida.loc[tipo_ataque, tipo_defensor] = float(resultado_efectividad)


def obtener_efectividad(tipo_ataque, tipo_defensor):
    if tipo_ataque in efectividad_aprendida.index and tipo_defensor in efectividad_aprendida.columns:
        return float(efectividad_aprendida.loc[tipo_ataque, tipo_defensor])
    return 1.0  # Por defecto, neutro


def guardar_tabla_efectividad(ruta="efectividad_aprendida.csv"):
    efectividad_aprendida.to_csv(ruta)


def cargar_tabla_efectividad(ruta="efectividad_aprendida.csv"):
    global efectividad_aprendida
    efectividad_aprendida = pd.read_csv(ruta, index_col=0, dtype=float)  # Asegurarse de que el dtype sea float
