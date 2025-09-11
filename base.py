# abstract base class

from abc import ABC, abstractmethod
from typing import Optional

class Cipher(ABC):
    """
    Base class for ciphers
    """

    @abstractmethod
    def encrypt(self, plaintext: str) -> str:
        """
        Abstract method to encrypt plaintext input
        """
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str) -> str:
        """
        Abstract method to decrypt given ciphertext
        """
        pass

class SymmetricCipher(Cipher):
    """
    Base class for ciphers where encryption and decryption are identical.
    Subclasses just implement single formula `transform()`.
    """

    @abstractmethod
    def transform(self, text: str) -> str:
        """
        Apply the single transformation (used for both encrypt/decrypt).
        """
        pass

    def encrypt(self, plaintext: str, key: Optional[str]= None) -> str:
        return self.transform(plaintext)

    def decrypt(self, ciphertext: str, key: Optional[str] = None) -> str:
        return self.transform(ciphertext)