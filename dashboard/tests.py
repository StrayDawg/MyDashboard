from django.test import TestCase

from dashboard.services.log_reader import _parse_line


class LogParserTests(TestCase):
    def test_json_log_line(self):
        entry = _parse_line('{"timestamp":"2026-01-01T00:00:00Z","level":"ERROR","message":"x"}', "app.log")
        self.assertEqual(entry.level, "ERROR")
        self.assertEqual(entry.source, "app.log")
