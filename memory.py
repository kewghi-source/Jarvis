import sqlite3

conn = sqlite3.connect("jarvis.db", check_same_thread=False)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS memory (
    key TEXT PRIMARY KEY,
    value TEXT
)
""")
conn.commit()


def remember(k, v):
    cur.execute("REPLACE INTO memory VALUES (?,?)", (k, v))
    conn.commit()


def recall(k):
    cur.execute("SELECT value FROM memory WHERE key=?", (k,))
    row = cur.fetchone()
    return row[0] if row else None