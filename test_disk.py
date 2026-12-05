import unittest
from unittest.mock import patch

from disk_monitor import check_disk_usage


class TestDiskMonitor(unittest.TestCase):

    @patch("disk_monitor.shutil.disk_usage")
    def test_healthy_disk(self, mock_disk):

        mock_disk.return_value = (
            100 * 1024**3,
            50 * 1024**3,
            50 * 1024**3
        )

        result = check_disk_usage()

        self.assertEqual(result["status"], "HEALTHY")

    @patch("disk_monitor.shutil.disk_usage")
    def test_warning_disk(self, mock_disk):

        mock_disk.return_value = (
            100 * 1024**3,
            90 * 1024**3,
            10 * 1024**3
        )

        result = check_disk_usage()

        self.assertEqual(result["status"], "WARNING")

    @patch("disk_monitor.shutil.disk_usage")
    def test_critical_disk(self, mock_disk):

        mock_disk.return_value = (
            100 * 1024**3,
            97 * 1024**3,
            3 * 1024**3
        )

        result = check_disk_usage()

        self.assertEqual(result["status"], "CRITICAL")


if __name__ == "__main__":
    unittest.main()