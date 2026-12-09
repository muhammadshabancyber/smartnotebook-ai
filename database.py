"""SQLite storage for sources, chunks and notes."""
import sqlite3
from contextlib import contextmanager

from .config import DB_PATH


@contextmanager
def _conn():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    try:
        yield con
        con.commit()
    finally:
        con.close()


def init_db():
    with _conn() as con:
        con.executescript(
            """
            CREATE TABLE IF NOT EXISTS sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                char_count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                idx INTEGER NOT NULL,
                text TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """
        )


# ---------- sources ----------
def add_source(name, chunks):
    with _conn() as con:
        cur = con.execute(
            "INSERT INTO sources (name, char_count) VALUES (?, ?)",
            (name, sum(len(c) for c in chunks)),
        )
        sid = cur.lastrowid
        con.executemany(
            "INSERT INTO chunks (source_id, idx, text) VALUES (?, ?, ?)",
            [(sid, i, c) for i, c in enumerate(chunks)],
        )
        return sid


def list_sources():
    with _conn() as con:
        return [dict(r) for r in con.execute("SELECT * FROM sources ORDER BY id DESC")]


def delete_source(source_id):
    with _conn() as con:
        con.execute("DELETE FROM sources WHERE id = ?", (source_id,))


def get_chunks(source_ids=None):
    """Chunks (with source name) in reading order. None = all sources."""
    query = (
        "SELECT c.id, c.source_id, c.idx, c.text, s.name AS source_name "
        "FROM chunks c JOIN sources s ON s.id = c.source_id"
    )
    params = []
    if source_ids is not None:
        if not source_ids:
            return []
        query += " WHERE c.source_id IN (%s)" % ",".join("?" * len(source_ids))
        params = list(source_ids)
    query += " ORDER BY c.source_id, c.idx"
    with _conn() as con:
        return [dict(r) for r in con.execute(query, params)]


# ---------- notes ----------
def add_note(title, content):
    with _conn() as con:
        return con.execute(
            "INSERT INTO notes (title, content) VALUES (?, ?)", (title, content)
        ).lastrowid


def list_notes():
    with _conn() as con:
        return [dict(r) for r in con.execute("SELECT * FROM notes ORDER BY id DESC")]


def delete_note(note_id):
    with _conn() as con:
        con.execute("DELETE FROM notes WHERE id = ?", (note_id,))
