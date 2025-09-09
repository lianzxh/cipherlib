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

class MappedCipher(Cipher):
    """
    Abstract base class for ciphers that use numeric letter mapping.
    Provides helpers like get_start() and normalize() for subclasses.
    """
    @abstractmethod
    def encrypt(self, plaintext: str) -> str:
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str) -> str:
        pass

    @staticmethod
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

    @staticmethod
    def normalize(ch: str) -> Optional[int]:
        """
        Convert a letter to a 0-25 index.
        Returns None for non-alphabetic characters.
        """

        start = MappedCipher.get_start(ch)
        if start is None:
            return None
        return ord(ch) - start
