"""Account lookup — FIXED: parameterized query (bound parameter)."""
import sqlite3


def get_account(account_id: str) -> dict:
    conn = sqlite3.connect("accounts.db")
    cur = conn.cursor()
    cur.execute("SELECT id, name, balance FROM accounts WHERE id = ?", (account_id,))
    row = cur.fetchone()
    conn.close()
    return {"id": row[0], "name": row[1], "balance": row[2]} if row else {}
