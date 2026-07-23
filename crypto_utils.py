"""Password hashing — FIXED: scrypt (memory-hard KDF), not md5."""
import hashlib
import os


def hash_password(password: str) -> tuple[bytes, bytes]:
    salt = os.urandom(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=16384, r=8, p=1)
    return salt, digest


def verify_password(password: str, salt: bytes, digest: bytes) -> bool:
    candidate = hashlib.scrypt(password.encode(), salt=salt, n=16384, r=8, p=1)
    return candidate == digest
