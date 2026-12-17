---
tags:
  - algoritmos
  - python
  - rendimiento
---

# Rendimiento de algoritmos de ordenación

!!! abstract "Resumen"
    Comparamos **Quicksort**, **Mergesort** y **Timsort** (el `sorted()` de Python) con datos aleatorios
    y casi ordenados. **Conclusión:** Timsort gana siempre, y con datos casi ordenados es hasta
    **70 veces** más rápido que nuestras implementaciones.

| | |
|---|---|
| **Fecha** | Diciembre 2026 |
| **Estado** | ✅ Terminada |
| **Código** | [`ejemplos/algoritmos/ordenacion/`](https://github.com/lrocarom/wiki-learning/tree/main/ejemplos/algoritmos/ordenacion) |

## Pregunta

¿Qué algoritmo de ordenación conviene usar según cómo vengan los datos de entrada?

## Método

![Flujo de la investigación](flujo.drawio.svg){ align=right width=420 }

Seguimos el flujo de la derecha. El diagrama es un archivo **`.drawio.svg`**: se ve como imagen,
pero se puede abrir y editar con draw.io (en VS Code o en app.diagrams.net).

1. Implementamos Quicksort y Mergesort en Python.
2. Generamos dos tipos de datos de 20 000 elementos:
    - **aleatorios**,
    - **casi ordenados** (ordenados con un 1 % de elementos desordenados).
3. Medimos el tiempo medio de 5 ejecuciones de cada algoritmo.

### Las implementaciones

El código que ves aquí **no está copiado**: se incluye directamente del archivo
`ejemplos/algoritmos/ordenacion/ordenar.py`, así que siempre está actualizado.

=== "Quicksort"

    ```python
    --8<-- "ejemplos/algoritmos/ordenacion/ordenar.py:quicksort"
    ```

=== "Mergesort"

    ```python
    --8<-- "ejemplos/algoritmos/ordenacion/ordenar.py:mergesort"
    ```

=== "Medición"

    ```python
    --8<-- "ejemplos/algoritmos/ordenacion/ordenar.py:medir"
    ```

### Cómo reproducirlo

```bash
python ejemplos/algoritmos/ordenacion/ordenar.py   # ejecuta el experimento
pytest                                              # comprueba que los algoritmos son correctos
```

## Resultados

| Algoritmo | Datos aleatorios | Datos casi ordenados | ¿Estable? |
|-----------|-----------------:|---------------------:|:---------:|
| Quicksort | 0,0226 s | 0,0148 s | ❌ |
| Mergesort | 0,0268 s | 0,0205 s | ✅ |
| Timsort   | **0,0022 s** | **0,0002 s** | ✅ |

```mermaid
xychart-beta
    title "Tiempo con datos aleatorios (ms)"
    x-axis [Quicksort, Mergesort, Timsort]
    y-axis "ms" 0 --> 30
    bar [22.6, 26.8, 2.2]
```

!!! warning "Ojo"
    Los tiempos dependen de la máquina. Lo importante es la **comparación** entre algoritmos,
    no los valores absolutos.

## Conclusiones

- Timsort (el `sorted()` de Python) es el más rápido en ambos casos: está escrito en C y
  aprovecha los tramos que ya vienen ordenados.
- Con datos casi ordenados la diferencia se dispara.
- **Recomendación:** en Python, usar siempre `sorted()` / `list.sort()` salvo que haya un motivo especial.

??? note "Detalles: ¿por qué Quicksort no es estable?"
    Un algoritmo es *estable* si mantiene el orden original de los elementos iguales.
    Nuestro Quicksort separa los elementos en listas nuevas y no garantiza ese orden en
    implementaciones *in-place*.

## Referencias

- Documentación de Python: [Sorting HOW TO](https://docs.python.org/3/howto/sorting.html)
- Tim Peters, [listsort.txt](https://github.com/python/cpython/blob/main/Objects/listsort.txt)

## Próximos pasos

- [ ] Probar con datos de 1 millón de elementos.
- [ ] Comparar con una implementación en C.
