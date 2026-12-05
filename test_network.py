import unittest
from unittest.mock import patch

from network_monitor import check_tcp_connection


class TestNetworkMonitor(unittest.TestCase):

    @patch("network_monitor.socket.create_connection")
    def test_available_service(self, mock_connection):

        mock_connection.return_value.__enter__ = lambda s: s
        mock_connection.return_value.__exit__ = lambda *args: None

        result = check_tcp_connection("google.com", 443)

        self.assertEqual(result["status"], "AVAILABLE")

    @patch("network_monitor.socket.create_connection")
    def test_unavailable_service(self, mock_connection):

        mock_connection.side_effect = OSError("Connection refused")

        result = check_tcp_connection("localhost", 9999)

        self.assertEqual(result["status"], "UNAVAILABLE")


if __name__ == "__main__":
    unittest.main()