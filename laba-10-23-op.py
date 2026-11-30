import pytest
from laba_10_num_1 import kth_smallest


# Тест 1. Первый наименьший элемент
def test_kth_smallest_first():
    numbers = [3, 1, 2]
    k = 1

    result = kth_smallest(numbers, k)

    assert result == 1


# Тест 2. Последний элемент
def test_kth_smallest_last():
    numbers = [3, 1, 2]
    k = 3

    result = kth_smallest(numbers, k)

    assert result == 3


# Тест 3. Работа с дубликатами
def test_kth_smallest_duplicates():
    numbers = [1, 1, 2]
    k = 2

    result = kth_smallest(numbers, k)

    assert result == 1


# Тест 4. Обработка нулевого k
def test_kth_smallest_zero():
    numbers = [1]
    k = 0

    with pytest.raises(ValueError):
        kth_smallest(numbers, k)


# Тест 5. Выход за границы списка
def test_kth_smallest_out_of_range():
    numbers = [1]
    k = 2

    with pytest.raises(ValueError):
        kth_smallest(numbers, k)


# Тест 6. Сохранение исходного списка
def test_kth_smallest_original_unchanged():
    numbers = [3, 1, 2]
    k = 1

    kth_smallest(numbers, k)

    assert numbers == [3, 1, 2]
