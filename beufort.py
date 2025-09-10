from .base import MappedCipher

class Beufort(MappedCipher):
    """
    Beaufort Cipher: a polyalphabetic cipher similar to Vigenere, 
    but encryption and decryption are reversed using the keyword.
    """
    def __init__(self):
        super().__init__()

    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt the given plaintext using the stored keyword following Beaufort rules.
        """
        result = ""
        keylen = len(self.key)
        key_idx = 0

        for ch in plaintext:

            ch_idx = self.normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
            shift = self.normalize(self.key[key_idx])

            result += chr((ch_idx + shift) % 26 + start)
            key_idx = (key_idx + 1) % keylen

        return result
    
    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt the given ciphertext using the stored keyword following Beaufort rules.
        """
        result = ""
        keylen = len(self.key)
        key_idx = 0

        for ch in ciphertext:

            ch_idx = self.normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
            shift = self.normalize(self.key[key_idx])

            result += chr((ch_idx - shift) % 26 + start)
            key_idx = (key_idx + 1) % keylen

        return result
