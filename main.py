from caesar import Caesar, caesar_encrypt, caesar_decrypt, caesar_findkey
from atbash import Atbash, atbash_decrypt, atbash_encrypt
from affine import Affine
from cipherlib import ciphersession
from vigenere import Vigenere, vigenere_encrypt, vigenere_decrypt
from ciphersession import CipherSession

def test_caesar():

    print("\n|=== Testing Caesar Cipher Algorithms ===|\n")

    # OOP IMPLEMENTATION
    shift = 5
    c = Caesar(shift)
    plaintext = "Hello World"
    ciphertext = c.encrypt(plaintext)
    decrypted = c.decrypt(ciphertext)

    print("OOP Caesar Cipher:")
    print(f"   Shift: {shift}")
    print(f"   Plaintext:  {plaintext}")
    print(f"   Ciphertext: {ciphertext}")
    print(f"   Decrypted:  {decrypted}\n")

    # FUNCTIONAL METHODS
    shift2 = 3

    plaintext2 = "Python Rocks!"
    ciphertext2 = caesar_encrypt(plaintext2, shift2)
    decrypted2 = caesar_decrypt(ciphertext2, shift2)

    print("Functional Helper Caesar Cipher:")
    print(f"   Shift: {shift2}")
    print(f"   Plaintext:  {plaintext2}")
    print(f"   Ciphertext: {ciphertext2}")
    print(f"   Decrypted:  {decrypted2}\n")

    print("|================  END  ================|\n")

def test_atbash():
    print("\n|=== Testing Atbash Cipher Algorithms ===|\n")

    a = Atbash()
    plaintext = "Hello World"
    ciphertext = a.encrypt(plaintext)
    decrypted = a.decrypt(ciphertext)

    print("OOP Atbash Cipher:")
    print(f"   Plaintext:  {plaintext}")
    print(f"   Ciphertext: {ciphertext}")
    print(f"   Decrypted: {decrypted}\n")


    plaintext2 = "Python Rocks!"
    ciphertext2 = atbash_encrypt(plaintext2)
    decrypted2 = atbash_decrypt(ciphertext2)  

    print("Functional Helper Atbash Cipher:")
    print(f"   Plaintext:  {plaintext2}")
    print(f"   Ciphertext: {ciphertext2}")
    print(f"   Decrypted:  {decrypted2}\n")

    print("|================  END  ================|\n")

def test_affine():
    print("\n|=== Testing Affine Cipher Algorithms ===|\n")

    af = Affine(5, 8)
    plaintext = "Hello World"
    ciphertext = af.encrypt(plaintext)
    #decrypted = af.decrypt(ciphertext)
    print(f"Plaintext:  {plaintext}")
    print(f"Ciphertext: {ciphertext}")
    #print(f"Decrypted: {decrypted}\n")


    # plaintext2 = "Python Rocks!"
    # ciphertext2 = affine_encrypt(plaintext2)
    # decrypted2 = affine_decrypt(ciphertext2)  

    # print("Functional Helper Affine Cipher:")
    # print(f"Plaintext:  {plaintext2}")
    # print(f"Ciphertext: {ciphertext2}")
    # print(f"Decrypted:  {decrypted2}\n")

    print("|================  END  ================|\n")

def test_vigenere():
    print("\n|=== Testing Vigenere Cipher Algorithms ===|\n")

    # OOP IMPLEMENTATION
    key = "KEY"
    v = Vigenere(key)
    plaintext = "Hello World"
    ciphertext = v.encrypt(plaintext)
    decrypted = v.decrypt(ciphertext)

    print("OOP Vinegere Cipher:")
    print(f"   Shift: {key}")
    print(f"   Plaintext:  {plaintext}")
    print(f"   Ciphertext: {ciphertext}")
    print(f"   Decrypted:  {decrypted}\n")

    #FUNCTIONAL METHODS
    key2 = "KEY"

    plaintext2 = "Python Rocks!"
    ciphertext2 = vigenere_encrypt(plaintext2, key2)
    decrypted2 = vigenere_decrypt(ciphertext2, key2)

    print("Functional Helper Vigenere Cipher:")
    print(f"   Shift: {key2}")
    print(f"   Plaintext:  {plaintext2}")
    print(f"   Ciphertext: {ciphertext2}")
    print(f"   Decrypted:  {decrypted2}\n")

    print("|================  END  ================|\n")

if __name__ == "__main__":
    #test_caesar()
    #test_atbash()
    #test_affine()
    test_vigenere()


abc = CipherSession()
