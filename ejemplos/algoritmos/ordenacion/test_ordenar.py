import random

import pytest

from ordenar import mergesort, quicksort


@pytest.mark.parametrize("fn", [quicksort, mergesort])
@pytest.mark.parametrize("datos", [[], [1], [3, 1, 2], [5, 5, 1, 5], list(range(50, 0, -1))])
def test_ordena_igual_que_sorted(fn, datos):
    assert fn(list(datos)) == sorted(datos)


@pytest.mark.parametrize("fn", [quicksort, mergesort])
def test_datos_aleatorios(fn):
    datos = [random.randint(-1000, 1000) for _ in range(1000)]
    assert fn(list(datos)) == sorted(datos)
