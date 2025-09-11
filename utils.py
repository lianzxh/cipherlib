# utils.py
from typing import Optional
from math import gcd

def get_start(ch: str) -> Optional[int]:
    """
    Returns the ASCII code for the start of the alphabet corresponding to `ch`'s case:
    - 'A' for uppercase letters
    - 'a' for lowercase letters

    Returns None if `ch` is not a letter.
    """

    if not ch.isalpha():
        return None
    return ord('A') if ch.isupper() else ord('a')


def normalize(ch: str) -> Optional[int]:
    """
    Convert a letter to a 0-25 index.
    Returns None for non-alphabetic characters.
    """

    start = get_start(ch)
    if start is None:
        return None
    return ord(ch) - start


def mod_inverse(a: int, m: int) -> int:
    """
    Compute the modular inverse of a modulo m using the Extended Euclidean Algorithm.
    Returns the positive modular inverse if it exists.
    Raises ValueError if a and m are not coprime (inverse does not exist).
    """

    """
    Returns (g, p, q) such that:
    g = gcd(a, m)
    and a*p + m*q = g
    """

    if a == 0:
        print("0 Remainder")
    
    return

