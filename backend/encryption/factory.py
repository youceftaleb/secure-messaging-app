"""
Factory for creating encryption algorithm instances.
"""

from typing import Dict, Any, Union
from .base import EncryptionAlgorithm
from .caesar import CaesarCipher
from .vigenere import VigenereCipher
from .rsa import RSACipher
from .substitution import SubstitutionCipher
from .transposition import TranspositionCipher


class EncryptionFactory:
    """Factory for creating encryption algorithm instances."""

    # Registry of available algorithms
    _algorithms = {
        "caesar": CaesarCipher,
        "vigenere": VigenereCipher,
        "rsa": RSACipher,
        "substitution": SubstitutionCipher,
        "transposition": TranspositionCipher,
    }

    @classmethod
    def create(cls, config: Dict[str, Any]) -> Union[EncryptionAlgorithm, RSACipher]:
        """
        Create an encryption algorithm instance from configuration.

        Args:
            config: Configuration dictionary with 'type' and algorithm-specific keys

        Returns:
            Instance of the requested encryption algorithm

        Raises:
            ValueError: If algorithm type is not supported
        """
        algorithm_type = config.get("type", "").lower()

        if algorithm_type not in cls._algorithms:
            raise ValueError(f"Unsupported encryption type: {algorithm_type}")

        algorithm_class = cls._algorithms[algorithm_type]
        return algorithm_class.from_config(config)

    @classmethod
    def get_available_algorithms(cls) -> list:
        """Get list of available encryption algorithms."""
        return list(cls._algorithms.keys())

    @classmethod
    def register_algorithm(cls, name: str, algorithm_class):
        """
        Register a new encryption algorithm.

        Args:
            name: Name of the algorithm
            algorithm_class: Class implementing the algorithm
        """
        cls._algorithms[name.lower()] = algorithm_class
