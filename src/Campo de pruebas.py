import random


def generar_numeros_aleatorios_con_suma(M, N):
    if N <= 0:
        raise ValueError("El número de valores (N) debe ser mayor que 0.")
    if M < 0:
        raise ValueError("La suma total (M) no puede ser negativa.")

    # Generar N números aleatorios iniciales
    numeros = [random.random() for _ in range(N)]

    # Calcular el factor de escala para ajustar la suma a M
    suma_actual = sum(numeros)
    factor = M / suma_actual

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

    return numeros_enteros


# Ejemplo de uso
M = 100
N = 5
resultado = generar_numeros_aleatorios_con_suma(M, N)
print(f"Números generados: {resultado}")
print(f"Suma: {sum(resultado)}")
