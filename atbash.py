#atbash.py
from .base import Cipher
from .utils import normalize, get_start

class Atbash(Cipher):

    def __init__(self):
        super().__init__()

    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt the given plaintext using the Atbash cipher.
        """
        result = ""

        for ch in plaintext:

            ch_idx = normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            result += chr(25 - (ch_idx) + start)
        return result

    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt the given ciphertext using the Atbash cipher.
        """
        result = ""

        for ch in ciphertext:

            ch_idx = normalize(ch)
            if ch_idx is None:
                result += ch
                continue
            
            start = get_start(ch)
            result += chr(25 - (ch_idx) + start)
        return result  
