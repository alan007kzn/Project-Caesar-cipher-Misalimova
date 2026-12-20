"""Тесты для программы «Шифр Цезаря»."""

import unittest

from caesar_cipher import decode, encode


class TestCaesarCipher(unittest.TestCase):
    def test_encode_converts_to_uppercase_and_shifts(self) -> None:
        self.assertEqual(encode("Hello, World!", 3), "KHOOR, ZRUOG!")

    def test_decode_returns_original_text(self) -> None:
        self.assertEqual(decode("KHOOR, ZRUOG!", 3), "HELLO, WORLD!")

    def test_z_wraps_to_a(self) -> None:
        self.assertEqual(encode("XYZ", 3), "ABC")
        self.assertEqual(decode("ABC", 3), "XYZ")

    def test_lowercase_is_converted_to_uppercase(self) -> None:
        self.assertEqual(encode("mixed Case 123", 0), "MIXED CASE 123")

    def test_non_letters_are_not_changed(self) -> None:
        self.assertEqual(encode("abc-123! xyz", 2), "CDE-123! ZAB")

    def test_zero_shift(self) -> None:
        self.assertEqual(encode("Test", 0), "TEST")
        self.assertEqual(decode("TEST", 0), "TEST")

    def test_negative_shift(self) -> None:
        self.assertEqual(encode("DEF", -3), "ABC")
        self.assertEqual(decode("ABC", -3), "DEF")

    def test_large_shift(self) -> None:
        self.assertEqual(encode("ABC", 29), "DEF")
        self.assertEqual(decode("DEF", 29), "ABC")

    def test_russian_alphabet(self) -> None:
        self.assertEqual(encode("Яблоко", 1), "АВМПЛП")
        self.assertEqual(decode("АВМПЛП", 1), "ЯБЛОКО")

    def test_round_trip(self) -> None:
        text = "Привет, World! 2026"
        for shift in (-30, -1, 0, 1, 5, 26, 100):
            with self.subTest(shift=shift):
                self.assertEqual(decode(encode(text, shift), shift), text.upper())


if __name__ == "__main__":
    unittest.main()
