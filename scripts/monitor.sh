#!/usr/bin/env bash
# B4-2: 대상 PID 하나의 RSS 증가를 조사한다. B4-1의 호스트 관제와 별개다.
set -euo pipefail
export LC_ALL=C TZ=UTC

usage() {
  printf '%s\n' 'Usage: bash scripts/monitor.sh PID NEW_DIR [SAMPLE_COUNT [INTERVAL_SECONDS [GROWTH_KIB_PER_SEC [CONSECUTIVE_INTERVALS]]]]'
}

if [[ ${1:-} == --help && $# == 1 ]]; then usage; exit 0; fi
if (( $# < 2 || $# > 6 )); then usage >&2; exit 2; fi
pid=$1 out=$2 count=${3:-10} interval=${4:-1} growth=${5:-1024} consecutive=${6:-3}
# 관측 횟수·간격은 최대 999, 경보는 양의 정수만 허용한다. 입력 오류 시 수집하지 않는다.
if [[ ! $growth =~ ^[1-9][0-9]{0,8}$ || ! $consecutive =~ ^[1-9][0-9]{0,2}$ ]]; then
  usage >&2; exit 2
fi
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
command -v python3 >/dev/null || { printf 'ERROR: python3 is required\n' >&2; exit 1; }
umask 077
# 기존 수집기의 소유자·PID 시작 틱 검증과 새 폴더 생성 규칙을 그대로 사용한다.
bash "$repo/scripts/diagnostics.sh" collect "$pid" "$out" "$count" "$interval"
# 수집된 ps RSS(KiB), /proc/uptime(초), 구간 CPU(%)로 증가율·연속 경보를 기록한다.
# 경보는 이 유한 관측 창이 끝난 뒤 출력되며, 앱을 종료하거나 설정을 바꾸지 않는다.
python3 "$repo/src/analysis/monitor_alerts.py" "$out" "$growth" "$consecutive"
