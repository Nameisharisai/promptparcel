import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLI = Path(__file__).with_name("promptparcel.py").resolve()


class ParcelTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / "a.py").write_bytes("print('नमस्ते')\r\n".encode())

    def cli(self, *args, status=0):
        result = subprocess.run([sys.executable, str(CLI), *args],
                                capture_output=True, cwd=self.root)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_unicode_order_and_duplicates(self):
        (self.root / "b.txt").write_bytes(b"second")
        data = self.cli("a.py", "b.txt", "a.py").decode()
        self.assertEqual(data.count("नमस्ते"), 1)
        self.assertLess(data.index("नमस्ते"), data.index("second"))
        self.assertNotIn("\r", data)

    def test_budget_counts_fences(self):
        n = len(self.cli("a.py"))
        self.assertEqual(len(self.cli("a.py", "--budget", str(n))), n)
        self.assertFalse(self.cli("a.py", "--budget", str(n - 1), status=2))

    def test_no_partial_output(self):
        for name, data in [(".env.local", b"hidden"), ("cert.pem", b"hidden"),
                           ("bad.py", b"API_KEY='dummy'"), ("x", b"\x00"),
                           ("y", b"\xff"), ("z", b"-----BEGIN PRIVATE KEY-----")]:
            with self.subTest(file=name):
                (self.root / name).write_bytes(data)
                self.assertFalse(self.cli("a.py", name, status=2))

    def test_traversal(self):
        self.cli("../outside.txt", status=2)
        self.cli(str(self.root / "a.py"), status=2)

    def test_preview_and_exclusive_write(self):
        dest = self.root / "out.md"
        self.assertFalse(self.cli("a.py", "--preview", "-o", "out.md"))
        self.assertFalse(dest.exists())
        self.cli("a.py", "-o", "out.md")
        self.cli("a.py", "-o", "out.md", status=2)
        self.assertEqual(dest.read_bytes(), self.cli("a.py"))

    def test_nested_markdown(self):
        tick = chr(96)
        (self.root / "doc.md").write_text(tick * 4)
        self.assertIn(tick * 5 + "md", self.cli("doc.md").decode())


if __name__ == "__main__":
    unittest.main()
