"""Job runner — FIXED: json.loads (safe) and argv subprocess (no shell)."""
import json
import subprocess


def run_job(payload: bytes):
    return json.loads(payload)


def ping_host(host: str) -> int:
    return subprocess.run(["ping", "-c1", host], shell=False, check=False).returncode
