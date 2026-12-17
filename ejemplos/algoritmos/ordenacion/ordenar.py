"""Algoritmos de ordenación usados en la investigación de rendimiento."""

import random
import time


# --8<-- [start:quicksort]
def quicksort(datos: list) -> list:
    """Ordena con Quicksort (no estable, versión simple)."""
    if len(datos) <= 1:
        return datos
    pivote = datos[len(datos) // 2]
    menores = [x for x in datos if x < pivote]
    iguales = [x for x in datos if x == pivote]
    mayores = [x for x in datos if x > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)
# --8<-- [end:quicksort]


# --8<-- [start:mergesort]
def mergesort(datos: list) -> list:
    """Ordena con Mergesort (estable)."""
    if len(datos) <= 1:
        return datos
    medio = len(datos) // 2
    izq, der = mergesort(datos[:medio]), mergesort(datos[medio:])
    resultado, i, j = [], 0, 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            resultado.append(izq[i]); i += 1
        else:
            resultado.append(der[j]); j += 1
    return resultado + izq[i:] + der[j:]
# --8<-- [end:mergesort]


# --8<-- [start:medir]
def medir(fn, datos: list, repeticiones: int = 5) -> float:
    """Devuelve el tiempo medio (en segundos) de ordenar `datos` con `fn`."""
    tiempos = []
    for _ in range(repeticiones):
        copia = list(datos)
        inicio = time.perf_counter()
        fn(copia)
        tiempos.append(time.perf_counter() - inicio)
    return sum(tiempos) / len(tiempos)
# --8<-- [end:medir]


if __name__ == "__main__":
    datos = [random.randint(0, 10_000) for _ in range(20_000)]
    casi_ordenados = sorted(datos)
    casi_ordenados[::100] = reversed(casi_ordenados[::100])

    print(f"{'Algoritmo':<12}{'Aleatorio':>12}{'Casi ordenado':>16}")
    for nombre, fn in [("Quicksort", quicksort), ("Mergesort", mergesort), ("Timsort", sorted)]:
        print(f"{nombre:<12}{medir(fn, datos):>11.4f}s{medir(fn, casi_ordenados):>15.4f}s")
