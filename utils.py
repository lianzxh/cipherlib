# utils.py
from typing import Optional
from math import gcd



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

print(gcd(3, 7))
print(7 // 3)
print (7 % 3)