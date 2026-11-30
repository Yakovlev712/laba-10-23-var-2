from laba_10_num_2 import caesar_cipher


# Тест 1. Обычный сдвиг
def test_caesar_cipher_basic():
    text = "abc"
    shift = 1

    result = caesar_cipher(text, shift)

    assert result == "bcd"


# Тест 2. Переход через конец алфавита
def test_caesar_cipher_wrap():
    text = "xyz"
    shift = 1

    result = caesar_cipher(text, shift)

    assert result == "yza"


# Тест 3. Заглавные буквы
def test_caesar_cipher_uppercase():
    text = "ABC"
    shift = 1

    result = caesar_cipher(text, shift)

    assert result == "BCD"


# Тест 4. Пробелы и специальные символы
def test_caesar_cipher_special_symbols():
    text = "a b!"
    shift = 1

    result = caesar_cipher(text, shift)

    assert result == "b c!"


# Тест 5. Полный оборот алфавита
def test_caesar_cipher_full_rotation():
    text = "abc"
    shift = 26

    result = caesar_cipher(text, shift)

    assert result == "abc"


# Тест 6. Отрицательный сдвиг
def test_caesar_cipher_negative_shift():
    text = "abc"
    shift = -1

    result = caesar_cipher(text, shift)

    assert result == "zab"
