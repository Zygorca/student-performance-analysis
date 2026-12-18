"""Build the bookshop database and run every query in queries.sql.

Run: python run_queries.py
Creates bookshop.db and prints each query result using only the standard library.
"""

import sqlite3
from pathlib import Path


HERE = Path(__file__).resolve().parent
DB_FILE = HERE / "bookshop.db"


def build_database(db_file: Path = DB_FILE) -> sqlite3.Connection:
    """Create a fresh database from schema.sql and return its connection."""
    db_file.unlink(missing_ok=True)
    conn = sqlite3.connect(db_file)
    conn.execute("PRAGMA foreign_keys = ON")
    try:
        conn.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))
        conn.commit()
    except Exception:
        conn.close()
        db_file.unlink(missing_ok=True)
        raise
    return conn


def load_queries(
    queries_file: Path = HERE / "queries.sql",
) -> list[tuple[str, str]]:
    """Split queries.sql into (title, sql) pairs."""
    queries: list[tuple[str, str]] = []
    title: str | None = None
    lines: list[str] = []

    for line in queries_file.read_text(encoding="utf-8").splitlines():
        if line.startswith("-- Q"):
            if title is not None:
                queries.append((title, "\n".join(lines).strip()))
            title = line[3:].strip()
            lines = []
        elif title is not None:
            lines.append(line)

    if title is not None:
        queries.append((title, "\n".join(lines).strip()))

    if not queries:
        raise ValueError(f"No labeled queries found in {queries_file}")
    return queries


def print_table(columns: list[str], rows: list[tuple]) -> None:
    """Print query rows as a simple text table."""
    if not rows:
        print("  (no rows)")
        return

    text_rows = [
        [
            f"{value:.2f}" if isinstance(value, float) else str(value)
            for value in row
        ]
        for row in rows
    ]
    widths = [
        max(len(column), *(len(text_row[index]) for text_row in text_rows))
        for index, column in enumerate(columns)
    ]

    print("  " + " | ".join(
        column.ljust(width)
        for column, width in zip(columns, widths)
    ))
    print("  " + "-+-".join("-" * width for width in widths))
    for row in text_rows:
        print("  " + " | ".join(
            value.ljust(width)
            for value, width in zip(row, widths)
        ))


def main() -> None:
    conn = build_database()
    try:
        for title, sql in load_queries():
            print(f"\n{title}")
            cursor = conn.execute(sql)
            columns = [description[0] for description in cursor.description]
            print_table(columns, cursor.fetchall())
    finally:
        conn.close()

    print(f"\nDatabase saved as {DB_FILE.name}")


if __name__ == "__main__":
    main()
