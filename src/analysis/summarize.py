#!/usr/bin/env python3
"""종료된 진단 수집 폴더에서 증거를 변경하지 않고 표와 요약을 만든다."""

import argparse
import csv
from datetime import datetime
from decimal import Decimal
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
CLOCK_HEADER = ["time_utc", "pid", "uptime_seconds"]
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
    required = {"pid", "process_start_ticks", "samples_written", "collector_status"}
    wanted = required | {"sample_limit", "clock_log_version"}
    for line in path.read_text(encoding="utf-8").splitlines():
        name, sep, value = line.partition("=")
        if sep and name in wanted:
            if name in values:
                raise ValueError(f"duplicate condition: {name}")
            values[name] = value
    if not required <= values.keys():
        raise ValueError("missing required conditions; did the collector finish?")
    if values["collector_status"] not in {"sample_limit", "target_unavailable_or_changed"}:
        raise ValueError("capture did not finish in a supported state")
    positive_int(values["pid"], "pid")
    positive_int(values["process_start_ticks"], "process_start_ticks", allow_zero=True)
    count = positive_int(values["samples_written"], "samples_written")
    if "sample_limit" in values:
        limit = positive_int(values["sample_limit"], "sample_limit")
        # 수집 목표까지 도달한 경우와 대상이 일찍 종료된 경우를 구분한다.
        if count > limit or (values["collector_status"] == "sample_limit" and count != limit):
            raise ValueError("sample limit mismatch")
        if values["collector_status"] == "target_unavailable_or_changed" and count >= limit:
            raise ValueError("early stop must occur before the sample limit")
    if "clock_log_version" in values:
        if values["clock_log_version"] != "1":
            raise ValueError("unsupported clock log version")
        if "sample_limit" not in values:
            raise ValueError("clock log capture requires sample_limit")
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


def validate_clock(path, samples, conditions):
    """새 수집 로그의 실제 경과 시간을 검증한다. 과거 수집은 파일이 없어도 읽는다."""
    if "clock_log_version" not in conditions and not path.exists():
        return False
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        if next(reader, None) != CLOCK_HEADER:
            raise ValueError("invalid clock log header")
        rows = list(reader)
    if len(rows) != len(samples):
        raise ValueError("clock sample count mismatch")
    previous = None
    for row, sample in zip(rows, samples):
        if len(row) != 3 or row[0] != sample["time_utc"] or row[1] != conditions["pid"]:
            raise ValueError("clock timestamp or PID mismatch")
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", row[2]):
            raise ValueError("invalid clock uptime")
        uptime = Decimal(row[2])
        if previous is not None and uptime <= previous:
            raise ValueError("clock uptime must strictly increase")
        previous = uptime
    return True


def warn_utc_order(samples, clock_verified):
    """UTC 보정과 중복은 숨기지 않고 경고한다. 실제 수집 순서는 그대로 보존한다."""
    times = [row["time_utc"] for row in samples]
    duplicate = len(set(times)) != len(times)
    reversed_time = any(current < before for before, current in zip(times, times[1:]))
    if duplicate or reversed_time:
        issues = ", ".join(name for name, present in
                           (("duplicate UTC timestamp", duplicate), ("reversed UTC timestamp", reversed_time))
                           if present)
        clock = "monotonic uptime verified" if clock_verified else "legacy capture: uptime not verified"
        print(f"WARNING: {issues}; acquisition order retained; {clock}", file=sys.stderr)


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
    clock_verified = validate_clock(directory / "clock.log", samples, conditions)
    warn_utc_order(samples, clock_verified)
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


def cpu_text(samples):
    """관측 구간 CPU 시계열을 읽기 전용 텍스트 막대로 표현한다."""
    measurements = [row["cpu_interval_percent"] for row in samples
                    if row["cpu_interval_percent"] is not None]
    peak = max(measurements, default=0)
    lines = ["PID interval CPU (%): 100% = one logical CPU",
             f"Scale: observed peak {peak:.2f}% = 30 characters" if measurements and peak > 0
             else "Scale: no positive interval CPU sample"]
    for sample in samples:
        value = sample["cpu_interval_percent"]
        if value is None:
            lines.append(f'{sample["time_utc"]} NA (not measured)')
            continue
        width = round(30 * (value / peak)) if peak > 0 else 0
        lines.append(f'{sample["time_utc"]} {value:.2f}% |{"#" * width}')
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture_dir", type=Path, help="완료된 collect 출력 폴더")
    parser.add_argument("--format", choices=("json", "csv", "cpu-text"), default="json")
    args = parser.parse_args(argv)
    try:
        conditions, samples = read_capture(args.capture_dir)
        if args.format == "csv":
            writer = csv.DictWriter(sys.stdout, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows({key: "NA" if value is None else value
                              for key, value in row.items()} for row in samples)
        elif args.format == "cpu-text":
            print(cpu_text(samples))
        else:
            print(json.dumps(summarize(conditions, samples), indent=2, allow_nan=False))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
