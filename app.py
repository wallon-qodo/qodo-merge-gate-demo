"""Minimal service — PR-under-test version with a PLANTED DEFECT.

This introduces a hardcoded credential (rule SEC-SECRET-01).
Diff this against ../example-repo/app.py to see the single violating change.
"""
import os

import requests


def get_api_token() -> str:
    token = os.environ.get("SERVICE_API_TOKEN")
    if not token:
        raise RuntimeError("SERVICE_API_TOKEN is not set")
    return token


def fetch_account(account_id: str) -> dict:
    resp = requests.get(
        f"https://api.example.com/v1/accounts/{account_id}",
        headers={"Authorization": f"Bearer {get_api_token()}"},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    print(fetch_account("demo-account"))
