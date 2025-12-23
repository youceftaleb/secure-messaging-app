"""
Vigenère cipher implementation.
"""

from typing import Dict, Any
from .base import EncryptionAlgorithm


class VigenereCipher(EncryptionAlgorithm):
    """Vigenère cipher with keyword-based encryption."""

    def __init__(self, key: str):
        """
        Initialize Vigenère cipher.

        Args:
            key: The keyword to use for encryption
        """
        if not key or not key.isalpha():
            raise ValueError("Key must be a non-empty alphabetic string")
        super().__init__(key.upper())

    def encrypt(self, plaintext: str) -> str:
        """Encrypt text using Vigenère cipher."""
        result = ""
        key_index = 0

        for char in plaintext:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                k = ord(self.key[key_index % len(self.key)]) - ord("A")
                result += chr((ord(char) - base + k) % 26 + base)
                key_index += 1
            else:
                result += char

        return result

    def decrypt(self, ciphertext: str) -> str:
        """Decrypt text using Vigenère cipher."""
        result = ""
        key_index = 0

        for char in ciphertext:
            if char.isalpha():
                base = ord("A") if char.isupper() else ord("a")
                k = ord(self.key[key_index % len(self.key)]) - ord("A")
                result += chr((ord(char) - base - k + 26) % 26 + base)
                key_index += 1
            else:
                result += char

        return result

    def get_config(self) -> Dict[str, Any]:
        """Get configuration dictionary."""
        return {"type": "vigenere", "key": self.key}

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> "VigenereCipher":
        """Create instance from configuration."""
        return cls(key=config["key"])
