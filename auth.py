import os
import jwt
import datetime
from functools import wraps
from flask import request, jsonify
from models import User

JWT_SECRET = os.environ.get("JWT_SECRET", "dev_jwt_secret")
JWT_ALGO = "HS256"

def generate_token(user_id: int, hours: int = 8) -> str:
    """
    Generate a JWT token with user_id and expiry.
    """
    payload = {
        "user_id": user_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=hours),
        "iat": datetime.datetime.utcnow()
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGO)
    # PyJWT returns str in new versions, bytes in old; normalize to str
    if isinstance(token, bytes):
        token = token.decode()
    return token

def decode_token(token: str):
    """
    Decode a token. Returns payload dict or None if invalid/expired.
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGO])
        return payload
    except Exception:
        return None

def auth_required(fn):
    """
    Decorator to protect routes. Expects Authorization: Bearer <token>
    Sets request.current_user if valid.
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "missing or invalid Authorization header"}), 401
        
        token = auth_header.replace("Bearer ", "").strip()
        payload = decode_token(token)
        if not payload:
            return jsonify({"error": "invalid or expired token"}), 401
        
        user = User.query.get(payload.get("user_id"))
        if not user:
            return jsonify({"error": "user not found"}), 401

        # Attach user to request for later use
        request.current_user = user
        return fn(*args, **kwargs)
    return wrapper
