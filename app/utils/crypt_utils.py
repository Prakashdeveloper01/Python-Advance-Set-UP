import base64
import hashlib
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from passlib.context import CryptContext

from app.config import CONFIG_SETTINGS

# =========================
# CONFIG
# =========================

RAW_KEY = CONFIG_SETTINGS.DB_SECRET_KEY
print("RAW KEY : ", RAW_KEY)

AES_KEY = RAW_KEY.encode()


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# =========================
# ENCRYPT / DECRYPT (AES-256-GCM)
# =========================


def encrypt(value: str) -> str:
    aes = AESGCM(AES_KEY)
    nonce = os.urandom(12)
    encrypted = aes.encrypt(nonce, value.encode(), None)
    return base64.b64encode(nonce + encrypted).decode()


def decrypt(value: str) -> str:
    raw = base64.b64decode(value)
    nonce, ciphertext = raw[:12], raw[12:]
    aes = AESGCM(AES_KEY)
    return aes.decrypt(nonce, ciphertext, None).decode()


# =========================
# PASSWORD HASHING
# =========================


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)


# =========================
# SEARCH HASH (ELASTICSEARCH)
# =========================


def hash_for_search(value: str) -> str:
    return hashlib.sha256(value.lower().strip().encode()).hexdigest()
