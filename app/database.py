"""SQLite storage for emails + analysis. No server needed."""
import sqlite3
from pathlib import Path
from . import config
from .models import Email, Analysis


def _connect(db_path=None):
    path = Path(db_path or config.DATABASE_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS emails (
        id TEXT PRIMARY KEY, sender TEXT, subject TEXT, body TEXT, date TEXT,
        category TEXT, summary TEXT, reply_en TEXT, reply_te TEXT,
        approved INTEGER DEFAULT 0, draft_id TEXT DEFAULT '')""")
    return conn


def save(email: Email, analysis: Analysis, db_path=None):
    with _connect(db_path) as conn:
        conn.execute(
            "INSERT OR REPLACE INTO emails VALUES (?,?,?,?,?,?,?,?,?,?,?)",
            (email.id, email.sender, email.subject, email.body, email.date,
             analysis.category, analysis.summary, analysis.reply_en,
             analysis.reply_te, int(analysis.approved), analysis.draft_id))


def load_all(db_path=None):
    with _connect(db_path) as conn:
        return [dict(r) for r in conn.execute(
            "SELECT * FROM emails ORDER BY date DESC, id")]


def mark_approved(email_id: str, draft_id: str = "", db_path=None):
    with _connect(db_path) as conn:
        conn.execute("UPDATE emails SET approved=1, draft_id=? WHERE id=?",
                     (draft_id, email_id))
