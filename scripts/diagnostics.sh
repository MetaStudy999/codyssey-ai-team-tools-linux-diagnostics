#!/usr/bin/env bash
# Check B4-2 configuration or collect read-only observations of an existing PID.
set -u -o pipefail
export LC_ALL=C TZ=UTC

# 사용법: 명령 및 인자 오류는 종료 코드 2로 구분한다.
usage() {
  printf '%s\n' 'Usage: bash scripts/diagnostics.sh preflight APP' \
    '       bash scripts/diagnostics.sh collect PID NEW_DIR [SAMPLE_COUNT [INTERVAL_SECONDS]]' >&2
  return 2
}

fail() {
  printf 'ERROR: %s\n' "$*" >&2
  return 1
}

# 설정값 경계 검사: 10진 정수 범위만 허용한다.
in_range() {
  [[ $1 =~ ^\+?0*([0-9]{1,3})$ ]] && (( 10#${BASH_REMATCH[1]} >= $2 && 10#${BASH_REMATCH[1]} <= $3 ))
}

# 실행 전 점검: 앱을 시작하거나 포트를 점유하지 않고 읽기만 수행한다.
preflight() {
  local app=$1 home=${AGENT_HOME:-} upload=${AGENT_UPLOAD_DIR:-} keys=${AGENT_KEY_PATH:-}
  local logs=${AGENT_LOG_DIR:-} threads=${MULTI_THREAD_ENABLE:-} format architecture port listeners
  local -a tables=(/proc/net/tcp)

  [[ $(uname -s) == Linux && $EUID -ne 0 ]] || { fail 'A non-root Linux account is required'; return 1; }
  [[ -n $home && -d $home ]] || { fail 'AGENT_HOME must be an existing directory'; return 1; }
  [[ -d $upload && $upload -ef "$home/upload_files" ]] || { fail 'AGENT_UPLOAD_DIR must point to AGENT_HOME/upload_files'; return 1; }
  [[ -d $keys && $keys -ef "$home/api_keys" ]] || { fail 'AGENT_KEY_PATH must point to AGENT_HOME/api_keys'; return 1; }
  [[ -d $logs && -w $logs && -x $logs ]] || { fail 'AGENT_LOG_DIR must be writable and searchable'; return 1; }
  [[ ${AGENT_PORT:-} == 15034 ]] || { fail 'AGENT_PORT must be 15034'; return 1; }
  in_range "${MEMORY_LIMIT:-}" 50 512 || { fail 'MEMORY_LIMIT must be an integer from 50 to 512'; return 1; }
  in_range "${CPU_MAX_OCCUPY:-}" 10 100 || { fail 'CPU_MAX_OCCUPY must be an integer from 10 to 100'; return 1; }
  case "${threads,,}" in
    true|false|1|0|yes|no) ;;
    *) fail 'MULTI_THREAD_ENABLE must be true/false, 1/0, or yes/no'; return 1 ;;
  esac
  [[ -f $keys/secret.key && -r $keys/secret.key ]] || { fail 'A readable secret.key is required'; return 1; }
  if ! cmp -s -- "$keys/secret.key" <(printf '%s\n' agent_api_key_test) &&
     ! cmp -s -- "$keys/secret.key" <(printf '%s' agent_api_key_test); then
    fail 'secret.key does not match the required test key'
    return 1
  fi

  [[ -f $app && -x $app ]] || { fail 'APP must be an executable file'; return 1; }
  format=$(file -bL -- "$app") || return 1
  case "$(uname -m)" in
    x86_64) architecture='x86-64' ;;
    aarch64|arm64) architecture='ARM aarch64' ;;
    *) fail 'No supplied binary for this architecture'; return 1 ;;
  esac
  [[ $format == ELF* && $format == *executable* && $format == *"$architecture"* ]] ||
    { fail 'APP is not a matching Linux ELF executable'; return 1; }

  # Inspect LISTEN sockets in the current network namespace without binding a port.
  printf -v port '%04X' 15034
  if [[ -e /proc/net/tcp6 ]]; then tables+=(/proc/net/tcp6); fi
  listeners=$(awk -v suffix=":$port" '$4 == "0A" && $2 ~ suffix "$" { print 1 }' "${tables[@]}") ||
    { fail 'Cannot inspect TCP listeners'; return 1; }
  [[ -z $listeners ]] || { fail 'A TCP listener is already using port 15034'; return 1; }
  printf '%s\n' 'OK: static configuration and executable checked' \
    'OK: no TCP listener observed on 15034 in this network namespace' \
    'NOT_VERIFIED: application boot and bind'
}

# 동일 사용자 PID의 시작 시각과 CPU 누적 틱을 읽는다. PID 재사용 구분에도 사용한다.
read_process_stat() {
  local pid=$1 line
  local -a fields
  [[ -O /proc/$pid ]] || return 1
  line=$(cat "/proc/$pid/stat" 2>/dev/null) || return 1
  # The parenthesized comm can contain spaces and parentheses. Field 3 follows its last closing parenthesis.
  read -r -a fields <<< "${line##*) }"
  [[ ${fields[19]:-} =~ ^[0-9]+$ && ${fields[11]:-} =~ ^[0-9]+$ && ${fields[12]:-} =~ ^[0-9]+$ ]] || return 1
  [[ ${fields[0]} != Z && ${fields[0]} != X ]] || return 1
  process_start=${fields[19]}
  process_cpu_ticks=$(( fields[11] + fields[12] ))
}

# 동일 프로세스 관측: 원본 ps·스레드·구간 CPU 로그를 새 디렉터리에 보존한다.
collect() {
  local pid=$1 out=$2 count=${3:-10} interval=${4:-1}
  local process_start process_cpu_ticks start ticks_per_second system
  local time uptime previous_uptime='' previous_ticks=0 cpu sample threads sample_ok status=sample_limit items=0
  [[ $pid =~ ^[1-9][0-9]{0,9}$ && -n $out ]] || { usage; return 2; }
  [[ $count =~ ^[1-9][0-9]{0,2}$ && $interval =~ ^[1-9][0-9]{0,2}$ ]] || { usage; return 2; }
  read_process_stat "$pid" || { fail 'PID must be live and owned by the current user'; return 1; }
  start=$process_start
  ticks_per_second=$(getconf CLK_TCK) || return 1
  [[ $ticks_per_second =~ ^[1-9][0-9]*$ ]] || { fail 'Cannot determine clock ticks per second'; return 1; }
  system=$(uname -srmo) || return 1

  umask 077
  mkdir -- "$out" || return 1
  printf 'pid=%s\nprocess_start_ticks=%s\nclock_ticks_per_second=%s\nsample_limit=%s\ninterval_seconds=%s\nclock_log_version=1\nsystem=%s\n' \
    "$pid" "$start" "$ticks_per_second" "$count" "$interval" "$system" > "$out/conditions.txt" || return 1
  printf 'time_utc\tpid\tcpu_percent_interval\n' > "$out/cpu.log" || return 1
  # 벽시계가 보정되어도 실제 경과 시간을 검증할 수 있도록 별도 파일에 보존한다.
  printf 'time_utc\tpid\tuptime_seconds\n' > "$out/clock.log" || return 1

  for (( items=0; items<count; items++ )); do
    time=$(date '+%FT%TZ') || return 1
    sample_ok=true
    sample=$(ps -p "$pid" -o pid,ppid,lstart,stat,%cpu,rss,etime,comm) || sample_ok=false # -p: 대상 PID, -o: 열 선택, %cpu: 수명 평균, rss: 물리 메모리 KiB.
    threads=$(ps -L -p "$pid" -o pid,lwp,stat,wchan:32,comm) || sample_ok=false # -L: 스레드별 표시, lwp: 스레드 ID, stat: 상태, wchan:32: 커널 대기 위치 최대 너비 32(스택 아님).
    if ! read_process_stat "$pid" || [[ $process_start != "$start" ]]; then
      status=target_unavailable_or_changed
      break
    fi
    if [[ $sample_ok == false ]]; then
      status=ps_failed
      break
    fi
    read -r uptime _ < /proc/uptime || return 1 # 실제 경과 시간: UTC 시계 보정으로 인한 계산 오류 방지.
    cpu=NA
    if [[ -n $previous_uptime ]]; then # CPU 누적 틱 차이 / CLK_TCK / 실제 경과 초 × 100: 논리 코어 하나 기준.
      cpu=$(awk -v old_time="$previous_uptime" -v new_time="$uptime" \
        -v ticks="$((process_cpu_ticks - previous_ticks))" -v hz="$ticks_per_second" 'BEGIN {
          if (new_time > old_time && ticks >= 0) printf "%.2f", 100*ticks/hz/(new_time-old_time)
          else print "NA"
        }') || return 1
    fi
    printf '[%s] PID=%s\n%s\n' "$time" "$pid" "$sample" >> "$out/samples.log" || return 1
    printf '[%s] PID=%s\n%s\n' "$time" "$pid" "$threads" >> "$out/threads.log" || return 1
    printf '%s\t%s\t%s\n' "$time" "$pid" "$cpu" >> "$out/cpu.log" || return 1
    printf '%s\t%s\t%s\n' "$time" "$pid" "$uptime" >> "$out/clock.log" || return 1
    previous_uptime=$uptime
    previous_ticks=$process_cpu_ticks
    if (( items + 1 < count )); then sleep "$interval" || return 1; fi
  done

  time=$(date '+%FT%TZ') || return 1
  printf 'collector_finished_utc=%s\ncollector_status=%s\nsamples_written=%s\n' \
    "$time" "$status" "$items" >> "$out/conditions.txt" || return 1
  if [[ $status == ps_failed ]] || (( items == 0 )); then
    fail "Capture incomplete: $status ($items samples)"
    return 1
  fi
  printf 'Collected %s samples for PID %s (%s) in %s\n' "$items" "$pid" "$status" "$out"
}

case "${1:-}" in
  preflight) if [[ $# == 2 ]]; then preflight "$2"; else usage; fi ;;
  collect) if (( $# >= 3 && $# <= 5 )); then shift; collect "$@"; else usage; fi ;;
  *) usage ;;
esac
