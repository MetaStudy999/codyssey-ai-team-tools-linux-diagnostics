#!/usr/bin/env bash
# Local tool checks. The supplied binary is inspected as data and never started.
set -euo pipefail
export LC_ALL=C

repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
diagnostics=(bash "$repo/scripts/diagnostics.sh")
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT

check() {
  local label=$1 expected_status=$2 expected_line=$3 output status=0
  shift 3
  output=$("$@" 2>&1) || status=$?
  if [[ $status != "$expected_status" || $output != *"$expected_line"* ]]; then
    printf 'FAIL %s (exit %s, expected %s)\n%s\n' "$label" "$status" "$expected_status" "$output" >&2
    exit 1
  fi
  printf 'PASS %s\n' "$label"
}

case "$(uname -m)" in
  x86_64) member=agent-leak-app-x86 ;;
  aarch64|arm64) member=agent-leak-app-arm64 ;;
  *) printf 'Unsupported smoke-test platform\n' >&2; exit 2 ;;
esac
app=$work/$member
unzip -p "$repo/agent-app-leak.zip" "$member" > "$app"
chmod u+x "$app"
export AGENT_HOME=$work/home AGENT_PORT=15034 MEMORY_LIMIT=50 CPU_MAX_OCCUPY=10 MULTI_THREAD_ENABLE=false
export AGENT_UPLOAD_DIR=$AGENT_HOME/upload_files AGENT_KEY_PATH=$AGENT_HOME/api_keys AGENT_LOG_DIR=$AGENT_HOME/logs
mkdir -p -- "$AGENT_UPLOAD_DIR" "$AGENT_KEY_PATH" "$AGENT_LOG_DIR"
printf '%s\n' agent_api_key_test > "$AGENT_KEY_PATH/secret.key"

check 'preflight lower limits' 0 'NOT_VERIFIED: application boot and bind' "${diagnostics[@]}" preflight "$app"
check 'preflight upper limits' 0 'OK: static configuration' env MEMORY_LIMIT=512 CPU_MAX_OCCUPY=100 \
  MULTI_THREAD_ENABLE=yes "${diagnostics[@]}" preflight "$app"
check 'preflight invalid port' 1 'AGENT_PORT must be 15034' env AGENT_PORT=15035 "${diagnostics[@]}" preflight "$app"
check 'preflight invalid memory' 1 'MEMORY_LIMIT must be an integer' env MEMORY_LIMIT=49 "${diagnostics[@]}" preflight "$app"
check 'preflight invalid CPU' 1 'CPU_MAX_OCCUPY must be an integer' env CPU_MAX_OCCUPY=101 "${diagnostics[@]}" preflight "$app"
check 'preflight invalid thread mode' 1 'MULTI_THREAD_ENABLE must be' env MULTI_THREAD_ENABLE=maybe "${diagnostics[@]}" preflight "$app"
check 'preflight missing logs directory' 1 'AGENT_LOG_DIR must be' env AGENT_LOG_DIR="$work/missing" "${diagnostics[@]}" preflight "$app"
printf '%s\n' wrong-key > "$AGENT_KEY_PATH/secret.key"
check 'preflight invalid key' 1 'secret.key does not match' "${diagnostics[@]}" preflight "$app"
printf '%s' agent_api_key_test > "$AGENT_KEY_PATH/secret.key"
printf '#!/bin/sh\n' > "$work/not-elf"
chmod u+x "$work/not-elf"
check 'preflight wrong executable format' 1 'APP is not a matching Linux ELF' "${diagnostics[@]}" preflight "$work/not-elf"
check 'preflight key without newline and boolean alias' 0 'OK: static configuration' env MULTI_THREAD_ENABLE=0 \
  "${diagnostics[@]}" preflight "$app"

check 'collector invalid PID' 2 'Usage:' "${diagnostics[@]}" collect 0 "$work/invalid"
check 'collector refuses an existing output directory' 1 'File exists' "${diagnostics[@]}" collect "$$" "$work"

# Non-faulting fixture. Use only the PID of our own sleep process.
sleep 4 &
target=$!
check 'collector stable target' 0 'Collected 2 samples' "${diagnostics[@]}" collect "$target" "$work/stable" 2 1
grep -qx 'collector_status=sample_limit' "$work/stable/conditions.txt"
grep -qx 'samples_written=2' "$work/stable/conditions.txt"
grep -Fxq "pid=$target" "$work/stable/conditions.txt"
awk -F '\t' -v pid="$target" '
  NR == 2 { baseline = ($2 == pid && $3 == "NA") }
  NR == 3 { sampled = ($2 == pid && $3 ~ /^[0-9]+\.[0-9][0-9]$/) }
  END { exit !(NR == 3 && baseline && sampled) }
' "$work/stable/cpu.log"
grep -q 'RSS' "$work/stable/samples.log"
grep -q 'LWP' "$work/stable/threads.log"
printf 'PASS collector file contents and interval CPU\n'

check 'collector stops after target exits' 0 'target_unavailable_or_changed' "${diagnostics[@]}" collect "$target" "$work/ended" 6 1
wait "$target"
grep -qx 'collector_status=target_unavailable_or_changed' "$work/ended/conditions.txt"
check 'collector refuses a finished PID' 1 'PID must be live and owned' "${diagnostics[@]}" collect "$target" "$work/no-pid"
