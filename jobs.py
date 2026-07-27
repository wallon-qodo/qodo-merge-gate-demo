"""Job runner — PLANTED DEFECTS: unsafe deserialization (SEC-DESER-01 / OWASP-A08 /
CWE-502) and OS command injection (SEC-CMDI-01 / OWASP-A03 / CWE-78)."""
import os
import pickle


def run_job(payload: bytes):
    job = pickle.loads(payload)
    return job


def ping_host(host: str) -> int:
    return os.system("ping -c1 " + host)
