#!/usr/bin/env python3
"""완료된 동일 PID 표본의 RSS 증가율과 연속 상승 경보를 기록한다."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path
import sys

from summarize import positive_int, read_capture


def assess(samples, uptimes, threshold, consecutive):
    """실제 경과 시간 기준 증가율. 하락/정체는 연속 카운터를 초기화한다."""
    if not samples or len(samples) != len(uptimes):
        raise ValueError("sample/clock mismatch")
    if threshold <= 0 or consecutive <= 0:
        raise ValueError("positive thresholds required")
    rows = []
    streak = 0
    for i, sample in enumerate(samples):
        rate = None
        state = "BASELINE"
        if i:
            elapsed = uptimes[i] - uptimes[i - 1]
            if elapsed <= 0:
                raise ValueError("clock must strictly increase")
            rate = Decimal(sample["rss_kib"] - samples[i - 1]["rss_kib"]) / elapsed
            streak = streak + 1 if rate >= threshold else 0
            state = "WARNING" if streak >= consecutive else ("GROWTH" if streak else "NORMAL")
        rows.append({**sample, "uptime_seconds": uptimes[i],
                     "rss_growth_kib_per_sec": "NA" if rate is None else f"{rate:.2f}",
                     "consecutive_intervals": streak, "status": state})
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture_dir", type=Path)
    parser.add_argument("growth_kib_per_sec")
    parser.add_argument("consecutive_intervals")
    args = parser.parse_args(argv)
    try:
        threshold = positive_int(args.growth_kib_per_sec, "growth_kib_per_sec")
        consecutive = positive_int(args.consecutive_intervals, "consecutive_intervals")
        conditions, samples = read_capture(args.capture_dir)
        # 시계 보정 영향을 받는 UTC 간격 대신 검증된 단조 증가 /proc/uptime을 사용한다.
        if conditions.get("clock_log_version") != "1":
            raise ValueError("monitor requires versioned clock.log")
        with (args.capture_dir / "clock.log").open(encoding="utf-8", newline="") as stream:
            uptimes = [Decimal(row["uptime_seconds"]) for row in csv.DictReader(stream, delimiter="\t")]
        rows = assess(samples, uptimes, threshold, consecutive)
        fields = ("time_utc", "pid", "process_start_ticks", "uptime_seconds", "rss_kib",
                  "cpu_interval_percent", "rss_growth_kib_per_sec", "consecutive_intervals", "status",
                  "threshold_kib_per_sec", "required_intervals")
        # 원본을 수정하지 않으며 기존 monitor.log도 덮지 않는다.
        with (args.capture_dir / "monitor.log").open("x", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", extrasaction="ignore")
            writer.writeheader()
            for row in rows:
                writer.writerow({**row, "cpu_interval_percent": "NA" if row["cpu_interval_percent"] is None else row["cpu_interval_percent"],
                                 "threshold_kib_per_sec": threshold, "required_intervals": consecutive})
        alerts = [row for row in rows if row["status"] == "WARNING"]
        # 최초 경보 또는 회복 후 다시 발생한 경보만 표준 오류로 보낸다.
        for row in alerts:
            if row["consecutive_intervals"] == consecutive:
                print(f'WARNING: PID={row["pid"]} {row["time_utc"]} RSS growth {row["rss_growth_kib_per_sec"]} KiB/s; {consecutive} consecutive intervals', file=sys.stderr)
        if alerts:
            outcome = "WARNING"
        elif len(rows) < consecutive + 1:
            outcome = "INSUFFICIENT_SAMPLES"
        elif conditions["collector_status"] != "sample_limit":
            outcome = "PARTIAL_CAPTURE"
        else:
            outcome = "NO_WARNING"
        print(f'{outcome}: PID={conditions["pid"]} samples={len(rows)} collector_status={conditions["collector_status"]}; monitor.log saved')
        # 경보는 누수 확정이 아니다. 성공적인 수집/평가와 경보 여부를 구분한다.
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
