#!/usr/bin/env python3
"""종료된 진단 수집 폴더에서 증거를 변경하지 않고 표와 요약을 만든다."""

import argparse
import csv
from datetime import datetime
import json
import math
from pathlib import Path
import re
import sys

COLUMNS = (
    "time_utc", "pid", "process_start_ticks", "process_state",
    "rss_kib", "cpu_lifetime_percent", "cpu_interval_percent",
)
MARKER = re.compile(r"^\[(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\] PID=([1-9]\d*)$")
CPU_HEADER = ["time_utc", "pid", "cpu_percent_interval"]
PS_HEADER = ["PID", "PPID", "STARTED", "STAT", "%CPU", "RSS", "ELAPSED", "COMMAND"]


def positive_int(value, name, *, allow_zero=False):
    """빈 값, 음수, 비정상 형식을 거부한다."""
    if not re.fullmatch(r"[0-9]+", value):
        raise ValueError(f"{name}: expected a non-negative integer")
    result = int(value)
    if not allow_zero and result == 0:
        raise ValueError(f"{name}: expected a positive integer")
    return result


def percentage(value, *, allow_na=False):
    """CPU는 한 코어가 100%이므로 여러 코어에서는 100을 초과할 수 있다."""
    if allow_na and value == "NA":
        return None
    try:
        result = float(value)
    except ValueError as exc:
        raise ValueError("invalid CPU percentage") from exc
    if not math.isfinite(result) or result < 0:
        raise ValueError("invalid CPU percentage")
    return result


def read_conditions(path):
    """비밀이나 임의 환경변수는 반환하지 않고 필요한 수집 필드만 읽는다."""
    values = {}
    wanted = {"pid", "process_start_ticks", "samples_written", "collector_status"}
    for line in path.read_text(encoding="utf-8").splitlines():
        name, sep, value = line.partition("=")
        if sep and name in wanted:
            if name in values:
                raise ValueError(f"duplicate condition: {name}")
            values[name] = value
    if wanted != values.keys():
        raise ValueError("missing required conditions; did the collector finish?")
    if values["collector_status"] not in {"sample_limit", "target_unavailable_or_changed"}:
        raise ValueError("capture did not finish in a supported state")
    positive_int(values["pid"], "pid")
    positive_int(values["process_start_ticks"], "process_start_ticks", allow_zero=True)
    positive_int(values["samples_written"], "samples_written")
    return values


def read_process_samples(path):
    """기존 ps 출력에서 PID, 상태, RSS 및 생존 기간 평균 CPU를 추출한다."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) % 3:
        raise ValueError("incomplete process sample block")
    records = []
    for index in range(0, len(lines), 3):
        marker = MARKER.fullmatch(lines[index])
        if not marker or lines[index + 1].split() != PS_HEADER:
            raise ValueError("invalid process sample header")
        stamp, pid = marker.groups()
        datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ")
        # lstart는 C 로캘에서 요일·월·일·시각·연도의 다섯 필드다.
        fields = lines[index + 2].split(maxsplit=11)
        if len(fields) != 12 or fields[0] != pid:
            raise ValueError("sample PID mismatch or malformed ps row")
        if not re.fullmatch(r"[A-Za-z][A-Za-z<+NLsl]*", fields[7]):
            raise ValueError("invalid process state")
        records.append({
            "time_utc": stamp,
            "pid": int(pid),
            "process_state": fields[7],
            "rss_kib": positive_int(fields[9], "rss_kib", allow_zero=True),
            "cpu_lifetime_percent": percentage(fields[8]),
        })
    return records


def read_capture(directory):
    """동일한 PID·순서·UTC 시각을 대조해 두 로그를 결합한다."""
    directory = Path(directory)
    conditions = read_conditions(directory / "conditions.txt")
    samples = read_process_samples(directory / "samples.log")
    with (directory / "cpu.log").open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        if next(reader, None) != CPU_HEADER:
            raise ValueError("invalid interval CPU header")
        cpu_rows = list(reader)
    count = int(conditions["samples_written"])
    if len(samples) != count or len(cpu_rows) != count:
        raise ValueError("sample count mismatch")
    for index, (sample, row) in enumerate(zip(samples, cpu_rows)):
        if len(row) != 3 or sample["time_utc"] != row[0]:
            raise ValueError("CPU timestamp mismatch or malformed row")
        if row[1] != conditions["pid"] or sample["pid"] != int(conditions["pid"]):
            raise ValueError("CPU or process PID mismatch")
        interval = percentage(row[2], allow_na=True)
        if index == 0 and interval is not None:
            raise ValueError("first interval CPU sample must be NA")
        sample["process_start_ticks"] = int(conditions["process_start_ticks"])
        sample["cpu_interval_percent"] = interval
    return conditions, samples


def summarize(conditions, samples):
    """측정치를 요약하되 장애 발생 여부나 근본 원인은 추론하지 않는다."""
    rss = [row["rss_kib"] for row in samples]
    cpu = [row["cpu_interval_percent"] for row in samples
           if row["cpu_interval_percent"] is not None]
    return {
        "schema_version": 1,
        "pid": int(conditions["pid"]),
        "process_start_ticks": int(conditions["process_start_ticks"]),
        "collector_status": conditions["collector_status"],
        "sample_count": len(samples),
        "first_time_utc": samples[0]["time_utc"],
        "last_time_utc": samples[-1]["time_utc"],
        "rss_first_kib": rss[0],
        "rss_last_kib": rss[-1],
        "rss_max_kib": max(rss),
        "cpu_interval_sample_count": len(cpu),
        "cpu_interval_max_percent": max(cpu) if cpu else None,
        "diagnosis": "NOT_DETERMINED",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture_dir", type=Path, help="완료된 collect 출력 폴더")
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    args = parser.parse_args(argv)
    try:
        conditions, samples = read_capture(args.capture_dir)
        if args.format == "csv":
            writer = csv.DictWriter(sys.stdout, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows({key: "NA" if value is None else value
                              for key, value in row.items()} for row in samples)
        else:
            print(json.dumps(summarize(conditions, samples), indent=2, allow_nan=False))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
