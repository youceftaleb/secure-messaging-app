"""
Transposition cipher implementation (Columnar transposition).
"""

from typing import Dict, Any
from .base import EncryptionAlgorithm


class TranspositionCipher(EncryptionAlgorithm):
    """Columnar transposition cipher."""

    def __init__(self, key: int):
        """
        Initialize Transposition cipher.

        Args:
            key: Number of columns (2-20)
        """
        if not isinstance(key, int) or key < 2 or key > 20:
            raise ValueError("Key must be an integer between 2 and 20")

        super().__init__(key)

    def encrypt(self, plaintext: str) -> str:
        """Encrypt text using columnar transposition."""
        # Add end marker
        text = plaintext + "|END|"

        # Create columns
        ciphertext = [""] * self.key

        # Fill columns
        for i, char in enumerate(text):
            ciphertext[i % self.key] += char

        # Join columns
        return "".join(ciphertext)

    def decrypt(self, ciphertext: str) -> str:
        """Decrypt text using columnar transposition."""
        if not ciphertext:
            return ""

        n = len(ciphertext)
        num_full_cols = n % self.key
        num_rows = n // self.key + (1 if num_full_cols else 0)

        # Split into columns
        cols = []
        start = 0
        for i in range(self.key):
            # Columns before num_full_cols have one extra character
            col_len = num_rows if i < num_full_cols else num_rows - 1
            if start + col_len > len(ciphertext):
                col_len = len(ciphertext) - start
            cols.append(ciphertext[start : start + col_len])
            start += col_len

        # Read row by row
        plaintext = ""
        for i in range(num_rows):
            for col in cols:
                if i < len(col):
                    plaintext += col[i]

        # Remove end marker
        if "|END|" in plaintext:
            plaintext = plaintext.split("|END|")[0]

        return plaintext

    def get_config(self) -> Dict[str, Any]:
        """Get configuration dictionary."""
        return {"type": "transposition", "key": self.key}

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> "TranspositionCipher":
        """Create instance from configuration."""
        return cls(key=config["key"])
