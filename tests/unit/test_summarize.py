"""장애 앱이 아닌 인공 로그로 분석기의 정상·오류 동작을 검증한다."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "analysis"))
import summarize


class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)
        self.write("conditions.txt", "pid=123\nprocess_start_ticks=45\n"
                   "samples_written=2\ncollector_status=sample_limit\n")
        self.write("cpu.log", "time_utc\tpid\tcpu_percent_interval\n"
                   "2026-12-12T00:00:00Z\t123\tNA\n"
                   "2026-12-12T00:00:01Z\t123\t150.00\n")
        header = "PID PPID STARTED STAT %CPU RSS ELAPSED COMMAND"
        self.write("samples.log", f"[2026-12-12T00:00:00Z] PID=123\n{header}\n"
                   "123 1 Sat Dec 12 00:00:00 2026 S 0.0 20 00:01 worker name\n"
                   f"[2026-12-12T00:00:01Z] PID=123\n{header}\n"
                   "123 1 Sat Dec 12 00:00:00 2026 Sl+ 12.5 40 00:02 worker name\n")

    def write(self, name, data):
        (self.path / name).write_text(data, encoding="utf-8")

    def replace(self, name, old, new):
        p = self.path / name
        self.write(name, p.read_text(encoding="utf-8").replace(old, new))

    def test_summary_keeps_units_and_na(self):
        conditions, rows = summarize.read_capture(self.path)
        result = summarize.summarize(conditions, rows)
        self.assertIsNone(rows[0]["cpu_interval_percent"])
        self.assertEqual(result["rss_max_kib"], 40)
        self.assertEqual(result["cpu_interval_max_percent"], 150.0)
        self.assertEqual(result["diagnosis"], "NOT_DETERMINED")

    def test_csv_preserves_na_and_does_not_expose_command(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(summarize.main([str(self.path), "--format", "csv"]), 0)
        self.assertIn(",NA", output.getvalue())
        self.assertNotIn("worker name", output.getvalue())

    def test_reject_wrong_pid(self):
        self.replace("cpu.log", "\t123\t150", "\t124\t150")
        with self.assertRaisesRegex(ValueError, "PID mismatch"):
            summarize.read_capture(self.path)

    def test_reject_wrong_timestamp(self):
        self.replace("cpu.log", "00:00:01Z", "00:00:02Z")
        with self.assertRaisesRegex(ValueError, "timestamp mismatch"):
            summarize.read_capture(self.path)

    def test_reject_incomplete_capture(self):
        self.replace("conditions.txt", "samples_written=2", "samples_written=3")
        with self.assertRaisesRegex(ValueError, "count mismatch"):
            summarize.read_capture(self.path)

    def test_reject_invalid_number(self):
        self.replace("cpu.log", "150.00", "NaN")
        with self.assertRaisesRegex(ValueError, "CPU percentage"):
            summarize.read_capture(self.path)

    def test_reject_baseline_as_measurement(self):
        self.replace("cpu.log", "\tNA", "\t0.00")
        with self.assertRaisesRegex(ValueError, "first interval"):
            summarize.read_capture(self.path)

    def test_reject_failed_collector(self):
        self.replace("conditions.txt", "sample_limit", "ps_failed")
        with self.assertRaisesRegex(ValueError, "supported state"):
            summarize.read_capture(self.path)

    def test_sample_limit_mismatch(self):
        self.write("conditions.txt", "pid=123\nprocess_start_ticks=45\n"
                   "samples_written=2\ncollector_status=sample_limit\nsample_limit=3\n")
        with self.assertRaisesRegex(ValueError, "sample limit mismatch"):
            summarize.read_capture(self.path)

    def test_early_exit_with_remaining_samples(self):
        self.write("conditions.txt", "pid=123\nprocess_start_ticks=45\n"
                   "samples_written=2\ncollector_status=target_unavailable_or_changed\nsample_limit=3\n")
        conditions, rows = summarize.read_capture(self.path)
        self.assertEqual(len(rows), 2)
        self.assertEqual(conditions["collector_status"], "target_unavailable_or_changed")

    def test_early_exit_at_limit_rejected(self):
        self.write("conditions.txt", "pid=123\nprocess_start_ticks=45\n"
                   "samples_written=2\ncollector_status=target_unavailable_or_changed\nsample_limit=2\n")
        with self.assertRaisesRegex(ValueError, "early stop"):
            summarize.read_capture(self.path)

    def clock_capture(self):
        self.write("conditions.txt", "pid=123\nprocess_start_ticks=45\n"
                   "samples_written=2\ncollector_status=sample_limit\nsample_limit=2\nclock_log_version=1\n")
        self.write("clock.log", "time_utc\tpid\tuptime_seconds\n"
                   "2026-12-12T00:00:00Z\t123\t25.10\n"
                   "2026-12-12T00:00:01Z\t123\t26.10\n")

    def test_clock_capture_normal(self):
        self.clock_capture()
        _, rows = summarize.read_capture(self.path)
        self.assertEqual(len(rows), 2)

    def test_missing_clock_log_rejected(self):
        self.clock_capture()
        (self.path / "clock.log").unlink()
        with self.assertRaises(OSError):
            summarize.read_capture(self.path)

    def test_clock_uptime_reversal_rejected(self):
        self.clock_capture()
        self.replace("clock.log", "26.10", "24.10")
        with self.assertRaisesRegex(ValueError, "strictly increase"):
            summarize.read_capture(self.path)

    def test_clock_pid_mismatch_rejected(self):
        self.clock_capture()
        self.replace("clock.log", "\t123\t26.10", "\t124\t26.10")
        with self.assertRaisesRegex(ValueError, "clock timestamp or PID mismatch"):
            summarize.read_capture(self.path)

    def test_clock_incomplete_rejected(self):
        self.clock_capture()
        self.write("clock.log", "\n".join((self.path / "clock.log").read_text().splitlines()[:2]) + "\n")
        with self.assertRaisesRegex(ValueError, "clock sample count mismatch"):
            summarize.read_capture(self.path)

    def test_utc_duplicate_warns_with_valid_uptime(self):
        self.clock_capture()
        for name in ("samples.log", "cpu.log", "clock.log"):
            self.replace(name, "00:00:01Z", "00:00:00Z")
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            _, rows = summarize.read_capture(self.path)
        self.assertEqual(len(rows), 2)
        self.assertIn("duplicate UTC timestamp", stderr.getvalue())
        self.assertIn("monotonic uptime verified", stderr.getvalue())

    def test_legacy_utc_reversal_warns_and_retains_order(self):
        for name in ("samples.log", "cpu.log"):
            self.replace(name, "00:00:00Z", "00:00:02Z")
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            _, rows = summarize.read_capture(self.path)
        self.assertGreater(rows[0]["time_utc"], rows[1]["time_utc"])
        self.assertIn("reversed UTC timestamp", stderr.getvalue())
        self.assertIn("uptime not verified", stderr.getvalue())

    def test_cpu_text_preserves_na_and_multicore_peak(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(summarize.main([str(self.path), "--format", "cpu-text"]), 0)
        text = output.getvalue()
        self.assertIn("100% = one logical CPU", text)
        self.assertIn("NA (not measured)", text)
        self.assertIn("150.00% |" + "#" * 30, text)
        self.assertNotIn("worker name", text)

    def test_cpu_text_zero(self):
        self.replace("cpu.log", "150.00", "0.00")
        _, rows = summarize.read_capture(self.path)
        text = summarize.cpu_text(rows)
        self.assertIn("no positive interval CPU sample", text)
        self.assertIn("0.00% |", text)
        self.assertNotIn("#", text)

    def test_one_sample_has_no_interval_peak(self):
        self.replace("conditions.txt", "samples_written=2", "samples_written=1")
        self.write("cpu.log", "\n".join((self.path / "cpu.log").read_text().splitlines()[:2]) + "\n")
        self.write("samples.log", "\n".join((self.path / "samples.log").read_text().splitlines()[:3]) + "\n")
        conditions, rows = summarize.read_capture(self.path)
        self.assertIsNone(summarize.summarize(conditions, rows)["cpu_interval_max_percent"])


if __name__ == "__main__":
    unittest.main()
