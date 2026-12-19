"""Run with Python 3.9+. No network, model, or external dependencies."""
import csv
import io
import json
from pathlib import Path
import sqlite3
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RadarTests(unittest.TestCase):
    def test_package(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf8")
        self.assertTrue(skill.startswith("---\nname: knowledge-radar\n"))
        self.assertIn("references/field-guide.md", skill)
        self.assertTrue((ROOT / "references/field-guide.md").is_file())
        self.assertIn("$knowledge-radar", (ROOT / "agents/openai.yaml").read_text())
        cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf8"))
        self.assertEqual(len(cases), len(dict(cases)))
        self.assertEqual(set(dict(cases)), {"sampling", "duplicate", "exact",
                                            "offline", "transfer", "audit"})

    def test_join_grain(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
            CREATE TABLE orders(id INTEGER PRIMARY KEY, amount INTEGER);
            INSERT INTO orders VALUES (1,50),(2,50);
            CREATE TABLE items(order_id INTEGER, product TEXT);
            INSERT INTO items VALUES (1,'pen'),(1,'book'),(2,'cup');
        """)
        totals = db.execute("""
            SELECT sum(amount), sum(DISTINCT amount), count(*)
            FROM orders JOIN items ON orders.id = items.order_id
        """).fetchone()
        self.assertEqual(totals, (150, 50, 3))
        self.assertEqual(db.execute("SELECT sum(amount) FROM orders").fetchone()[0], 100)

    def test_csv_schema(self):
        def amount(data):
            rows = csv.DictReader(io.StringIO(data))
            if sorted(rows.fieldnames or []) != ["amount", "id"]:
                raise ValueError("unexpected headers")
            return sum(int(row["amount"]) for row in rows)

        self.assertEqual(amount("id,amount\n1,50"), amount("amount,id\n50,1"))
        for bad in ("id\n1", "id,id\n1,50", "amount,id,tax\n50,1,5"):
            with self.assertRaises(ValueError):
                amount(bad)


if __name__ == "__main__":
    unittest.main()
