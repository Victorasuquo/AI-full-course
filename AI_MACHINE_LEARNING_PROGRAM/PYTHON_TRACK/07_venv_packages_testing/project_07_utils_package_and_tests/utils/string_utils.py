"""
string_utils — Text processing and formatting helpers.

All functions are pure and well-tested.
"""

from __future__ import annotations
import re
import unicodedata


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug.

    >>> slugify("Hello, World!  How Are You?")
    'hello-world-how-are-you'
    """
    # Normalise Unicode → ASCII approximation
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode("ascii")
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text)
    return text.strip("-")


def truncate(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """Truncate text to *max_length* characters, adding *suffix* if cut.

    >>> truncate("Hello World", 8)
    'Hello...'
    """
    if max_length < len(suffix):
        raise ValueError("max_length must be >= len(suffix)")
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)].rstrip() + suffix


def word_count(text: str) -> dict[str, int]:
    """Return a dict of {word: count} (case-insensitive, alpha only).

    >>> word_count("the cat sat on the mat")
    {'the': 2, 'cat': 1, 'sat': 1, 'on': 1, 'mat': 1}
    """
    words = re.findall(r"[a-zA-Z]+", text.lower())
    counts: dict[str, int] = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1
    return counts


def title_case(text: str) -> str:
    """Convert to title case, lowering small words (a, an, the, of, …).

    >>> title_case("the lord of the rings")
    'The Lord of the Rings'
    """
    small_words = {"a", "an", "the", "of", "in", "on", "at", "to", "for",
                   "and", "but", "or", "nor", "is", "by", "with"}
    words = text.split()
    result = []
    for i, word in enumerate(words):
        if i == 0 or word.lower() not in small_words:
            result.append(word.capitalize())
        else:
            result.append(word.lower())
    return " ".join(result)


def reverse_words(text: str) -> str:
    """Reverse the order of words in a string.

    >>> reverse_words("hello world foo")
    'foo world hello'
    """
    return " ".join(text.split()[::-1])


def caesar_cipher(text: str, shift: int = 3, decrypt: bool = False) -> str:
    """Apply a Caesar cipher shift to alphabetic characters.

    >>> caesar_cipher("ABC", shift=3)
    'DEF'
    >>> caesar_cipher("DEF", shift=3, decrypt=True)
    'ABC'
    """
    if decrypt:
        shift = -shift
    result = []
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)
