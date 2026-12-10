import hashlib
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = Path("/output/entry.txt")


class EntryTests(unittest.TestCase):
    def setUp(self) -> None:
        subprocess.run([sys.executable, str(ROOT / "main.py")], check=True)
        self.data = OUTPUT.read_bytes()

    def test_utf8_single_line_and_length(self) -> None:
        text = self.data.decode("utf-8")
        self.assertTrue(1 <= len(text.rstrip("\n")) <= 199)
        self.assertEqual(text.count("\n"), 1)
        self.assertTrue(text.endswith("\n"))
        self.assertNotIn("\r", text)

    def test_deterministic_output(self) -> None:
        first = hashlib.sha256(self.data).digest()
        subprocess.run([sys.executable, str(ROOT / "main.py")], check=True)
        second = hashlib.sha256(OUTPUT.read_bytes()).digest()
        self.assertEqual(first, second)

    def test_clear_expired_session_login_relevance(self) -> None:
        text = self.data.decode("utf-8").lower()
        self.assertIn("session", text)
        self.assertIn("expired", text)
        self.assertIn("log in", text)
        self.assertIn("work", text)
        self.assertNotIn("\n\n", text)


if __name__ == "__main__":
    unittest.main()
