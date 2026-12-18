"""Tests for the SQLite bookshop project."""

import sqlite3
import tempfile
import unittest
from pathlib import Path

import run_queries


class BookshopProjectTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_file = Path(self.temp_dir.name) / "test.db"
        self.conn = run_queries.build_database(self.db_file)

    def tearDown(self) -> None:
        self.conn.close()
        self.temp_dir.cleanup()

    def test_schema_is_created(self) -> None:
        tables = {
            row[0]
            for row in self.conn.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        self.assertEqual(
            tables,
            {"customers", "books", "orders", "order_items"},
        )

    def test_foreign_keys_are_enabled(self) -> None:
        enabled = self.conn.execute("PRAGMA foreign_keys").fetchone()[0]
        self.assertEqual(enabled, 1)

    def test_foreign_key_constraint_is_enforced(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO orders(order_id, customer_id, order_date) "
                "VALUES (999, 999, '2025-12-18')"
            )

    def test_exactly_ten_queries_are_loaded(self) -> None:
        queries = run_queries.load_queries()
        self.assertEqual(len(queries), 10)
        self.assertEqual(
            [title.split(":", 1)[0] for title, _ in queries],
            [f"Q{number}" for number in range(1, 11)],
        )

    def test_every_query_runs(self) -> None:
        for _, sql in run_queries.load_queries():
            cursor = self.conn.execute(sql)
            cursor.fetchall()
            self.assertIsNotNone(cursor.description)


if __name__ == "__main__":
    unittest.main()
