import unittest
from logkit import parse_line, at_least, count_by_level

class LogkitTests(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(parse_line("2023-01-01|INFO|ready")["message"], "ready")

    def test_filter_and_count(self):
        rows = [parse_line("2023-01-01|INFO|ready"), parse_line("2023-01-02|ERROR|failed")]
        self.assertEqual(count_by_level(at_least(rows, "ERROR"))["ERROR"], 1)

if __name__ == "__main__":
    unittest.main()
