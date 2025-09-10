from .base import MappedCipher
from math import gcd

class Affine(MappedCipher):
    """
    Affine: Use modular arithmetic with both multiplication and addition for substitution.
    """
    def __init__(self, a: int, b: int):

        #ensures key a is coprime with 26 to guarantee decryption
        if gcd(a, 26) != 1:
            raise ValueError("a must be coprime with 26")
    
        self.a = a
        self.b = b % 26
        self.a_inv = mod_inverse(a, 26)

    def encrypt(self, plaintext: str) -> str:
        result = ""
        for ch in plaintext:
            
            ch_idx = self.normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
            new_idx = (self.a * ch_idx + self.b) % 26 
            result += chr(new_idx + start)

        return result

    def decrypt(self, ciphertext):
        raise NotImplementedError
