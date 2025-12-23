"""
WebSocket connection manager for real-time messaging.
"""

from typing import Dict, List, Optional
from fastapi import WebSocket
import json


class ConnectionManager:
    """Manages WebSocket connections for real-time chat."""

    def __init__(self):
        # Store active connections: {username: websocket}
        self.active_connections: Dict[str, WebSocket] = {}
        # Store RSA public keys: {username: (e, n)}
        self.public_keys: Dict[str, tuple] = {}

    async def connect(self, websocket: WebSocket, username: str):
        """
        Register a new WebSocket connection.

        Args:
            websocket: The WebSocket connection
            username: Username of the connecting user
        """
        await websocket.accept()
        self.active_connections[username] = websocket

        # Broadcast updated user list to all clients
        await self.broadcast_user_list()

    def disconnect(self, username: str):
        """
        Remove a WebSocket connection.

        Args:
            username: Username to disconnect
        """
        if username in self.active_connections:
            del self.active_connections[username]

        if username in self.public_keys:
            del self.public_keys[username]

    async def send_personal_message(self, message: str, websocket: WebSocket):
        """
        Send a message to a specific WebSocket.

        Args:
            message: Message to send
            websocket: Target WebSocket
        """
        await websocket.send_text(message)

    async def send_to_user(self, username: str, message: dict):
        """
        Send a message to a specific user.

        Args:
            username: Target username
            message: Message dictionary
        """
        if username in self.active_connections:
            websocket = self.active_connections[username]
            await websocket.send_json(message)

    async def broadcast(self, message: dict, exclude: Optional[str] = None):
        """
        Broadcast a message to all connected users.

        Args:
            message: Message dictionary to broadcast
            exclude: Username to exclude from broadcast (optional)
        """
        for username, connection in self.active_connections.items():
            if username != exclude:
                await connection.send_json(message)

    async def broadcast_user_list(self):
        """Broadcast the current list of connected users to all clients."""
        user_list = list(self.active_connections.keys())
        message = {"type": "user_list", "users": user_list}
        await self.broadcast(message)

    def register_public_key(self, username: str, e: int, n: int):
        """
        Register a user's RSA public key.

        Args:
            username: Username
            e: RSA public exponent
            n: RSA modulus
        """
        self.public_keys[username] = (e, n)

    def get_public_key(self, username: str) -> Optional[tuple]:
        """
        Get a user's RSA public key.

        Args:
            username: Username

        Returns:
            Tuple of (e, n) or None if not found
        """
        return self.public_keys.get(username)

    async def broadcast_public_key(self, username: str, exclude_sender: bool = True):
        """
        Broadcast a user's public key to all connected clients.

        Args:
            username: Username whose key to broadcast
            exclude_sender: Whether to exclude the sender from broadcast
        """
        if username in self.public_keys:
            e, n = self.public_keys[username]
            message = {"type": "public_key", "username": username, "e": e, "n": n}

            exclude = username if exclude_sender else None
            await self.broadcast(message, exclude=exclude)

    def get_connected_users(self) -> List[str]:
        """Get list of currently connected users."""
        return list(self.active_connections.keys())

    def is_user_connected(self, username: str) -> bool:
        """Check if a user is currently connected."""
        return username in self.active_connections
