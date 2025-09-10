#cipherlib/manager.py

from typing import List, Union

from .caesar import Caesar
#from .affine import Affine
from .atbash import Atbash
from .vigenere import Vigenere
from .beufort import Beufort

#type union for all ciphers
CipherType = Union[Caesar, Atbash, Vigenere, Beufort]

class CipherManager():
    """
    Unified API for accessing different cipher algorithms and their classes.
        - Each manager tracks its own set of cipher objects.
        - Multiple instances of the same cipher can be created with different parameters.
        - Factory methods provide type hints and show constructor parameters on hover.
        - Lightweight: only stores references to created ciphers.
    """

    #private list of ciphers created by manager
    _ciphers = List[CipherType]

    #object attributes that reference each cipher class
    def __init__(self) -> None:
        self._ciphers = []

    #methods for creating cipher instances
    def caesar(self, key: int) -> Caesar:
        """Create a Caesar cipher instance."""
        cipher = Caesar(key)
        self._ciphers.append(cipher)
        return cipher

    def atbash(self) -> Atbash:
        """Create an Atbash cipher instance."""
        cipher = Atbash()
        self._ciphers.append(cipher)
        return cipher

    def vigenere(self, key: str) -> Vigenere:
        """Create a Vigenere cipher instance."""
        cipher = Vigenere(key)
        self._ciphers.append(cipher)
        return cipher

    def beufort(self, key: str) -> Beufort:
        """Create a Beufort cipher instance."""
        cipher = Beufort(key)
        self._ciphers.append(cipher)
        return cipher
    
    # Optional helpers
    def list_all(self) -> List[CipherType]:
        """
        Return all ciphers created by this manager.
        """
        return self._ciphers

    def close_all(self) -> None:
        """
        Call `close()` on all ciphers that support it, and clear the list.
        """
        for cipher in self._ciphers:
            if hasattr(cipher, "close"):
                cipher.close()
        self._ciphers.clear()
