"""Job runner — SECURE: json.loads, and a hardened ping (host allowlist, --, timeout)."""
import json
import re
import subprocess

_HOST_RE = re.compile(r"^[A-Za-z0-9.-]+$")


def run_job(payload: bytes):
    return json.loads(payload)


def ping_host(host: str) -> int:
    if not _HOST_RE.match(host):
        raise ValueError("invalid host")
    return subprocess.run(
        ["ping", "-c1", "--", host], shell=False, timeout=10, check=False
    ).returncode
