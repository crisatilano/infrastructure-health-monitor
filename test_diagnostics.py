
import unittest

from diagnostics import generate_diagnostics


class TestDiagnostics(unittest.TestCase):

    def test_healthy_system(self):

        disk = {
            "status": "HEALTHY",
            "usage_percent": 50.0
        }

        network = [
            {"host": "google.com", "port": 443, "status": "AVAILABLE"}
        ]

        result = generate_diagnostics(disk, network)

        self.assertEqual(result["overall_status"], "HEALTHY")
        self.assertEqual(result["issue_count"], 0)
        self.assertEqual(result["critical_count"], 0)
        self.assertEqual(result["warning_count"], 0)
        self.assertEqual(len(result["findings"]), 0)

    def test_disk_warning(self):

        disk = {
            "status": "WARNING",
            "usage_percent": 90.0
        }

        network = []

        result = generate_diagnostics(disk, network)

        self.assertEqual(result["overall_status"], "WARNING")
        self.assertEqual(result["issue_count"], 1)
        self.assertEqual(result["warning_count"], 1)

    def test_disk_critical(self):

        disk = {
            "status": "CRITICAL",
            "usage_percent": 97.0
        }

        network = []

        result = generate_diagnostics(disk, network)

        self.assertEqual(result["overall_status"], "CRITICAL")
        self.assertEqual(result["issue_count"], 1)
        self.assertEqual(result["critical_count"], 1)

    def test_network_failure(self):

        disk = {
            "status": "HEALTHY",
            "usage_percent": 50.0
        }

        network = [
            {"host": "localhost", "port": 9999,
             "status": "UNAVAILABLE"}
        ]

        result = generate_diagnostics(disk, network)

        self.assertEqual(result["overall_status"], "WARNING")
        self.assertEqual(result["issue_count"], 1)
        self.assertEqual(result["warning_count"], 1)
        self.assertEqual(len(result["findings"]), 1)


if __name__ == "__main__":
    unittest.main()
