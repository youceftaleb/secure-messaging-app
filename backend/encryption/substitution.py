"""
Substitution cipher implementation.
"""

from typing import Dict, Any
from .base import EncryptionAlgorithm
import random
import string


class SubstitutionCipher(EncryptionAlgorithm):
    """Substitution cipher with custom alphabet mapping."""

    def __init__(self, key: str):
        """
        Initialize Substitution cipher.

        Args:
            key: 26-letter substitution alphabet (e.g., "QWERTYUIOPASDFGHJKLZXCVBNM")
        """
        if not key or len(key) != 26:
            raise ValueError("Key must be exactly 26 letters")

        key = key.upper()
        if not key.isalpha():
            raise ValueError("Key must contain only letters")

        # Check for duplicate letters
        if len(set(key)) != 26:
            raise ValueError("Key must contain 26 unique letters")

        super().__init__(key)

    def encrypt(self, plaintext: str) -> str:
        """Encrypt text using substitution cipher."""
        result = ""
        key_upper = self.key.upper()

        for char in plaintext:
            if char.isalpha():
                # Get position in normal alphabet
                index = ord(char.upper()) - ord("A")
                # Replace with character from key alphabet
                enc_char = key_upper[index]
                # Preserve case
                result += enc_char if char.isupper() else enc_char.lower()
            else:
                result += char

        return result

    def decrypt(self, ciphertext: str) -> str:
        """Decrypt text using substitution cipher."""
        result = ""
        key_upper = self.key.upper()

        for char in ciphertext:
            if char.isalpha():
                # Find position in key alphabet
                index = key_upper.index(char.upper())
                # Replace with normal alphabet character
                base = ord("A") if char.isupper() else ord("a")
                result += chr(index + base)
            else:
                result += char

        return result

    @staticmethod
    def generate_random_key() -> str:
        """Generate a random substitution key."""
        alphabet = list(string.ascii_uppercase)
        random.shuffle(alphabet)
        return "".join(alphabet)

    def get_config(self) -> Dict[str, Any]:
        """Get configuration dictionary."""
        return {"type": "substitution", "key": self.key}

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> "SubstitutionCipher":
        """Create instance from configuration."""
        return cls(key=config["key"])
