"""Шифр Цезаря.

Программа переводит текст в верхний регистр и циклически сдвигает
буквы латинского и русского алфавитов. Цифры, пробелы и знаки
препинания остаются без изменений.
"""

LATIN_ALPHABET: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
RUSSIAN_ALPHABET: str = "АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ"


def encode(text: str, shift: int) -> str:
    """Закодировать текст шифром Цезаря.

    Args:
        text: Исходная строка.
        shift: Сдвиг по алфавиту. Может быть отрицательным или
            больше длины алфавита.

    Returns:
        Строка в верхнем регистре, закодированная шифром Цезаря.
    """
    result: list[str] = []

    for char in text.upper():
        if char in LATIN_ALPHABET:
            position = (LATIN_ALPHABET.index(char) + shift) % len(LATIN_ALPHABET)
            result.append(LATIN_ALPHABET[position])
        elif char in RUSSIAN_ALPHABET:
            position = (RUSSIAN_ALPHABET.index(char) + shift) % len(RUSSIAN_ALPHABET)
            result.append(RUSSIAN_ALPHABET[position])
        else:
            result.append(char)

    return "".join(result)


def decode(text: str, shift: int) -> str:
    """Декодировать текст, закодированный шифром Цезаря.

    Args:
        text: Закодированная строка.
        shift: Сдвиг, который использовался при кодировании.

    Returns:
        Расшифрованная строка в верхнем регистре.
    """
    return encode(text, -shift)


if __name__ == "__main__":
    source_text: str = input("Введите текст: ")
    shift_value: int = int(input("Введите сдвиг: "))

    encoded_text: str = encode(source_text, shift_value)
    decoded_text: str = decode(encoded_text, shift_value)

    print("Закодированный текст: ", encoded_text)
    print("Декодированный текст: ", decoded_text)
