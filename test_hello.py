import subprocess
import sys
import unittest
from pathlib import Path

HELLO_PY = Path(__file__).parent / "hello.py"


class TestHello(unittest.TestCase):
    def test_prints_hello_and_exits_zero(self):
        result = subprocess.run(
            [sys.executable, str(HELLO_PY)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "hello\n")
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()