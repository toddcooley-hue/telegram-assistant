
import os
import sqlite3
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

VAULT = Path(os.environ["OBSIDIAN_VAULT"]).resolve()
DB = Path(__file__).parent / "vault_index.db"


def index_vault():
    """Build a searchable index of Markdown notes."""
    if not VAULT.is_dir():
        raise FileNotFoundError(f"Vault not found: {VAULT}")

    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE VIRTUAL TABLE IF NOT EXISTS notes
            USING fts5(path UNINDEXED, title, content)
        """)

        conn.execute("DELETE FROM notes")
        count = 0

        for file in VAULT.rglob("*.md"):
            if any(
                part.startswith(".")
                for part in file.relative_to(VAULT).parts
            ):
                continue

            if file.is_symlink() or file.stat().st_size > 2_000_000:
                continue

            try:
                content = file.read_text(encoding="utf-8")
                path = str(file.relative_to(VAULT))

                conn.execute(
                    "INSERT INTO notes VALUES (?, ?, ?)",
                    (path, file.stem, content)
                )
                count += 1
            except (OSError, UnicodeError):
                continue

    return count


def search_vault(query, limit=5):
    """Search indexed notes and return ranked matches."""
    words = [
        word.strip('"')
        for word in query.split()
        if word.strip('"')
    ]

    if not words:
        return []

    # Quoted tokens avoid interpreting user text
    # as raw FTS5 query syntax.
    safe_query = " OR ".join(
        '"' + word.replace('"', '""') + '"'
        for word in words
    )

    with sqlite3.connect(DB) as conn:
        return conn.execute("""
            SELECT path, title,
                   snippet(notes, 2, '[', ']', '...', 24)
            FROM notes
            WHERE notes MATCH ?
            ORDER BY bm25(notes, 0, 5, 1)
            LIMIT ?
        """, (safe_query, limit)).fetchall()

def get_note(relative_path):
    """Read an indexed Markdown note safely."""
    path = (VAULT / relative_path).resolve()

    if not path.is_relative_to(VAULT):
        raise ValueError("Note path is outside the vault.")

    if not path.is_file():
        raise FileNotFoundError(relative_path)

    return path.read_text(encoding="utf-8-sig")

if __name__ == "__main__":
    count = index_vault()
    print(f"Indexed {count} Markdown notes.")

    for path, title, snippet in search_vault("Zen"):
        print(f"\n{title}\n{path}\n{snippet}")




