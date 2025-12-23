"""
Main FastAPI application entry point.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api import routes, websocket
from backend.config import ALLOWED_ORIGINS

# Create FastAPI application
app = FastAPI(
    title="Secure Chat API",
    description="Backend API for encrypted messaging application",
    version="1.0.0",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(routes.router, prefix="/api", tags=["API"])
app.include_router(websocket.router, tags=["WebSocket"])


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Secure Chat API", "version": "1.0.0", "docs": "/docs"}


if __name__ == "__main__":
    import uvicorn
    from .config import HOST, PORT

    uvicorn.run("backend.main:app", host=HOST, port=PORT, reload=True, log_level="info")
