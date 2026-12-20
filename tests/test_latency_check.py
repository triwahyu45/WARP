"""Offline unit tests."""
from pathlib import Path
import sys
import unittest
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from contextlib import redirect_stdout
from io import StringIO
import json
from unittest.mock import patch

import latency_check

BASE = ["--encode-ms", "5", "--net-ms", "4", "--decode-ms", "3"]


class LatencyTests(unittest.TestCase):
    def run_cli(self, *args):
        output = StringIO()
        with redirect_stdout(output):
            code = latency_check.main([*BASE, *args, "--json"])
        return code, json.loads(output.getvalue())

    def test_budget_boundaries_and_glass_to_glass_estimate(self):
        for time, expected in ((10, "SMOOTH"), (10.01, "TIGHT"), (20, "TIGHT"), (20.01, "LAGGY")):
            with self.subTest(time=time):
                report = latency_check.estimate(100, time, 0, 0, 12)
                self.assertEqual(report["frame_budget_ms"], 10)
                self.assertAlmostEqual(report["glass_to_glass_ms"], time + 10)
                self.assertEqual(report["verdict"], expected)
                self.assertEqual(report["bandwidth_check"], "LOW")

    def test_offline_default(self):
        with patch.object(latency_check.socket, "getaddrinfo") as resolve:
            with patch.object(latency_check.socket, "create_connection") as connect:
                code, report = self.run_cli()
        resolve.assert_not_called()
        connect.assert_not_called()
        self.assertEqual(code, 0)
        self.assertEqual(report["verdict"], "SMOOTH")
        self.assertAlmostEqual(report["frame_budget_ms"], 1000 / 60)

    def test_probe_is_single_timed_connection_and_closed(self):
        ipv6 = latency_check.socket.AF_INET6
        stream = latency_check.socket.SOCK_STREAM
        addresses = [(ipv6, stream, 0, "", ("::1", 443, 0, 0)),
                     (ipv6, stream, 0, "", ("::2", 443, 0, 0))]
        with patch.object(latency_check.socket, "getaddrinfo", return_value=addresses):
            with patch.object(latency_check.socket, "create_connection") as connect:
                with patch.object(latency_check, "perf_counter", side_effect=[10, 10.025]):
                    code, report = self.run_cli("--probe", "[::1]:443")
        connect.assert_called_once_with(("::1", 443), timeout=2)
        connect.return_value.__exit__.assert_called_once()
        self.assertEqual(code, 0)
        self.assertEqual(report["tcp_connect_ms"], 25)

    def test_probe_timeout_keeps_budget_report(self):
        addresses = [(latency_check.socket.AF_INET, latency_check.socket.SOCK_STREAM,
                      0, "", ("192.0.2.1", 443))]
        with patch.object(latency_check.socket, "getaddrinfo", return_value=addresses):
            with patch.object(latency_check.socket, "create_connection", side_effect=TimeoutError):
                code, report = self.run_cli("--probe", "example.invalid:443")
        self.assertEqual(code, 1)
        self.assertIn("probe_error", report)
        self.assertEqual(report["pipeline_ms"], 12)

    def test_invalid_fps(self):
        with patch.object(latency_check.socket, "create_connection") as connect:
            self.assertEqual(self.run_cli("--fps", "0", "--probe", "example.invalid:443")[0], 1)
        connect.assert_not_called()
