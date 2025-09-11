from .base import Cipher
from .utils import normalize, get_start

class Beufort(Cipher):
    """
    Beaufort Cipher: a polyalphabetic cipher similar to Vigenere, 
    but encryption and decryption are reversed using the keyword.
    """
    def __init__(self, key: str):
        if not key.isalpha():
            raise ValueError("Key must contain only letters")
        self.key = key

    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt the given plaintext using the stored keyword following Beaufort rules.
        """
        result = ""
        keylen = len(self.key)
        key_idx = len(self.key) - 1

        for ch in plaintext:

            ch_idx = normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            shift = normalize(self.key[key_idx])

            result += chr((shift - ch_idx) % 26 + start)
            key_idx = (key_idx - 1) % keylen

        return result
    
    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt the given ciphertext using the stored keyword following Beaufort rules.
        """
        result = ""
        keylen = len(self.key)
        key_idx = len(self.key) - 1

        for ch in ciphertext:

            ch_idx = normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            shift = normalize(self.key[key_idx])

            result += chr((shift + ch_idx) % 26 + start)
            key_idx = (key_idx - 1) % keylen

        return result
