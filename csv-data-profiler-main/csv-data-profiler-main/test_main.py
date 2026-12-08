import tempfile
import unittest
from pathlib import Path
from profiler import profile


class ProfilerTests(unittest.TestCase):
    def test_sample(self):
        result = profile(Path(__file__).with_name("sample.csv"))
        self.assertEqual(result["rows"], 3)
        self.assertEqual(result["columns"]["score"]["missing"], 1)
        self.assertEqual(result["columns"]["score"]["mean"], 85)
        self.assertNotIn("mean", result["columns"]["name"])

    def test_bad_row(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.csv"
            path.write_text("a,b\n1\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                profile(path)
