"""Job runner — FIXED: json.loads (safe) and argv subprocess (no shell)."""
import ipaddress
import json
import re
import subprocess


_HOST_LABEL = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")


def run_job(payload: bytes):
    return json.loads(payload)


def ping_host(host: str) -> int:
    """Ping a validated IP address or DNS hostname."""
    if not isinstance(host, str) or len(host) > 253 or host.startswith("-"):
        raise ValueError("invalid host")

    try:
        ipaddress.ip_address(host)
    except ValueError:
        labels = host.split(".")
        if not labels or any(not _HOST_LABEL.fullmatch(label) for label in labels):
            raise ValueError("invalid host")

    return subprocess.run(
        ["ping", "-c1", host], shell=False, check=False, timeout=5
    ).returncode
