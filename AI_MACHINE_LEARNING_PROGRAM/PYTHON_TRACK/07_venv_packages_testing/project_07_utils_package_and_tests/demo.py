#!/usr/bin/env python3
"""
demo.py — Quick demonstration of the utils package.

Run from the project root:
    python demo.py
"""

from utils.math_utils import (
    mean, median, mode, std_dev,
    clamp, factorial, is_prime, fibonacci_seq,
)
from utils.string_utils import (
    slugify, truncate, word_count,
    title_case, reverse_words, caesar_cipher,
)


def demo_math():
    print("=" * 50)
    print("  📐 MATH UTILS DEMO")
    print("=" * 50)

    data = [4, 8, 15, 16, 23, 42]
    print(f"\nData: {data}")
    print(f"  Mean:    {mean(data):.2f}")
    print(f"  Median:  {median(data):.2f}")
    print(f"  Mode:    {mode(data)}")
    print(f"  Std Dev: {std_dev(data):.4f}")

    print(f"\nclamp(150, 0, 100) = {clamp(150, 0, 100)}")
    print(f"factorial(10) = {factorial(10)}")
    print(f"is_prime(97) = {is_prime(97)}")
    print(f"fibonacci_seq(10) = {fibonacci_seq(10)}")


def demo_string():
    print("\n" + "=" * 50)
    print("  📝 STRING UTILS DEMO")
    print("=" * 50)

    print(f'\nslugify("Hello, World! 2024") = "{slugify("Hello, World! 2024")}"')
    
    long_text = "This is a really long string that should be truncated"
    print(f'truncate("{long_text}", 30) = "{truncate(long_text, 30)}"')
    
    sample = "the quick brown fox jumps over the lazy dog"
    print(f'\nword_count("{sample}"):')
    for word, count in sorted(word_count(sample).items(), key=lambda x: -x[1])[:5]:
        print(f"  {word}: {count}")
    
    print(f'\ntitle_case("the lord of the rings") = "{title_case("the lord of the rings")}"')
    print(f'reverse_words("hello world foo") = "{reverse_words("hello world foo")}"')
    
    secret = "Attack at dawn"
    encrypted = caesar_cipher(secret, shift=7)
    decrypted = caesar_cipher(encrypted, shift=7, decrypt=True)
    print(f'\nCaesar cipher (shift=7):')
    print(f"  Original:  {secret}")
    print(f"  Encrypted: {encrypted}")
    print(f"  Decrypted: {decrypted}")


if __name__ == "__main__":
    demo_math()
    demo_string()
    print("\n✅ All demos ran successfully!")
