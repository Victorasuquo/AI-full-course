"""
Unit tests for utils.string_utils

Run:  python -m pytest tests/ -v
"""

import unittest
from utils.string_utils import (
    slugify, truncate, word_count,
    title_case, reverse_words, caesar_cipher,
)


class TestSlugify(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_special_chars(self):
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_multiple_spaces(self):
        self.assertEqual(slugify("  lots   of   spaces  "), "lots-of-spaces")

    def test_already_slug(self):
        self.assertEqual(slugify("already-a-slug"), "already-a-slug")

    def test_empty(self):
        self.assertEqual(slugify(""), "")

    def test_unicode(self):
        result = slugify("Héllo Wörld")
        self.assertIsInstance(result, str)
        self.assertNotIn(" ", result)


class TestTruncate(unittest.TestCase):
    def test_short_enough(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_truncated(self):
        self.assertEqual(truncate("Hello World", 8), "Hello...")

    def test_exact_length(self):
        self.assertEqual(truncate("Hi", 2), "Hi")

    def test_custom_suffix(self):
        self.assertEqual(truncate("Hello World", 9, suffix="~"), "Hello Wo~")

    def test_suffix_too_long_raises(self):
        with self.assertRaises(ValueError):
            truncate("Hello", 2, suffix="...")


class TestWordCount(unittest.TestCase):
    def test_simple(self):
        result = word_count("the cat sat on the mat")
        self.assertEqual(result["the"], 2)
        self.assertEqual(result["cat"], 1)

    def test_case_insensitive(self):
        result = word_count("Hello hello HELLO")
        self.assertEqual(result["hello"], 3)

    def test_ignores_punctuation(self):
        result = word_count("hello, world! hello.")
        self.assertEqual(result["hello"], 2)
        self.assertEqual(result["world"], 1)

    def test_empty(self):
        self.assertEqual(word_count(""), {})


class TestTitleCase(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(title_case("the lord of the rings"),
                         "The Lord of the Rings")

    def test_first_word_always_capitalized(self):
        self.assertEqual(title_case("a tale of two cities"),
                         "A Tale of Two Cities")

    def test_single_word(self):
        self.assertEqual(title_case("hello"), "Hello")

    def test_all_caps(self):
        result = title_case("THE QUICK BROWN FOX")
        self.assertTrue(result[0].isupper())


class TestReverseWords(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(reverse_words("hello world foo"), "foo world hello")

    def test_single_word(self):
        self.assertEqual(reverse_words("hello"), "hello")

    def test_empty(self):
        self.assertEqual(reverse_words(""), "")


class TestCaesarCipher(unittest.TestCase):
    def test_encrypt(self):
        self.assertEqual(caesar_cipher("ABC", shift=3), "DEF")

    def test_decrypt(self):
        self.assertEqual(caesar_cipher("DEF", shift=3, decrypt=True), "ABC")

    def test_wrap_around(self):
        self.assertEqual(caesar_cipher("XYZ", shift=3), "ABC")

    def test_preserves_case(self):
        result = caesar_cipher("Hello", shift=1)
        self.assertTrue(result[0].isupper())
        self.assertTrue(result[1].islower())

    def test_non_alpha_unchanged(self):
        self.assertEqual(caesar_cipher("Hi, World!", shift=1), "Ij, Xpsme!")

    def test_roundtrip(self):
        original = "The quick brown fox"
        encrypted = caesar_cipher(original, shift=13)
        decrypted = caesar_cipher(encrypted, shift=13, decrypt=True)
        self.assertEqual(decrypted, original)


if __name__ == "__main__":
    unittest.main(verbosity=2)
