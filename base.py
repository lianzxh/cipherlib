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