from .base import Cipher
from .utils import normalize, get_start


class Caesar(Cipher):
    """
    Caesar Cipher: shift letters by a fixed amount.
    """

    def __init__(self, key: int):
        self.key = key

    def encrypt(self, plaintext):
        """
        Encrypt the given plaintext using the stored shift.
        """
        result = ""

        for ch in plaintext:
            ch_idx = normalize(ch)

            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            result += chr((ch_idx + self.key) % 26 + start)

        return result

    def decrypt(self, ciphertext):
        """
        Decrypt the given ciphertext using the stored shift.
        """
        result = ""

        for ch in ciphertext:
            ch_idx = normalize(ch)
            
            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            result += chr((ch_idx - self.key) % 26 + start)

        return result

    @staticmethod
    def findkey(plaintext: str, ciphertext: str) -> int:
        key = None
        for p, c in zip(plaintext, ciphertext):
            if p.isalpha() and c.isalpha():
                shift = (ord(c.upper()) - ord(p.upper())) % 26

                if key is None:
                    key = shift
                elif shift != key:
                    raise ValueError(f"Inconsistent shift found")  
        if key is None:
            raise ValueError("No alphabetic characters to analyze")
        
        return key

