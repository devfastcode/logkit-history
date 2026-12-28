import unittest
from logkit import parse_line, at_least, count_by_level, chronological, filter_records, summarize, load_json
from tempfile import TemporaryDirectory
from pathlib import Path

class LogkitTests(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(parse_line("2023-01-01|INFO|ready")["message"], "ready")

    def test_filter_and_count(self):
        rows = [parse_line("2023-01-01|INFO|ready"), parse_line("2023-01-02|ERROR|failed")]
        self.assertEqual(count_by_level(at_least(rows, "ERROR"))["ERROR"], 1)

    def test_time_filter_and_summary(self):
        rows = [parse_line("2026-01-02T00:00:00Z|ERROR|Retry failed"),
                parse_line("2026-01-01T22:00:00-01:00|INFO|ready")]
        self.assertEqual(chronological(rows)[0]["level"], "INFO")
        selected = filter_records(rows, "2026-01-02T00:00:00Z", "retry")
        self.assertEqual(summarize(selected)["total"], 1)

    def test_jsonl_loader(self):
        with TemporaryDirectory() as directory:
            file = Path(directory) / "events.jsonl"
            file.write_text('{"timestamp":"2026-01-01T00:00:00Z","level":"warn","message":"slow"}\n', encoding="utf-8")
            self.assertEqual(load_json(file)[0]["level"], "WARN")

if __name__ == "__main__":
    unittest.main()
