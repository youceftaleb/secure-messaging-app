"""
WebSocket endpoint handlers for real-time messaging.
"""

from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from ..messaging.connection_manager import ConnectionManager
import json

router = APIRouter()
manager = ConnectionManager()


@router.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    """
    WebSocket endpoint for real-time chat communication.

    Message format from client:
    {
        "type": "message" | "public_key" | "register",
        "recipient": "username" | "ALL",  // for messages
        "content": "encrypted message",    // for messages
        "e": 123, "n": 456                 // for public_key
    }

    Message format to client:
    {
        "type": "message" | "public_key" | "user_list" | "system",
        "sender": "username",
        "content": "message content",
        "users": [...],                    // for user_list
        "e": 123, "n": 456                // for public_key
    }
    """
    await manager.connect(websocket, username)

    # Send welcome message
    await manager.send_to_user(
        username,
        {"type": "system", "message": f"Welcome {username}! You are now connected."},
    )

    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message_data = json.loads(data)

            message_type = message_data.get("type")

            # Handle different message types
            if message_type == "register":
                # User registration (for non-RSA users)
                await manager.broadcast_user_list()

            elif message_type == "public_key":
                # Register and broadcast RSA public key
                e = message_data.get("e")
                n = message_data.get("n")

                if e and n:
                    manager.register_public_key(username, e, n)

                    # Send existing keys to new user
                    for other_user in manager.get_connected_users():
                        if other_user != username:
                            key = manager.get_public_key(other_user)
                            if key:
                                await manager.send_to_user(
                                    username,
                                    {
                                        "type": "public_key",
                                        "username": other_user,
                                        "e": key[0],
                                        "n": key[1],
                                    },
                                )

                    # Broadcast new user's key to others
                    await manager.broadcast_public_key(username)

            elif message_type == "message":
                # Handle chat message
                recipient = message_data.get("recipient", "ALL")
                content = message_data.get("content", "")

                if recipient == "ALL":
                    # Broadcast to all users except sender
                    await manager.broadcast(
                        {"type": "message", "sender": username, "content": content},
                        exclude=username,
                    )
                else:
                    # Send to specific user
                    if manager.is_user_connected(recipient):
                        await manager.send_to_user(
                            recipient,
                            {"type": "message", "sender": username, "content": content},
                        )
                    else:
                        # Notify sender that recipient is offline
                        await manager.send_to_user(
                            username,
                            {
                                "type": "system",
                                "message": f"User {recipient} is not connected.",
                            },
                        )

    except WebSocketDisconnect:
        manager.disconnect(username)
        await manager.broadcast_user_list()

        # Notify others about disconnection
        await manager.broadcast(
            {"type": "system", "message": f"{username} has disconnected."}
        )
