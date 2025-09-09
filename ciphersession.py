from cipherlib.caesar import Caesar

class CipherSession():
    x = Caesar(12)
    
    def close(self):
        self.x.close()