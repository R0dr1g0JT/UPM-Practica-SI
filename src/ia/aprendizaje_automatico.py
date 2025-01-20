from individuo import *



def aprendizaje_automatico(num_individuos = 500, num_generaciones = 20000):

    poblacion = []
    poblacion_tmp = []
    for i in range(num_individuos):
        poblacion.append(generar_individuo())

    for i in range(num_generaciones):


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


