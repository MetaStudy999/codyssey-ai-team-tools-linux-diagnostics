#!/usr/bin/env bash
# B4-2 입문자용 실행기: 기존 격리 시험기를 자원 제한이 있는 사용자 systemd 단위로 호출한다.
# 제공 바이너리 직접 실행, 권한 상승, 운영 서비스 중단 또는 자동 재시도는 하지 않는다.
set -u -o pipefail
umask 077

usage() {
  cat <<'USAGE'
Usage: bash scripts/run-app.sh CASE [--monitor PATH] [--evidence-root EXISTING_DIR]
       bash scripts/run-app.sh check [--monitor PATH] [--evidence-root EXISTING_DIR]
       bash scripts/run-app.sh --help

CASE:
  boot / boot-min                       정상 시작 확인
  oom-before / oom-after                메모리 비교
  cpu-before / cpu-after / cpu-after-tty CPU 설정 비교
  cpu-80-threads / cpu-100-threads      스레드별 CPU 관측
  deadlock-before / deadlock-after      멀티스레드 비교
  deadlock-before-low / deadlock-after-low CPU 30% 고정 교착 비교
  check                                실행하지 않고 사전 조건만 검사

기본 B4-1 관제 파일: 저장소 형제 폴더 codyssey-ai-team-tools-linux-monitor/bin/monitor.sh
기본 결과 위치: 사용자 HOME 아래 새 b42-CASE.XXXXXXXX 폴더 (기존 폴더 덮어쓰기 없음)
일반 사용자 Linux, systemd --user, cgroup v2, Bubblewrap, 제공 ZIP이 필요합니다.
USAGE
}

fail() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }
bad_args() { usage >&2; exit 2; }

if [[ $# == 1 && $1 == --help ]]; then usage; exit 0; fi
(( $# >= 1 )) || bad_args
scenario=$1; shift
case "$scenario" in
  check|boot|boot-min|oom-before|oom-after|cpu-before|cpu-after|cpu-after-tty|cpu-80-threads|cpu-100-threads|deadlock-before|deadlock-after|deadlock-before-low|deadlock-after-low) ;;
  *) bad_args ;;
esac

# 호출 위치에 관계없이 저장소 루트를 계산한다.
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P) || fail '저장소 경로를 확인하지 못했습니다.'
monitor="$repo/../codyssey-ai-team-tools-linux-monitor/bin/monitor.sh"
evidence_root=${HOME:-}
monitor_set=false root_set=false
while (( $# )); do
  (( $# >= 2 )) || bad_args
  [[ -n $2 && $2 != --* ]] || bad_args
  case "$1" in
    --monitor) [[ $monitor_set == false ]] || bad_args; monitor=$2; monitor_set=true ;;
    --evidence-root) [[ $root_set == false ]] || bad_args; evidence_root=$2; root_set=true ;;
    *) bad_args ;;
  esac
  shift 2
done

# 호스트의 권한·도구·파일을 읽기 전용으로 확인한다. 실제 제한 검사는 기존 시험기가 다시 한다.
[[ $(uname -s) == Linux && $EUID -ne 0 ]] || fail '일반 Linux 사용자로 실행하세요. sudo는 사용하지 마세요.'
for command_name in systemd-run systemctl bwrap unzip realpath mktemp timeout tee sha256sum ip ss file stat grep; do
  command -v "$command_name" >/dev/null || fail "필수 도구가 없습니다: $command_name"
done
[[ -f $repo/tests/diagnostics-live.sh && -r $repo/tests/diagnostics-live.sh ]] || fail '기존 격리 시험기가 없습니다.'
[[ -f $repo/agent-app-leak.zip && -r $repo/agent-app-leak.zip ]] || fail '제공 파일 agent-app-leak.zip이 저장소 루트에 없습니다.'
monitor=$(realpath -e -- "$monitor") || fail 'B4-1 monitor.sh 경로를 찾지 못했습니다. --monitor PATH로 지정하세요.'
[[ -f $monitor && -x $monitor ]] || fail 'B4-1 monitor.sh는 실행 가능한 일반 파일이어야 합니다.'
[[ -n $evidence_root ]] || fail '결과 폴더를 --evidence-root로 지정하세요.'
evidence_root=$(realpath -e -- "$evidence_root") || fail '결과 상위 폴더가 존재하지 않습니다.'
[[ -d $evidence_root && -w $evidence_root && -x $evidence_root ]] || fail '결과 상위 폴더에 쓰기 권한이 없습니다.'
# 원시 로그는 기본적으로 저장소 바깥에 보존한다. 저장소 안은 기존 Git 무시 폴더만 허용한다.
case "$evidence_root/" in
  "$repo/run-results/"*) ;;
  "$repo/"*) fail '저장소 안에 원시 로그를 보존하려면 기존 run-results/ 폴더를 사용하세요.' ;;
esac
[[ $(stat -fc %T /sys/fs/cgroup 2>/dev/null) == cgroup2fs ]] || fail 'cgroup v2를 사용할 수 없습니다.'
systemctl --user show-environment >/dev/null 2>&1 || fail '사용자 systemd 세션을 사용할 수 없습니다. 안전을 위해 실행하지 않습니다.'
unzip -tq "$repo/agent-app-leak.zip" >/dev/null || fail '제공 ZIP 무결성 검사 실패. 실행하지 않습니다.'
printf 'OK: 사전 조건 확인 (실제 자원 제한·네임스페이스 검사 및 부트는 별도)\n'
if [[ $scenario == check ]]; then printf 'NOT_VERIFIED: app boot (check는 실행하지 않음)\n'; exit 0; fi

# 매 실행마다 별도 경로를 생성하고, 시험기에서 만들 하위 디렉터리는 미리 만들지 않는다.
run_dir=$(mktemp -d -- "$evidence_root/b42-$scenario.XXXXXXXX") || fail '새 결과 폴더를 만들지 못했습니다.'
capture="$run_dir/$scenario"
printf 'EVIDENCE_DIR=%s\n' "$run_dir"
printf 'CASE=%s\nCAPTURE_DIR=%s\n' "$scenario" "$capture"

# systemd 단위에서 기존 시험기가 CPU/메모리/스왑/태스크 제한을 재검사하고 bwrap으로 격리한다.
# 실패해도 일반 호스트에서 직접 실행하지 않으며 운영 4-1 서비스에는 아무 변경도 하지 않는다.
systemd-run --user --wait --pipe --collect --quiet \
  --property=CPUQuota=100% --property=MemoryMax=768M --property=MemorySwapMax=0 \
  --property=TasksMax=48 --property=RuntimeMaxSec=90s --property=TimeoutStopSec=5s \
  --property=KillMode=control-group --property=LimitFSIZE=16777216 \
  /bin/bash "$repo/tests/diagnostics-live.sh" "$scenario" "$monitor" "$capture" 2>&1 | tee "$run_dir/launcher.log"
pipeline_status=("${PIPESTATUS[@]}")
unit_rc=${pipeline_status[0]} log_rc=${pipeline_status[1]}

# 부트 시험은 시험기 종료 0만으로 성공 처리하지 않는다. 실제 부트 관측·정리 증거를 확인한다.
status=CAPTURE_COMPLETE exit_code=0
conditions="$capture/conditions.txt"

has_pid_evidence() {
  grep -Eq '^listener_pid=[1-9][0-9]*$' "$conditions" &&
    [[ -s $capture/preflight.log && -s $capture/console.log && -s $capture/listener.during &&
       -s $capture/pid-samples/samples.log && -s $capture/monitor/monitor.log ]]
}

if (( unit_rc != 0 )); then
  status=UNIT_FAILED; exit_code=$unit_rc
elif (( log_rc != 0 )); then
  status=LOG_WRITE_FAILED; exit_code=1
elif [[ ! -f $conditions ]] || ! grep -Fxq "case=$scenario" "$conditions" ||
     ! grep -Fxq 'cleanup=PASS' "$conditions" || ! grep -Fxq 'harness_exit_code=0' "$conditions" ||
     [[ ! -f $capture/listener.after || -s $capture/listener.after ]]; then
  status=CAPTURE_NOT_VERIFIED; exit_code=1
elif [[ $scenario == boot || $scenario == boot-min ]]; then
  if grep -Fxq 'end_reason=boot_observed' "$conditions" && has_pid_evidence; then
    status=BOOT_OBSERVED
  else
    status=BOOT_NOT_VERIFIED; exit_code=1
  fi
elif ! has_pid_evidence; then
  status=CAPTURE_NOT_VERIFIED; exit_code=1
fi

# 수집 성공은 장애 원인 확정 또는 공식 평가 PASS가 아니다.
printf 'case=%s\nunit_exit_code=%s\nlog_exit_code=%s\nlauncher_status=%s\nlauncher_exit_code=%s\n' \
  "$scenario" "$unit_rc" "$log_rc" "$status" "$exit_code" > "$run_dir/launcher-status.txt" || fail '실행 상태 기록 실패'
printf 'RESULT=%s (exit=%s)\n' "$status" "$exit_code"
printf '결과 확인: %s\n' "$run_dir/launcher-status.txt"
exit "$exit_code"
