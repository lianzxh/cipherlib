#toolbox.py

"""
toolbox.py — Simplified functional API for cipherlib.

Provides one-off functions for encryption, decryption, and key analysis
without requiring object-oriented usage. Users can quickly call functions
for Caesar, Atbash, Vigenere, Beufort, etc. ciphers.
"""

from .caesar import Caesar
from .atbash import Atbash
from .vigenere import Vigenere
from .beufort import Beufort

# =====================
# CAESAR
# =====================
def caesar_encrypt(plaintext: str, key: int) -> str:
    """
    Encrypt text using a Caesar cipher, shifting letters by a fixed key.
    """
    return Caesar(key).encrypt(plaintext)

def caesar_decrypt(ciphertext: str, key: int) -> str:
    """
    Decrypt text previously encrypted with a Caesar cipher using the key.
    """
    return Caesar(key).decrypt(ciphertext)

def caesar_findkey(plaintext: str, ciphertext: str) -> int:
    """
    Determine the shift key used to encrypt plaintext with a Caesar cipher.
    """
    return Caesar.findkey(plaintext, ciphertext)

# =====================
# ATBASH
# =====================
def atbash_encrypt(plaintext: str) -> str:
    """
    Encrypt text using an Atbash cipher, which reverses the alphabet.
    """
    return Atbash().encrypt(plaintext)

def atbash_decrypt(ciphertext: str) -> str:
    """
    Decrypt text previously encrypted with an Atbash cipher.
    """
    return Atbash().decrypt(ciphertext)

# =====================
# VIGENERE
# =====================
def vigenere_encrypt(plaintext: str, key: str) -> str:
    """
    "Encrypt text using a Vigenere cipher, using a repeating key."
    """
    return Vigenere(key).encrypt(plaintext)

def vigenere_decrypt(ciphertext: str, key: str) -> str:
    """
    "Decrypt text previously encrypted with a Vigenere cipher using the key.
    """
    return Vigenere(key).decrypt(ciphertext)

# =====================
# BEUFORT
# =====================
def beufort_encrypt(plaintext: str, key: str) -> str:
    """
    Encrypt text using a Beufort cipher, a polyalphabetic substitution cipher.
    """
    return Beufort(key).encrypt(plaintext)

def beufort_decrypt(ciphertext: str, key: str) -> str:
    """
    Decrypt text previously encrypted with a Beufort cipher using the key.
    """
    return Beufort(key).decrypt(ciphertext)
