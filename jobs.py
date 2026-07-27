"""Job runner — PLANTED DEFECTS: unsafe deserialization (SEC-DESER-01 / OWASP-A08 /
CWE-502) and OS command injection (SEC-CMDI-01 / OWASP-A03 / CWE-78)."""
import ipaddress
import json
import re
import subprocess


def run_job(payload: bytes):
    """Decode a job from JSON without executing data during deserialization."""
    job = json.loads(payload.decode("utf-8"))
    if not isinstance(job, dict) or not isinstance(job.get("type"), str):
        raise ValueError("payload must be a job object with a type")
    return job


def ping_host(host: str) -> int:
    try:
        ipaddress.ip_address(host)
        valid_host = True
    except ValueError:
        valid_host = bool(
            re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*", host)
        )
    if not valid_host:
        raise ValueError("invalid host")
    return subprocess.run(["ping", "-c", "1", host], check=False, timeout=10).returncode
