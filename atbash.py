#atbash.py
from .base import MappedCipher

class Atbash(MappedCipher):

    def __init__(self):
        super().__init__()

    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt the given plaintext using the Atbash cipher.
        """
        result = ""

        for ch in plaintext:

            ch_idx = self.normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
            result += chr(25 - (ch_idx) + start)
        return result

    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt the given ciphertext using the Atbash cipher.
        """
        result = ""

        for ch in ciphertext:

            ch_idx = self.normalize(ch)
            if ch_idx is None:
                result += ch
                continue
            
            start = self.get_start(ch)
            result += chr(25 - (ch_idx) + start)
        return result  

def atbash_encrypt(plaintext: str) -> str:
    """
    Functional Atbash encryption method.
    """
    return Atbash().encrypt(plaintext)

def atbash_decrypt(ciphertext: str) -> str:
    """
    Functional Atbash decryption method.
    """
    return Atbash().decrypt(ciphertext)