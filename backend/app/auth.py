"""Admin login with JWT and role based access (SCRUM-21)."""
import base64
import hashlib
import hmac
import os
import time

import jwt
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

ALGORITHM = "HS256"
TOKEN_MINUTES = 60

router = APIRouter()
bearer = HTTPBearer(auto_error=False)


def _secret() -> str:
    return os.getenv("JWT_SECRET", "dev-secret-change-me")


def hash_password(password: str, salt: bytes | None = None) -> str:
    """Hash a password with PBKDF2 and a random salt."""
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return base64.b64encode(salt).decode() + "$" + base64.b64encode(digest).decode()


def verify_password(password: str, stored: str) -> bool:
    salt_b64, digest_b64 = stored.split("$")
    salt = base64.b64decode(salt_b64)
    expected = base64.b64decode(digest_b64)
    actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return hmac.compare_digest(actual, expected)


def _users() -> dict:
    """Admin account from environment variables. The users table replaces this."""
    email = os.getenv("ADMIN_EMAIL", "admin@voiceguard.local")
    password = os.getenv("ADMIN_PASSWORD", "change-me-admin")
    return {email: {"hash": hash_password(password), "role": "admin"}}


class LoginRequest(BaseModel):
    email: str
    password: str


def create_token(email: str, role: str) -> str:
    now = int(time.time())
    payload = {"sub": email, "role": role, "iat": now, "exp": now + TOKEN_MINUTES * 60}
    return jwt.encode(payload, _secret(), algorithm=ALGORITHM)


def current_user(
    creds: HTTPAuthorizationCredentials | None = Depends(bearer),
) -> dict:
    if creds is None:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        payload = jwt.decode(creds.credentials, _secret(), algorithms=[ALGORITHM])
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return {"email": payload["sub"], "role": payload["role"]}


def require_role(role: str):
    """Dependency that allows only users with the given role."""

    def checker(user: dict = Depends(current_user)) -> dict:
        if user["role"] != role:
            raise HTTPException(status_code=403, detail="Forbidden")
        return user

    return checker


@router.post("/auth/login")
def login(body: LoginRequest) -> dict:
    user = _users().get(body.email)
    if user is None or not verify_password(body.password, user["hash"]):
        raise HTTPException(status_code=401, detail="Wrong email or password")
    token = create_token(body.email, user["role"])
    return {"access_token": token, "token_type": "bearer"}


@router.get("/auth/me")
def me(user: dict = Depends(current_user)) -> dict:
    return user


@router.get("/admin/ping")
def admin_ping(user: dict = Depends(require_role("admin"))) -> dict:
    return {"status": "ok", "admin": user["email"]}
