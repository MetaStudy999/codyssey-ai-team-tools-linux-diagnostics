#!/usr/bin/env bash
# 입문자용 B4-2 관제 진입점. 기존 수집기와 분석기는 변경하지 않는다.
set -euo pipefail
umask 077

usage() {
  cat <<'USAGE'
사용법 (Ubuntu 일반 사용자):
  bash scripts/run-monitor.sh                   실행 중인 앱 자동 찾기
  bash scripts/run-monitor.sh --practice        안전한 연습 (실제 장애 없음)
  bash scripts/run-monitor.sh --pid PID         여러 앱 중 하나 지정
  bash scripts/run-monitor.sh --case oom-before 격리된 메모리 장애 실습
  bash scripts/run-monitor.sh --help
--case: oom-before, oom-after, cpu-before, cpu-after, deadlock-before, deadlock-after
실행 중인 앱은 종료하지 않으며 기존 관제 로그를 덮어쓰지 않습니다.
USAGE
}

fail() { printf '오류: %s\n' "$*" >&2; exit 1; }
bad_args() { usage >&2; exit 2; }

mode=auto
pid=
scenario=
case ${1:-} in
  '') [[ $# == 0 ]] || bad_args ;;
  --help) [[ $# == 1 ]] || bad_args; usage; exit 0 ;;
  --practice) [[ $# == 1 ]] || bad_args; mode=practice ;;
  --pid)
    [[ $# == 2 && $2 =~ ^[1-9][0-9]{0,9}$ ]] || bad_args
    mode=manual; pid=$2 ;;
  --case)
    [[ $# == 2 ]] || bad_args
    case "$2" in
      oom-before|oom-after|cpu-before|cpu-after|deadlock-before|deadlock-after) ;;
      *) bad_args ;;
    esac
    mode=case; scenario=$2 ;;
  *) bad_args ;;
esac

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)
[[ $(uname -s) == Linux && $EUID -ne 0 ]] || fail 'Ubuntu 등 Linux의 일반 계정에서 실행하세요. sudo는 사용하지 마세요.'
for tool in bash python3 ps readlink mktemp awk; do
  command -v "$tool" >/dev/null || fail "필요한 도구가 없습니다: $tool"
done
[[ -n ${HOME:-} && -d $HOME && -w $HOME ]] || fail 'HOME에 결과를 저장할 수 없습니다.'

# 명령줄의 문자열이 아니라 실제 실행 파일 이름과 소유자를 확인한다.
is_app() {
  local executable
  [[ -O /proc/$1 ]] || return 1
  executable=$(readlink -- "/proc/$1/exe" 2>/dev/null) || return 1
  case "${executable##*/}" in
    agent-leak-app|agent-leak-app-x86|agent-leak-app-arm64) return 0 ;;
    *) return 1 ;;
  esac
}

if [[ $mode == auto ]]; then
  printf '[1/3] 실행 중인 장애 앱을 찾습니다.\n'
  candidates=()
  owned_pids=$(ps -u "$EUID" -o pid=) || fail '프로세스 목록을 읽지 못했습니다.'
  while read -r candidate; do
    [[ $candidate =~ ^[1-9][0-9]*$ ]] || continue
    if is_app "$candidate"; then candidates+=("$candidate"); fi
  done <<< "$owned_pids"
  if (( ${#candidates[@]} == 0 )); then
    printf '실행 중인 장애 앱이 없습니다 (또는 현재 계정/공간에서 볼 수 없습니다).\n'
    printf '먼저 안전하게 연습하려면: bash scripts/run-monitor.sh --practice\n'
    printf '격리된 메모리 장애 실습: bash scripts/run-monitor.sh --case oom-before\n'
    exit 1
  fi
  if (( ${#candidates[@]} > 1 )); then
    printf '장애 앱이 여러 개입니다. 자동 선택하지 않습니다. 하나의 PID를 골라 실행하세요.\n'
    for candidate in "${candidates[@]}"; do
      printf '  bash scripts/run-monitor.sh --pid %s\n' "$candidate"
    done
    exit 1
  fi
  pid=${candidates[0]}
elif [[ $mode == manual ]]; then
  printf '[1/3] 지정한 장애 앱을 확인합니다.\n'
elif [[ $mode == practice ]]; then
  printf '[1/3] 안전한 연습을 시작합니다. sleep은 실제 장애 앱이 아닙니다.\n'
else
  printf '[1/3] 기존 자원 제한/격리 실행기로 %s 실습을 준비합니다.\n' "$scenario"
fi

if [[ $mode == auto || $mode == manual ]]; then
  is_app "$pid" || fail '현재 사용자 소유의 실행 중인 장애 앱 PID가 아닙니다.'
fi

run_dir=$(mktemp -d -- "$HOME/b42-monitor.XXXXXXXX")
printf '결과 폴더: %s\n' "$run_dir"
capture="$run_dir/pid-monitor"
if [[ $mode == case ]]; then
  # 기존 격리 실행기는 자체 검증/정리를 수행한다. 실패하면 우회 실행하지 않는다.
  printf '[2/3] 격리 실습 중입니다. 완료될 때까지 기다려 주세요.\n'
  bash "$repo/scripts/run-app.sh" "$scenario" --evidence-root "$run_dir"
  shopt -s nullglob
  captures=("$run_dir"/b42-"$scenario".*/"$scenario"/pid-samples)
  (( ${#captures[@]} == 1 )) && [[ -d ${captures[0]} ]] || fail 'PID 관제 결과를 찾지 못했습니다.'
  capture=${captures[0]}
  python3 "$repo/src/analysis/monitor_alerts.py" "$capture" 1024 3
else
  count=10
  if [[ $mode == practice ]]; then
    sleep 6 &
    pid=$!
    # 자신이 시작한 연습 프로세스만 자연 종료까지 기다린다.
    trap 'wait "$pid" 2>/dev/null || true' EXIT
    count=4
    printf 'PRACTICE_ONLY\n' > "$run_dir/practice.txt"
  fi
  printf '[2/3] PID %s 관제 시작: 최대 %s회, 1초 간격\n' "$pid" "$count"
  bash "$repo/scripts/monitor.sh" "$pid" "$capture" "$count" 1 1024 3
fi

printf '\n[3/3] 관제 결과 (UTC 시각, 메모리 KiB, CPU 사용률 %% 및 증가율 KiB/s)\n'
awk -F '\t' 'NR==1 {printf "%-20s %12s %10s %12s %s\n","UTC","RSS(KiB)","CPU(%)","RSS KiB/s","STATUS"; next}
  {printf "%-20s %12s %10s %12s %s\n",$1,$5,$6,$7,$9}' "$capture/monitor.log"
printf 'BASELINE: 첫 측정 / NORMAL: 증가 기준 미만 / GROWTH: 증가 중 / WARNING: 연속 증가 경보\n'
printf 'NA: 이전 측정값 없음. WARNING은 누수 확정 또는 자동 종료를 뜻하지 않습니다.\n'
printf '원본 로그: %s\n' "$capture/monitor.log"
printf 'MONITOR_LOG=%s\n' "$capture/monitor.log"
