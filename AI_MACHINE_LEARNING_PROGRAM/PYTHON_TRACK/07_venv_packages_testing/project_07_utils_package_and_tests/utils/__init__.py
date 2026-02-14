"""
utils — A reusable utility package for string and math operations.

Modules:
    math_utils   : Statistical and numeric helpers
    string_utils : Text processing and formatting
"""

from utils.math_utils import (
    mean, median, mode, std_dev, clamp, factorial, is_prime, fibonacci_seq
)
from utils.string_utils import (
    slugify, truncate, word_count, title_case, reverse_words, caesar_cipher
)

__version__ = "0.1.0"
__author__ = "Student"

__all__ = [
    # math
    "mean", "median", "mode", "std_dev",
    "clamp", "factorial", "is_prime", "fibonacci_seq",
    # string
    "slugify", "truncate", "word_count",
    "title_case", "reverse_words", "caesar_cipher",
]
