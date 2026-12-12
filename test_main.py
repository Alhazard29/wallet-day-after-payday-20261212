"""Tests for the wallet-payday entry writer."""

import tempfile
import unittest
from pathlib import Path

from main import ENTRY_LINE, write_entry


class EntryLineTests(unittest.TestCase):
    def test_line_is_non_empty_and_within_limit(self):
        self.assertTrue(ENTRY_LINE.strip())
        self.assertLessEqual(len(ENTRY_LINE), 200)

    def test_line_is_one_line_in_wallet_voice(self):
        self.assertNotIn("\n", ENTRY_LINE)
        # First-person wallet voice: the wallet paid, and now holds $9.
        self.assertIn("I'd paid", ENTRY_LINE)
        self.assertIn("I hold $9", ENTRY_LINE)
        self.assertIn("Payday was yesterday", ENTRY_LINE)

    def test_write_entry_writes_identical_bytes(self):
        expected = (ENTRY_LINE + "\n").encode("utf-8")
        with tempfile.TemporaryDirectory() as tmp:
            first = Path(tmp) / "nested" / "entry.txt"
            second = Path(tmp) / "entry.txt"
            write_entry(first)
            write_entry(second)
            self.assertEqual(first.read_bytes(), expected)
            self.assertEqual(second.read_bytes(), expected)


if __name__ == "__main__":
    unittest.main()
