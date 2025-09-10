from .base import MappedCipher

class Caesar(MappedCipher):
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
            ch_idx = self.normalize(ch)

            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
            result += chr((ch_idx + self.key) % 26 + start)

        return result

    def decrypt(self, ciphertext):
        """
        Decrypt the given ciphertext using the stored shift.
        """
        result = ""

        for ch in ciphertext:
            ch_idx = self.normalize(ch)
            
            if ch_idx is None:
                result += ch
                continue

            start = self.get_start(ch)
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
    
    def close(self):
        self.key = None

def caesar_encrypt(plaintext: str, key: int) -> str:
    """
    Quick one-off Caesar encryption.
    """
    return Caesar(key).encrypt(plaintext)

def caesar_decrypt(ciphertext: str, key: int) -> str:
    """
    Quick one-off Caesar decryption.
    """
    return Caesar(key).decrypt(ciphertext)

def caesar_findkey(plaintext: str, ciphertext: str) -> int:
    """
    Determine the shift key used to encrypt the plaintext to ciphertext.
    Raises ValueError if shifts are inconsistent or no alphabetic characters are found.
    """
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
