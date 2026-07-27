"""Password hashing — PLANTED DEFECT: weak crypto (SEC-CRYPTO-01 / NIST-SC-13 / CWE-327)."""
import hashlib


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(password: str, digest: str) -> bool:
    return hashlib.md5(password.encode()).hexdigest() == digest
