"""
Caesar cipher implementation with auto-detection support.
"""

from typing import Dict, Any, Tuple
from .base import EncryptionAlgorithm
from ..utils.constants import ARABIC_ALPHABET


class CaesarCipher(EncryptionAlgorithm):
    """Caesar cipher with support for Latin and Arabic alphabets."""

    def __init__(self, key: int, auto_detect: bool = False):
        """
        Initialize Caesar cipher.

        Args:
            key: Shift amount (0-25 for Latin, 0-27 for Arabic)
            auto_detect: Whether to use auto-detection mode
        """
        super().__init__(key)
        self.auto_detect = auto_detect

    def encrypt(self, plaintext: str) -> str:
        """Encrypt text using Caesar cipher."""
        if self._is_arabic(plaintext):
            return self._encrypt_arabic(plaintext)
        return self._encrypt_latin(plaintext)

    def decrypt(self, ciphertext: str) -> str:
        """Decrypt text using Caesar cipher."""
        if self._is_arabic(ciphertext):
            return self._decrypt_arabic(ciphertext)
        return self._decrypt_latin(ciphertext)

    def _encrypt_latin(self, text: str) -> str:
        """Encrypt Latin alphabet text."""
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                result += chr((ord(ch) - base + self.key) % 26 + base)
            else:
                result += ch
        return result

    def _decrypt_latin(self, text: str) -> str:
        """Decrypt Latin alphabet text."""
        result = ""
        for ch in text:
            if ch.isalpha():
                base = ord("A") if ch.isupper() else ord("a")
                result += chr((ord(ch) - base - self.key + 26) % 26 + base)
            else:
                result += ch
        return result

    def _encrypt_arabic(self, text: str) -> str:
        """Encrypt Arabic alphabet text."""
        result = ""
        for ch in text:
            if ch in ARABIC_ALPHABET:
                index = ARABIC_ALPHABET.index(ch)
                new_index = (index + self.key) % len(ARABIC_ALPHABET)
                result += ARABIC_ALPHABET[new_index]
            else:
                result += ch
        return result

    def _decrypt_arabic(self, text: str) -> str:
        """Decrypt Arabic alphabet text."""
        result = ""
        for ch in text:
            if ch in ARABIC_ALPHABET:
                index = ARABIC_ALPHABET.index(ch)
                new_index = (index - self.key) % len(ARABIC_ALPHABET)
                result += ARABIC_ALPHABET[new_index]
            else:
                result += ch
        return result

    def _is_arabic(self, text: str) -> bool:
        """Check if text is predominantly Arabic."""
        arabic_chars = sum(1 for ch in text if ch in ARABIC_ALPHABET)
        latin_chars = sum(
            1 for ch in text if ch.isalpha() and ch not in ARABIC_ALPHABET
        )
        return arabic_chars > latin_chars

    def get_config(self) -> Dict[str, Any]:
        """Get configuration dictionary."""
        return {"type": "caesar", "key": self.key, "auto_detect": self.auto_detect}

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> "CaesarCipher":
        """Create instance from configuration."""
        return cls(
            key=config.get("key", 3), auto_detect=config.get("auto_detect", False)
        )
