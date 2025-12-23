"""
REST API endpoints for authentication and encryption configuration.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any
from ..auth.user_manager import UserManager
from ..auth.face_recognition_manager import FaceRecognitionManager
from ..encryption.factory import EncryptionFactory
from ..encryption.rsa import RSACipher
from ..encryption.substitution import SubstitutionCipher

router = APIRouter()
user_manager = UserManager()
face_manager = FaceRecognitionManager()


# Request/Response models
class RegisterRequest(BaseModel):
    username: str
    password: Optional[str] = None
    email: Optional[str] = None
    face_only: Optional[bool] = False


class LoginRequest(BaseModel):
    username: str
    password: Optional[str] = None


class PasswordResetRequest(BaseModel):
    username: str
    new_password: str
    email: Optional[str] = None


class FaceImageRequest(BaseModel):
    username: str
    image_data: str  # Base64 encoded image


class FaceVerifyRequest(BaseModel):
    username: str
    image_data: str  # Base64 encoded image
    tolerance: Optional[float] = 0.6


class EncryptionConfigRequest(BaseModel):
    type: str
    key: Optional[Any] = None
    auto_detect: Optional[bool] = False


class EncryptMessageRequest(BaseModel):
    message: str
    config: Dict[str, Any]


class DecryptMessageRequest(BaseModel):
    ciphertext: str
    config: Dict[str, Any]


# Authentication endpoints
@router.post("/auth/register")
async def register(request: RegisterRequest):
    """Register a new user."""
    result = user_manager.register(
        username=request.username,
        password=request.password,
        email=request.email,
        face_only=request.face_only,
    )

    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])

    return result


@router.post("/auth/login")
async def login(request: LoginRequest):
    """Authenticate a user with password."""
    result = user_manager.login(username=request.username, password=request.password)

    if not result["success"]:
        # Check if it's a face-only account
        if result.get("face_only"):
            raise HTTPException(status_code=403, detail=result["message"])
        raise HTTPException(status_code=401, detail=result["message"])

    return result


@router.post("/auth/login-face")
async def login_face(request: FaceVerifyRequest):
    """Authenticate a user with face recognition."""
    # Check if user exists
    if not user_manager.user_exists(request.username):
        raise HTTPException(status_code=404, detail="User not found")

    # Verify face
    result = face_manager.verify_face(
        request.username, request.image_data, request.tolerance
    )

    if not result["success"]:
        raise HTTPException(status_code=401, detail=result["message"])

    # Get user data
    db = user_manager._load_db()
    user_data = db.get(request.username, {})

    return {
        "success": True,
        "message": "Face login successful",
        "confidence": result.get("confidence"),
        "user": {
            "username": request.username,
            "email": user_data.get("email", ""),
            "face_only": user_data.get("face_only", False),
        },
    }


@router.get("/auth/is-face-only/{username}")
async def is_face_only(username: str):
    """Check if an account is face-only."""
    if not user_manager.user_exists(username):
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "username": username,
        "face_only": user_manager.is_face_only_account(username),
    }


@router.post("/auth/reset-password")
async def reset_password(request: PasswordResetRequest):
    """Reset user password."""
    result = user_manager.reset_password(
        username=request.username,
        new_password=request.new_password,
        email=request.email,
    )

    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])

    return result


# Face Recognition endpoints
@router.post("/auth/register-face")
async def register_face(request: FaceImageRequest):
    """Register a user's face for authentication."""
    # Check if user exists
    if not user_manager.user_exists(request.username):
        raise HTTPException(status_code=404, detail="User not found")

    result = face_manager.register_face(request.username, request.image_data)

    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])

    return result


@router.post("/auth/verify-face")
async def verify_face(request: FaceVerifyRequest):
    """Verify a user's face against registered face."""
    result = face_manager.verify_face(
        request.username, request.image_data, request.tolerance
    )

    if not result["success"]:
        raise HTTPException(status_code=401, detail=result["message"])

    return result


@router.get("/auth/has-face/{username}")
async def has_face(username: str):
    """Check if a user has a registered face."""
    return {
        "username": username,
        "has_face": face_manager.has_registered_face(username),
    }


@router.delete("/auth/delete-face/{username}")
async def delete_face(username: str):
    """Delete a user's registered face."""
    result = face_manager.delete_face(username)

    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])

    return result


# Encryption endpoints
@router.get("/encryption/algorithms")
async def get_algorithms():
    """Get list of available encryption algorithms."""
    return {"algorithms": EncryptionFactory.get_available_algorithms()}


@router.post("/encryption/generate-rsa-keys")
async def generate_rsa_keys():
    """Generate a new RSA key pair."""
    public_key, private_key = RSACipher.generate_keypair()

    return {
        "public_key": {"e": public_key[0], "n": public_key[1]},
        "private_key": {"d": private_key[0], "n": private_key[1]},
    }


@router.get("/encryption/generate-substitution-key")
async def generate_substitution_key():
    """Generate a random substitution cipher key."""
    key = SubstitutionCipher.generate_random_key()
    return {"key": key}


@router.post("/encryption/encrypt")
async def encrypt_message(request: EncryptMessageRequest):
    """
    Encrypt a message using the specified algorithm.

    Example request for Caesar:
    {
        "message": "Hello World",
        "config": {"type": "caesar", "key": 3, "auto_detect": false}
    }

    Example request for RSA:
    {
        "message": "Hello World",
        "config": {
            "type": "rsa",
            "public_key": [3, 12345]
        }
    }
    """
    try:
        if request.config["type"] == "rsa":
            # Handle RSA separately
            cipher = RSACipher()
            public_key = tuple(request.config["public_key"])
            ciphertext = cipher.encrypt(request.message, public_key)
        else:
            # Handle symmetric ciphers
            cipher = EncryptionFactory.create(request.config)
            ciphertext = cipher.encrypt(request.message)

        return {"ciphertext": ciphertext}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/encryption/decrypt")
async def decrypt_message(request: DecryptMessageRequest):
    """
    Decrypt a message using the specified algorithm.

    Example request:
    {
        "ciphertext": "Khoor Zruog",
        "config": {"type": "caesar", "key": 3}
    }
    """
    try:
        if request.config["type"] == "rsa":
            # Handle RSA separately
            cipher = RSACipher()
            private_key = tuple(request.config["private_key"])
            plaintext = cipher.decrypt(request.ciphertext, private_key)

            if plaintext is None:
                raise HTTPException(status_code=400, detail="Decryption failed")
        else:
            # Handle symmetric ciphers
            cipher = EncryptionFactory.create(request.config)
            plaintext = cipher.decrypt(request.ciphertext)

        return {"plaintext": plaintext}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# Health check
@router.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}
