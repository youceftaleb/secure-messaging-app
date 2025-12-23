"""
Face recognition for web-based authentication.
Uses face_recognition library with webcam images.
"""

import face_recognition
import numpy as np
import pickle
import base64
import cv2
from pathlib import Path
from typing import Optional, Dict
from ..config import FACES_DIR


class FaceRecognitionManager:
    """Manages face recognition for user authentication."""

    def __init__(self, faces_dir: Path = FACES_DIR):
        """Initialize face recognition manager."""
        self.faces_dir = faces_dir
        self.faces_dir.mkdir(parents=True, exist_ok=True)

    def _get_face_path(self, username: str) -> Path:
        """Get the file path for a user's face data."""
        return self.faces_dir / f"{username}.pkl"

    def _decode_image(self, base64_data: str) -> Optional[np.ndarray]:
        """
        Decode base64 image data to numpy array.

        Args:
            base64_data: Base64 encoded image (data:image/jpeg;base64,...)

        Returns:
            Numpy array of the image or None if invalid
        """
        try:
            # Remove data URL prefix if present
            if "," in base64_data:
                base64_data = base64_data.split(",")[1]

            # Decode base64 to bytes
            img_bytes = base64.b64decode(base64_data)

            # Convert to numpy array
            nparr = np.frombuffer(img_bytes, np.uint8)

            # Decode image
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

            if img is None:
                return None

            # Convert BGR to RGB (face_recognition uses RGB)
            rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            return rgb_img

        except Exception as e:
            print(f"Error decoding image: {e}")
            return None

    def register_face(self, username: str, image_base64: str) -> Dict:
        """
        Register a user's face from base64 encoded image.

        Args:
            username: Username
            image_base64: Base64 encoded image from webcam

        Returns:
            Dictionary with success status and message
        """
        # Check if face already registered
        if self._get_face_path(username).exists():
            return {
                "success": False,
                "message": "Face already registered for this user",
            }

        # Decode image
        image = self._decode_image(image_base64)
        if image is None:
            return {"success": False, "message": "Invalid image data"}

        # Detect faces
        face_locations = face_recognition.face_locations(image)

        if len(face_locations) == 0:
            return {"success": False, "message": "No face detected in image"}

        if len(face_locations) > 1:
            return {
                "success": False,
                "message": "Multiple faces detected. Please ensure only one face is visible",
            }

        # Get face encoding
        face_encodings = face_recognition.face_encodings(
            image, known_face_locations=face_locations
        )

        if len(face_encodings) == 0:
            return {"success": False, "message": "Could not encode face"}

        encoding = face_encodings[0]

        # Save encoding
        try:
            with open(self._get_face_path(username), "wb") as f:
                pickle.dump(encoding, f)

            return {"success": True, "message": "Face registered successfully"}
        except Exception as e:
            return {"success": False, "message": f"Failed to save face data: {str(e)}"}

    def verify_face(
        self, username: str, image_base64: str, tolerance: float = 0.6
    ) -> Dict:
        """
        Verify a user's face against registered face.

        Args:
            username: Username
            image_base64: Base64 encoded image from webcam
            tolerance: How much distance between faces to consider a match (default 0.6)

        Returns:
            Dictionary with success status and message
        """
        # Check if face is registered
        face_path = self._get_face_path(username)
        if not face_path.exists():
            return {"success": False, "message": "No face registered for this user"}

        # Load registered encoding
        try:
            with open(face_path, "rb") as f:
                known_encoding = pickle.load(f)
        except Exception as e:
            return {"success": False, "message": f"Failed to load face data: {str(e)}"}

        # Decode image
        image = self._decode_image(image_base64)
        if image is None:
            return {"success": False, "message": "Invalid image data"}

        # Detect faces
        face_locations = face_recognition.face_locations(image)

        if len(face_locations) == 0:
            return {"success": False, "message": "No face detected in image"}

        # Get face encodings
        face_encodings = face_recognition.face_encodings(
            image, known_face_locations=face_locations
        )

        if len(face_encodings) == 0:
            return {"success": False, "message": "Could not encode face"}

        # Compare faces
        for encoding in face_encodings:
            matches = face_recognition.compare_faces(
                [known_encoding], encoding, tolerance=tolerance
            )

            # Calculate face distance
            face_distance = face_recognition.face_distance([known_encoding], encoding)[
                0
            ]
            confidence = (1 - face_distance) * 100

            if matches[0]:
                return {
                    "success": True,
                    "message": "Face verification successful",
                    "confidence": round(confidence, 2),
                }

        return {"success": False, "message": "Face does not match registered face"}

    def has_registered_face(self, username: str) -> bool:
        """Check if a user has a registered face."""
        return self._get_face_path(username).exists()

    def delete_face(self, username: str) -> Dict:
        """
        Delete a user's registered face.

        Args:
            username: Username

        Returns:
            Dictionary with success status and message
        """
        face_path = self._get_face_path(username)

        if not face_path.exists():
            return {"success": False, "message": "No face registered for this user"}

        try:
            face_path.unlink()
            return {"success": True, "message": "Face data deleted successfully"}
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to delete face data: {str(e)}",
            }
