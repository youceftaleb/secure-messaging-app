"""
RSA encryption implementation.
"""

import random
from math import gcd
from typing import Dict, Any, Tuple, Optional


class RSACipher:
    """RSA asymmetric encryption implementation."""

    def __init__(
        self, public_key: Tuple[int, int] = None, private_key: Tuple[int, int] = None
    ):
        """
        Initialize RSA cipher.

        Args:
            public_key: Tuple of (e, n) for encryption
            private_key: Tuple of (d, n) for decryption
        """
        self.public_key = public_key
        self.private_key = private_key

    @staticmethod
    def is_prime(n: int) -> bool:
        """Check if a number is prime."""
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def generate_prime(min_value: int = 200, max_value: int = 500) -> int:
        """Generate a random prime number."""
        while True:
            p = random.randint(min_value, max_value)
            if RSACipher.is_prime(p):
                return p

    @staticmethod
    def mod_inverse(e: int, phi: int) -> int:
        """Calculate modular multiplicative inverse using Extended Euclidean Algorithm."""
        old_r, r = e, phi
        old_s, s = 1, 0

        while r != 0:
            quotient = old_r // r
            old_r, r = r, old_r - quotient * r
            old_s, s = s, old_s - quotient * s

        if old_s < 0:
            old_s += phi

        return old_s

    @classmethod
    def generate_keypair(cls) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        """
        Generate RSA public and private key pair.

        Returns:
            Tuple of ((e, n), (d, n)) - public and private keys
        """
        p = cls.generate_prime()
        q = cls.generate_prime()
        n = p * q
        phi = (p - 1) * (q - 1)

        # Choose e
        e = 3
        while gcd(e, phi) != 1:
            e += 2

        # Calculate d
        d = cls.mod_inverse(e, phi)

        return (e, n), (d, n)

    def encrypt(
        self, message: str, public_key: Optional[Tuple[int, int]] = None
    ) -> str:
        """
        Encrypt a message using RSA.

        Args:
            message: The plaintext message
            public_key: Optional public key override

        Returns:
            Hex-encoded encrypted message
        """
        e, n = public_key or self.public_key

        if not e or not n:
            raise ValueError("Public key not set")

        message_bytes = message.encode("utf-8")
        encrypted_blocks = []

        for byte in message_bytes:
            if byte >= n:
                raise ValueError(f"Byte {byte} too large for n={n}")
            c = pow(byte, e, n)
            encrypted_blocks.append(hex(c)[2:])

        return " ".join(encrypted_blocks)

    def decrypt(
        self, cipher_text: str, private_key: Optional[Tuple[int, int]] = None
    ) -> Optional[str]:
        """
        Decrypt a message using RSA.

        Args:
            cipher_text: The hex-encoded encrypted message
            private_key: Optional private key override

        Returns:
            Decrypted plaintext or None if decryption fails
        """
        d, n = private_key or self.private_key

        if not d or not n:
            raise ValueError("Private key not set")

        cipher_blocks = cipher_text.split()
        decrypted_bytes = []

        try:
            for block in cipher_blocks:
                c = int(block, 16)
                m = pow(c, d, n)

                if m < 0 or m > 255:
                    return None

                decrypted_bytes.append(m)

            return bytes(decrypted_bytes).decode("utf-8")
        except Exception:
            return None

    def get_config(self) -> Dict[str, Any]:
        """Get configuration dictionary."""
        return {
            "type": "rsa",
            "public_key": self.public_key,
            "private_key": self.private_key,
        }

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> "RSACipher":
        """Create instance from configuration."""
        return cls(
            public_key=config.get("public_key"), private_key=config.get("private_key")
        )
