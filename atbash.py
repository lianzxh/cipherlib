#atbash.py
from .base import SymmetricCipher
from .utils import normalize, get_start

class Atbash(SymmetricCipher):

    def __init__(self):
        super().__init__()

    def transform(self, text: str) -> str:
        """
        Apply the Atbash transformation to the input text.
        """
        result = ""

        for ch in text:
            ch_idx = normalize(ch)
            if ch_idx is None:
                result += ch
                continue

            start = get_start(ch)
            result += chr((25 - ch_idx) + start)

        return result