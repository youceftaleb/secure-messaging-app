"""
Configuration settings for the Secure Chat application.
"""

import os
from pathlib import Path

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
FACES_DIR = DATA_DIR / "faces"

# Ensure directories exist
DATA_DIR.mkdir(exist_ok=True)
FACES_DIR.mkdir(exist_ok=True)

# Database
USER_DB_FILE = DATA_DIR / "users_db.json"

# Server settings
HOST = os.getenv("HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", 8000))
WS_PORT = int(os.getenv("WS_PORT", 12345))

# Security
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
PASSWORD_MIN_LENGTH = 4

# CORS settings
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]
