"""인공 표본으로 경보 산식 및 경계를 시험한다. 앱 장애 재현은 아니다."""
from decimal import Decimal
import contextlib
import csv
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "analysis"))
from monitor_alerts import assess, main


class MonitorAlertTests(unittest.TestCase):
    def run_samples(self, rss, elapsed, threshold=100, consecutive=2):
        return assess([{"rss_kib": r} for r in rss], [Decimal(str(x)) for x in elapsed], threshold, consecutive)

    def test_exact_threshold_and_consecutive(self):
        rows = self.run_samples([100, 200, 300, 400], [0, 1, 2, 3])
        self.assertEqual([r["status"] for r in rows], ["BASELINE", "GROWTH", "WARNING", "WARNING"])
        self.assertEqual(rows[0]["rss_growth_kib_per_sec"], "NA")

    def test_elapsed_seconds_not_configured_interval(self):
        rows = self.run_samples([100, 300, 500], [0, 2, 4])
        self.assertEqual(rows[2]["status"], "WARNING")
        self.assertEqual(rows[2]["rss_growth_kib_per_sec"], "100.00")

    def test_drop_resets_streak(self):
        rows = self.run_samples([100, 200, 199, 299, 399], [0, 1, 2, 3, 4])
        self.assertEqual([r["status"] for r in rows], ["BASELINE", "GROWTH", "NORMAL", "GROWTH", "WARNING"])

    def test_plateau_and_below_threshold(self):
        rows = self.run_samples([100, 199, 199, 198], [0, 1, 2, 3])
        self.assertTrue(all(r["status"] == "NORMAL" for r in rows[1:]))

    def test_one_sample_is_baseline(self):
        self.assertEqual(self.run_samples([100], [0])[0]["status"], "BASELINE")

    def test_reject_non_monotonic_clock(self):
        with self.assertRaises(ValueError):
            self.run_samples([100, 200], [1, 1])

    def test_reject_invalid_threshold(self):
        with self.assertRaises(ValueError):
            self.run_samples([100], [0], threshold=0)

    def test_reject_clock_count_mismatch(self):
        with self.assertRaises(ValueError):
            self.run_samples([100, 200], [0])


class MonitorLogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)
        self.write('conditions.txt', 'pid=123\nprocess_start_ticks=45\nsamples_written=3\n'
                   'collector_status=sample_limit\nsample_limit=3\nclock_log_version=1\n')
        cpu = 'time_utc\tpid\tcpu_percent_interval\n'
        clock = 'time_utc\tpid\tuptime_seconds\n'
        process = ''
        for i, rss in enumerate([100, 200, 300]):
            stamp = f'2026-12-17T00:00:0{i}Z'
            cpu += f'{stamp}\t123\t' + ('NA' if i == 0 else '0.00') + '\n'
            clock += f'{stamp}\t123\t{i + 20}.00\n'
            process += (f'[{stamp}] PID=123\nPID PPID STARTED STAT %CPU RSS ELAPSED COMMAND\n'
                        f'123 1 Thu Dec 17 00:00:00 2026 S 0.0 {rss} 00:01 fixture\n')
        self.write('cpu.log', cpu)
        self.write('clock.log', clock)
        self.write('samples.log', process)

    def write(self, name, value):
        (self.path / name).write_text(value, encoding='utf-8')

    def invoke(self, limit='100', count='2'):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([str(self.path), limit, count])
        return code, out.getvalue(), err.getvalue()

    def test_warning_persisted_and_reported(self):
        code, out, err = self.invoke()
        self.assertEqual(code, 0)
        self.assertIn('WARNING: PID=123', out)
        self.assertIn('WARNING: PID=123', err)
        with (self.path / 'monitor.log').open(newline='') as stream:
            rows = list(csv.DictReader(stream, delimiter='\t'))
        self.assertEqual([row['status'] for row in rows], ['BASELINE', 'GROWTH', 'WARNING'])
        self.assertEqual(rows[-1]['threshold_kib_per_sec'], '100')
        self.assertEqual(rows[-1]['process_start_ticks'], '45')

    def test_existing_log_not_overwritten(self):
        self.write('monitor.log', 'preserve me\n')
        self.assertEqual(self.invoke()[0], 1)
        self.assertEqual((self.path / 'monitor.log').read_text(), 'preserve me\n')

    def test_insufficient_samples(self):
        code, out, err = self.invoke(count='3')
        self.assertEqual(code, 0)
        self.assertIn('INSUFFICIENT_SAMPLES', out)
        self.assertNotIn('WARNING:', err)

    def test_clock_missing_does_not_write_log(self):
        (self.path / 'clock.log').unlink()
        self.assertEqual(self.invoke()[0], 1)
        self.assertFalse((self.path / 'monitor.log').exists())

    def test_early_stop_without_warning_is_partial(self):
        self.write('conditions.txt', 'pid=123\nprocess_start_ticks=45\nsamples_written=3\n'
                   'collector_status=target_unavailable_or_changed\nsample_limit=4\nclock_log_version=1\n')
        code, out, _ = self.invoke(limit='101')
        self.assertEqual(code, 0)
        self.assertIn('PARTIAL_CAPTURE', out)
