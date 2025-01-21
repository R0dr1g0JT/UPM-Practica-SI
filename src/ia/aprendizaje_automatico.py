import numpy as np
import random
from individuo import *
from aprender_tabla_tipos import ejecutar_simulaciones, comparar_tablas
from src.ia.modificar_tabla_tipos import guardar_tabla_efectividad


def aprendizaje_automatico(num_individuos = 100, num_generaciones = 100):
    prob_mutar_pokemon = 0.3
    prob_mutar_tabla_tipos = 0.1
    poblacion = []
    poblacion_tmp = []
    for i in range(num_individuos):
        poblacion.append(generar_individuo())

    for i in range(num_generaciones):

        for individuo in poblacion:
            ejecutar_simulaciones(1,individuo.pokemon,individuo.tabla_tipos)

            if random.random() <= prob_mutar_pokemon:
                individuo.set_pokemon(elegir_pokemon_aleatorio(dataframe_p,dataframe_a))

            if random.random() <= prob_mutar_tabla_tipos:
                individuo.set_tabla_tipos(mutar_tabla_tipos(individuo.tabla_tipos))
        print(f"Generación: {i}")

    mejor_individuo = buscar_mejor_individuo(poblacion)
    print(mejor_individuo.get_tabla_tipos())
    #guardar_tabla_efectividad(mejor_individuo.get_tabla_tipos())

def mutar_tabla_tipos(tabla_tipos_individuo):
    num_mutaciones = random.randint(1,3)
    for i in range(num_mutaciones):

        fila = random.choice(tabla_tipos.index)
        columna = random.choice(tabla_tipos.columns)
        nuevo_valor = random.uniform(0.1,0.4)
        if random.random() <= 0.5:
            tabla_tipos_individuo.at[fila, columna] += nuevo_valor
        else:
            tabla_tipos_individuo.at[fila, columna] -= nuevo_valor
    return tabla_tipos_individuo


def buscar_mejor_individuo(poblacion):
    mejor_individuo = Individuo(None)
    mejor_porcentaje = 0.0

    for individuo in poblacion:
        porcentaje_actual = comparar_tablas(individuo.get_tabla_tipos())
        print(f"porcentaje acutal: {porcentaje_actual}, pokemon: {individuo.pokemon.nombre}")
        print(f"{individuo.tabla_tipos}")
        if mejor_porcentaje < porcentaje_actual:
            mejor_individuo = individuo
            mejor_porcentaje = porcentaje_actual
    print(f"mejor_porcentaje: {mejor_porcentaje}")
    return mejor_individuo


'''Aprendizaje automatico

creacion de poblacion con "y" entrenadores con:
    - 1 pokemon cada entrenador
    - matriz de tabla de tipos vacia

poblacion temporal para ir actualizando la inicial

do

seleccionar padres
tener el hijo
probabilidad de mutar la tabla de tipos del hijo
añadir el hijo a la población

while(x veces)

de la ultima poblacion seleccionar al entrenador con la mejor aproximación de la tabla de tipos original
    -Guardar su tabla aprendida en un fichero .csv
'''


def calcular_aptitud(individuo, tabla_real):
    # Usamos la diferencia cuadrática entre las tablas de tipos
    diferencia = np.sum((individuo.get_tabla_tipos() - tabla_real) ** 2)
    # Cuanto menor sea la diferencia, mejor será el individuo
    aptitud = 1 / (1 + diferencia)  # Se invierte la diferencia para que una menor sea mejor
    return aptitud


def seleccion_por_ruleta(poblacion, tabla_real, num_padres):
    aptitudes = []
    suma_aptitudes = 0

    # Calculamos las aptitudes de todos los individuos
    for individuo in poblacion:
        aptitud = calcular_aptitud(individuo, tabla_real)
        aptitudes.append(aptitud)
        suma_aptitudes += aptitud

    # Calculamos las probabilidades de selección
    probabilidades = [aptitud / suma_aptitudes for aptitud in aptitudes]

    padres = []
    for _ in range(num_padres):
        # Selección por ruleta: elegir un valor aleatorio y determinar qué individuo le corresponde
        r = random.random()
        acumulado = 0
        for i, probabilidad in enumerate(probabilidades):
            acumulado += probabilidad
            if acumulado >= r:
                padres.append(poblacion[i])
                break

    return padres

aprendizaje_automatico()