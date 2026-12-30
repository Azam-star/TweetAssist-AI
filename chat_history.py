import os
import sqlite3
import uuid
import json
from datetime import datetime, date, timedelta

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chat_history.db")


def _conn():
    c = sqlite3.connect(DB_PATH)
    c.row_factory = sqlite3.Row
    return c


def init_db():
    c = _conn()
    c.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id TEXT NOT NULL,
            role TEXT NOT NULL,
            content TEXT NOT NULL,
            parsed TEXT,
            retrieved TEXT,
            position INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (conversation_id) REFERENCES conversations(id) ON DELETE CASCADE
        )
    """)
    c.commit()
    c.close()


def _now():
    return datetime.now().isoformat(timespec="seconds")


def make_title(first_user_message):
    text = (first_user_message or "").strip().replace("\n", " ")
    if len(text) <= 46:
        return text if text else "New conversation"
    return text[:43] + "..."


def create_conversation(title):
    cid = str(uuid.uuid4())
    now = _now()
    c = _conn()
    c.execute(
        "INSERT INTO conversations (id, title, created_at, updated_at) VALUES (?,?,?,?)",
        (cid, title, now, now),
    )
    c.commit()
    c.close()
    return cid


def add_message(conv_id, role, content, parsed=None, retrieved=None):
    c = _conn()
    # position
    row = c.execute(
        "SELECT COALESCE(MAX(position),0) AS m FROM messages WHERE conversation_id=?",
        (conv_id,),
    ).fetchone()
    pos = (row["m"] or 0) + 1
    now = _now()
    c.execute(
        """INSERT INTO messages (conversation_id, role, content, parsed, retrieved, position, created_at)
           VALUES (?,?,?,?,?,?,?)""",
        (conv_id, role, content,
         json.dumps(parsed) if parsed is not None else None,
         json.dumps(retrieved) if retrieved is not None else None,
         pos, now),
    )
    c.execute("UPDATE conversations SET updated_at=? WHERE id=?", (now, conv_id))
    c.commit()
    c.close()


def get_conversations():
    c = _conn()
    rows = c.execute(
        "SELECT id, title, created_at, updated_at FROM conversations ORDER BY updated_at DESC"
    ).fetchall()
    c.close()
    return [dict(r) for r in rows]


def get_messages(conv_id):
    c = _conn()
    rows = c.execute(
        "SELECT role, content, parsed, retrieved FROM messages WHERE conversation_id=? ORDER BY position ASC",
        (conv_id,),
    ).fetchall()
    c.close()
    out = []
    for r in rows:
        m = {"role": r["role"], "content": r["content"]}
        if r["parsed"]:
            try:
                m["parsed"] = json.loads(r["parsed"])
            except Exception:
                m["parsed"] = None
        if r["retrieved"]:
            try:
                m["retrieved"] = json.loads(r["retrieved"])
            except Exception:
                m["retrieved"] = None
        out.append(m)
    return out


def delete_conversation(conv_id):
    c = _conn()
    c.execute("DELETE FROM messages WHERE conversation_id=?", (conv_id,))
    c.execute("DELETE FROM conversations WHERE id=?", (conv_id,))
    c.commit()
    c.close()


def clear_all():
    c = _conn()
    c.execute("DELETE FROM messages")
    c.execute("DELETE FROM conversations")
    c.commit()
    c.close()


def search_conversations(query):
    q = (query or "").strip().lower()
    convs = get_conversations()
    if not q:
        return convs
    return [cv for cv in convs if q in (cv["title"] or "").lower()]


def group_by_date(convs):
    today = date.today()
    yesterday = today - timedelta(days=1)
    week_ago = today - timedelta(days=7)
    groups = {"Today": [], "Yesterday": [], "Previous 7 Days": [], "Older": []}
    for cv in convs:
        try:
            d = datetime.fromisoformat(cv["created_at"]).date()
        except Exception:
            d = today
        if d == today:
            groups["Today"].append(cv)
        elif d == yesterday:
            groups["Yesterday"].append(cv)
        elif d >= week_ago:
            groups["Previous 7 Days"].append(cv)
        else:
            groups["Older"].append(cv)
    return groups


init_db()
