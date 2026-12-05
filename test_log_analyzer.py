import unittest
import tempfile
from pathlib import Path

from log_analyzer import analyze_logs


class TestLogAnalyzer(unittest.TestCase):

    def analyze_sample(self, log_content):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "test.log"
            log_file.write_text(log_content, encoding="utf-8")
            return analyze_logs(str(log_file))

    def test_log_counts(self):
        log = (
            "INFO - System started\n"
            "WARNING - Memory utilization high\n"
            "ERROR - Network connection failed\n"
            "CRITICAL - Temperature exceeded\n"
            "FAILED - Hardware test failed\n"
        )

        result = self.analyze_sample(log)

        self.assertEqual(result["total_lines"], 5)
        self.assertEqual(result["error_count"], 1)
        self.assertEqual(result["warning_count"], 1)
        self.assertEqual(result["critical_count"], 1)
        self.assertEqual(result["failed_count"], 1)

    def test_keywords_in_messages_are_not_counted(self):
        log = (
            "INFO - No error or failure detected\n"
            "INFO - The critical test passed\n"
            "INFO - Warning threshold not exceeded\n"
        )

        result = self.analyze_sample(log)

        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["warning_count"], 0)
        self.assertEqual(result["critical_count"], 0)
        self.assertEqual(result["failed_count"], 0)
        self.assertEqual(result["overall_status"], "HEALTHY")

    def test_healthy_logs(self):
        log = "INFO - System started\nINFO - Monitoring complete\n"

        result = self.analyze_sample(log)

        self.assertEqual(result["overall_status"], "HEALTHY")

    def test_warning_logs(self):
        log = "WARNING - Memory utilization high\n"

        result = self.analyze_sample(log)

        self.assertEqual(result["overall_status"], "WARNING")

    def test_critical_logs(self):
        log = "ERROR - Service failed\n"

        result = self.analyze_sample(log)

        self.assertEqual(result["overall_status"], "CRITICAL")

    def test_missing_log_file(self):
        with self.assertRaises(FileNotFoundError):
            analyze_logs("file_that_does_not_exist.log")


if __name__ == "__main__":
    unittest.main()