import hashlib
import hmac
import os
import secrets
from datetime import datetime, timezone
from typing import Dict, Optional

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

# ==============================================================================
# Garage Management System - Core API (Login Module)
# Future modules (Vehicles, Customers, Service Jobs, Billing) can be added below.
# ==============================================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
os.makedirs(STATIC_DIR, exist_ok=True)

app = FastAPI(
    title="Garage Management API",
    description="Garage Management API (Login Module - Ready for Future Updates)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def hash_password(password: str) -> str:
    """Return a SHA-256 hex digest for simple local password verification."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


# Default user accounts (update or replace with a database in future updates)
USERS: Dict[str, dict] = {
    "admin": {
        "username": "admin",
        "full_name": "Garage Manager",
        "role": "admin",
        "password_hash": hash_password("garage123"),
    },
    "mechanic": {
        "username": "mechanic",
        "full_name": "Lead Mechanic",
        "role": "staff",
        "password_hash": hash_password("auto123"),
    },
}

# In-memory active session tokens
ACTIVE_SESSIONS: Dict[str, dict] = {}


class LoginRequest(BaseModel):
    username: str
    password: str


def extract_bearer_token(authorization: Optional[str]) -> str:
    """Extract token from an 'Authorization: Bearer <token>' header."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing or invalid authorization token")
    return authorization.split(" ", 1)[1].strip()


# ----------------- SYSTEM & AUTH ENDPOINTS -----------------


@app.get("/api/health")
async def health_check():
    """Verify the Garage Management API is running."""
    return {
        "status": "ok",
        "service": "Garage Management API",
        "module": "auth-login",
        "version": "1.0.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.post("/api/auth/login")
async def login(payload: LoginRequest):
    """Authenticate a user and return a session token."""
    username = payload.username.strip()
    password = payload.password

    if not username or not password:
        raise HTTPException(status_code=400, detail="Username and password are required")

    user = USERS.get(username)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    incoming_hash = hash_password(password)
    if not hmac.compare_digest(user["password_hash"], incoming_hash):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    token = secrets.token_urlsafe(32)
    session_data = {
        "username": user["username"],
        "full_name": user["full_name"],
        "role": user["role"],
        "logged_in_at": datetime.now(timezone.utc).isoformat(),
    }
    ACTIVE_SESSIONS[token] = session_data

    return {
        "success": True,
        "message": f"Login successful! Welcome, {user['full_name']}.",
        "token": token,
        "user": session_data,
    }


@app.get("/api/auth/me")
async def get_current_user(authorization: Optional[str] = Header(default=None)):
    """Return details for the currently logged-in session."""
    token = extract_bearer_token(authorization)
    session = ACTIVE_SESSIONS.get(token)
    if not session:
        raise HTTPException(status_code=401, detail="Session expired or invalid")
    return {"authenticated": True, "user": session}


@app.post("/api/auth/logout")
async def logout(authorization: Optional[str] = Header(default=None)):
    """Invalidate the current session token."""
    token = extract_bearer_token(authorization)
    ACTIVE_SESSIONS.pop(token, None)
    return {"success": True, "message": "Logged out successfully."}


# ----------------- FUTURE GARAGE MODULES (PLACEHOLDER) -----------------
# Add future endpoints here when expanding the system:
# - /api/vehicles   (Vehicle intake, plate number, model, owner)
# - /api/customers  (Customer profiles & contact info)
# - /api/jobs       (Repair job cards, assigned mechanic, status)
# - /api/inventory  (Spare parts & stock)
# - /api/billing    (Invoices & payment records)


# ----------------- FRONTEND STATIC SERVING -----------------

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
async def serve_login_page():
    """Serve the Garage Management login interface."""
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("garage_management:app", host="0.0.0.0", port=8001, reload=True)

