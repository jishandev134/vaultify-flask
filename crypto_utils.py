import os
import hashlib
from cryptography.fernet import Fernet

# Salt for password hashing
SECRET_KEY = os.environ.get("SECRET_KEY", "devsecret")

# Key for encrypting vault content (must be set in .env)
FERNET_KEY = os.environ.get("FERNET_KEY")

def hash_password(password: str) -> str:
    """
    Hash password using SHA-256 + salt.
    """
    salted = (password + SECRET_KEY).encode()
    return hashlib.sha256(salted).hexdigest()

def verify_password(password: str, stored_hash: str) -> bool:
    """
    Verify password by comparing its hash.
    """
    return hash_password(password) == stored_hash

def get_fernet() -> Fernet:
    """
    Create a Fernet instance using FERNET_KEY from env.
    """
    if not FERNET_KEY:
        raise RuntimeError("FERNET_KEY not set in environment")
    return Fernet(FERNET_KEY.encode() if isinstance(FERNET_KEY, str) else FERNET_KEY)

def encrypt_text(plain_text: str) -> bytes:
    """
    Encrypt plain text into bytes using Fernet.
    """
    f = get_fernet()
    token = f.encrypt(plain_text.encode())
    return token

def decrypt_text(token: bytes) -> str:
    """
    Decrypt bytes token back to plain text using Fernet.
    """
    f = get_fernet()
    text = f.decrypt(token).decode()
    return text
