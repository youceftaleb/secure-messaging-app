"""
Abstract base class for encryption algorithms.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict


class EncryptionAlgorithm(ABC):
    """Base class for all encryption algorithms."""

    def __init__(self, key: Any):
        """
        Initialize the encryption algorithm with a key.

        Args:
            key: The encryption key (type depends on algorithm)
        """
        self.key = key

    @abstractmethod
    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt the plaintext.

        Args:
            plaintext: The text to encrypt

        Returns:
            The encrypted ciphertext
        """
        pass

    @abstractmethod
    def decrypt(self, ciphertext: str) -> str:
        """
        Decrypt the ciphertext.

        Args:
            ciphertext: The text to decrypt

        Returns:
            The decrypted plaintext
        """
        pass

    @abstractmethod
    def get_config(self) -> Dict[str, Any]:
        """
        Get the configuration for this encryption instance.

        Returns:
            Dictionary with algorithm name and key information
        """
        pass

    @classmethod
    @abstractmethod
    def from_config(cls, config: Dict[str, Any]) -> "EncryptionAlgorithm":
        """
        Create an instance from a configuration dictionary.

        Args:
            config: Configuration dictionary

        Returns:
            Instance of the encryption algorithm
        """
        pass
