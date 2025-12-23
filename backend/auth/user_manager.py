"""
User authentication and management.
"""

import hashlib
import json
from typing import Optional, Dict
from pathlib import Path
from ..config import USER_DB_FILE, PASSWORD_MIN_LENGTH


class UserManager:
    """Manages user registration, login, and authentication."""

    def __init__(self, db_file: Path = USER_DB_FILE):
        """Initialize user manager with database file."""
        self.db_file = db_file
        self._ensure_db_exists()

    def _ensure_db_exists(self):
        """Create database file if it doesn't exist."""
        if not self.db_file.exists():
            self._save_db({})

    def _load_db(self) -> Dict:
        """Load user database from file."""
        try:
            with open(self.db_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return {}

    def _save_db(self, db: Dict):
        """Save user database to file."""
        with open(self.db_file, "w", encoding="utf-8") as f:
            json.dump(db, f, indent=4, ensure_ascii=False)

    @staticmethod
    def hash_password(password: str) -> str:
        """Hash a password using SHA-256."""
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def user_exists(self, username: str) -> bool:
        """Check if a user exists."""
        db = self._load_db()
        return username in db

    def register(
        self,
        username: str,
        password: str = None,
        email: str = None,
        face_only: bool = False,
    ) -> Dict:
        """
        Register a new user.

        Args:
            username: Username
            password: Plain text password (optional if face_only=True)
            email: User email (optional)
            face_only: If True, register without password (face authentication only)

        Returns:
            Dictionary with status and message
        """
        # Validation
        if not username:
            return {"success": False, "message": "Username is required"}

        if not face_only and not password:
            return {
                "success": False,
                "message": "Password is required (or use face-only registration)",
            }

        if password and len(password) < PASSWORD_MIN_LENGTH:
            return {
                "success": False,
                "message": f"Password must be at least {PASSWORD_MIN_LENGTH} characters",
            }

        # Check if user already exists
        if self.user_exists(username):
            return {"success": False, "message": "Username already exists"}

        # Create user
        db = self._load_db()
        user_data = {"face_only": face_only}

        # Add password hash if provided
        if password:
            user_data["password_hash"] = self.hash_password(password)

        # Add email if provided
        if email:
            user_data["email"] = email

        db[username] = user_data
        self._save_db(db)

        return {"success": True, "message": "User registered successfully"}

    def login(self, username: str, password: str = None) -> Dict:
        """
        Authenticate a user with password.

        Args:
            username: Username
            password: Plain text password (optional for face-only accounts)

        Returns:
            Dictionary with status, message, and user data if successful
        """
        if not username:
            return {"success": False, "message": "Username required"}

        db = self._load_db()

        if username not in db:
            return {"success": False, "message": "User not found"}

        user_data = db[username]

        # Check if this is a face-only account
        if user_data.get("face_only", False):
            # Face-only account - password login not allowed
            return {
                "success": False,
                "message": "This account uses face authentication only. Please use face login.",
                "face_only": True,
            }

        # Regular password login
        if not password:
            return {"success": False, "message": "Password required"}

        password_hash = self.hash_password(password)

        if password_hash == user_data.get("password_hash"):
            return {
                "success": True,
                "message": "Login successful",
                "user": {
                    "username": username,
                    "email": user_data.get("email", ""),
                    "face_only": False,
                },
            }
        else:
            return {"success": False, "message": "Incorrect password"}

    def is_face_only_account(self, username: str) -> bool:
        """Check if account is face-only (no password)."""
        db = self._load_db()
        return db.get(username, {}).get("face_only", False)

    def reset_password(
        self, username: str, new_password: str, email: str = None
    ) -> Dict:
        """
        Reset user password.

        Args:
            username: Username
            new_password: New password
            email: Email for verification (optional)

        Returns:
            Dictionary with status and message
        """
        if not self.user_exists(username):
            return {"success": False, "message": "User not found"}

        if len(new_password) < PASSWORD_MIN_LENGTH:
            return {
                "success": False,
                "message": f"Password must be at least {PASSWORD_MIN_LENGTH} characters",
            }

        db = self._load_db()

        # If email provided, verify it matches
        if email and db[username].get("email") != email:
            return {"success": False, "message": "Email does not match"}

        # Update password
        db[username]["password_hash"] = self.hash_password(new_password)
        self._save_db(db)

        return {"success": True, "message": "Password reset successfully"}

    def get_user_email(self, username: str) -> Optional[str]:
        """Get user's email address."""
        db = self._load_db()
        return db.get(username, {}).get("email")
