#!/usr/bin/env bash
# 장애를 유발하지 않는 실제 Linux sleep PID로 기존 CLI와 분석기를 연결한다.
set -euo pipefail
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
work=$(mktemp -d)
target=
cleanup() {
  if [[ -n $target ]]; then wait "$target" 2>/dev/null || true; fi
  rm -r -- "$work"
}
trap cleanup EXIT
diagnostics=(bash "$repo/scripts/diagnostics.sh")
sleep 4 &
target=$!
"${diagnostics[@]}" collect "$target" "$work/capture" 2 1
python3 "$repo/src/analysis/summarize.py" "$work/capture" > "$work/summary.json"
python3 "$repo/src/analysis/summarize.py" "$work/capture" --format csv > "$work/samples.csv"
python3 "$repo/src/analysis/summarize.py" "$work/capture" --format cpu-text > "$work/cpu.txt"
python3 - "$work" "$target" <<'PY'
import csv
from decimal import Decimal
import json
from pathlib import Path
import sys
p = Path(sys.argv[1])
result = json.loads((p / "summary.json").read_text())
with (p / "samples.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
assert result["pid"] == int(sys.argv[2])
assert result["sample_count"] == len(rows) == 2
assert result["collector_status"] == "sample_limit"
assert result["diagnosis"] == "NOT_DETERMINED"
assert rows[0]["cpu_interval_percent"] == "NA"
assert float(rows[1]["cpu_interval_percent"]) >= 0
assert int(rows[0]["rss_kib"]) >= 0
with (p / "capture" / "clock.log").open(newline="") as stream:
    clock = list(csv.DictReader(stream, delimiter="\t"))
assert len(clock) == 2
assert [row["time_utc"] for row in clock] == [row["time_utc"] for row in rows]
assert all(row["pid"] == str(sys.argv[2]) for row in clock)
assert Decimal(clock[1]["uptime_seconds"]) > Decimal(clock[0]["uptime_seconds"])
assert "NA (not measured)" in (p / "cpu.txt").read_text()
print("PASS real benign PID capture, clock, CSV, JSON and CPU text summary")
PY
status=0
"${diagnostics[@]}" collect 0 "$work/invalid" > "$work/invalid.log" 2>&1 || status=$?
[[ $status == 2 && ! -e $work/invalid ]]
printf 'PASS invalid PID rejected\n'
status=0
cp "$work/capture/conditions.txt" "$work/original-conditions.txt"
"${diagnostics[@]}" collect "$$" "$work/capture" > "$work/duplicate.log" 2>&1 || status=$?
[[ $status == 1 ]]
grep -q 'File exists' "$work/duplicate.log"
cmp "$work/original-conditions.txt" "$work/capture/conditions.txt"
printf 'PASS existing evidence folder not overwritten\n'

# 새 B4-2 monitor.sh는 일반 sleep PID만 관측한다. 제공 앱은 실행하지 않는다.
bash -n "$repo/scripts/monitor.sh"
monitor=(bash "$repo/scripts/monitor.sh")
"${monitor[@]}" --help | grep -q 'Usage: bash scripts/monitor.sh'
sleep 4 &
target=$!
"${monitor[@]}" "$target" "$work/monitor" 2 1 999999999 1
python3 - "$work/monitor" "$target" <<'PY'
import csv
from pathlib import Path
import sys
p = Path(sys.argv[1])
with (p / 'monitor.log').open(newline='') as stream:
    rows = list(csv.DictReader(stream, delimiter='\t'))
assert len(rows) == 2 and all(r['pid'] == sys.argv[2] for r in rows)
assert rows[0]['status'] == 'BASELINE' and rows[0]['rss_growth_kib_per_sec'] == 'NA'
assert rows[1]['status'] == 'NORMAL' and rows[1]['required_intervals'] == '1'
print('PASS monitor benign PID capture and RSS threshold log')
PY
status=0
"${monitor[@]}" "$target" "$work/invalid-monitor" 2 1 0 1 > "$work/monitor-error" 2>&1 || status=$?
[[ $status == 2 && ! -e $work/invalid-monitor ]]
printf 'PASS monitor invalid threshold rejected before capture\n'
cp "$work/monitor/monitor.log" "$work/monitor-original.log"
status=0
"${monitor[@]}" "$$" "$work/monitor" 2 1 > "$work/monitor-duplicate" 2>&1 || status=$?
[[ $status == 1 ]]
cmp "$work/monitor-original.log" "$work/monitor/monitor.log"
printf 'PASS monitor existing evidence not overwritten\n'
