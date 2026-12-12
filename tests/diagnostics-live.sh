#!/usr/bin/env bash
# Run one supplied-app case inside a capped cgroup and disposable namespaces.
set -euo pipefail
umask 077

fail() { printf 'ERROR: %s\n' "$*" >&2; exit 1; }
[[ $# == 3 ]] || fail 'Usage: bash tests/diagnostics-live.sh CASE B4_1_MONITOR NEW_EVIDENCE_DIR'
kind=$1
monitor=$(realpath -e -- "$2")
repo=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
[[ -f $monitor && -x $monitor ]] || fail 'B4-1 monitor must be an executable file'

memory=512 cpu=100 threads=false port=15034 duration=60
case "$kind" in
  boot) duration=12 ;;
  boot-min) memory=50; cpu=10; threads=no; duration=12 ;;
  invalid-port) port=15035; duration=8 ;;
  invalid-key|invalid-key-value|invalid-upload|invalid-log) duration=8 ;;
  invalid-memory) memory=49; duration=8 ;;
  invalid-cpu) cpu=101; duration=8 ;;
  invalid-thread) threads=maybe; duration=8 ;;
  oom-before) memory=128 ;;
  oom-after) memory=256 ;;
  cpu-before) cpu=30 ;;
  cpu-after|cpu-after-tty) cpu=80 ;;
  cpu-80-threads) cpu=80 ;;
  cpu-100-threads) cpu=100 ;;
  deadlock-before) threads=true ;;
  deadlock-after) ;;
  deadlock-before-low) threads=true; cpu=30 ;;
  deadlock-after-low) cpu=30 ;;
  *) fail 'Unknown test case' ;;
esac

group=$(awk -F: '$1 == "0" { print $3 }' /proc/self/cgroup)
[[ -n $group && $group != / ]] || fail 'A dedicated cgroup v2 unit is required'
control=/sys/fs/cgroup$group
read -r quota period < "$control/cpu.max"
read -r ram < "$control/memory.max"
read -r swap < "$control/memory.swap.max"
read -r tasks < "$control/pids.max"
[[ $quota =~ ^[0-9]+$ && $period =~ ^[0-9]+$ && $ram =~ ^[0-9]+$ && $tasks =~ ^[0-9]+$ ]] ||
  fail 'CPU, memory and task caps must be finite'
if (( quota <= 0 || quota > period || ram <= 0 || ram > 805306368 || tasks <= 0 || tasks > 48 )) || [[ $swap != 0 ]]; then
  fail 'Require at most 1 CPU, 768 MiB, 48 tasks and zero swap'
fi

case "$(uname -m)" in
  x86_64) arch=x86 ;;
  aarch64|arm64) arch=arm64 ;;
  *) fail 'Unsupported architecture' ;;
esac
member=agent-leak-app-$arch
mkdir -- "$3"
out=$(realpath -e -- "$3")
work=$(mktemp -d)
trap 'rm -r -- "$work"' EXIT
mkdir -p -- "$work/home/api_keys" "$out/app-logs"
if [[ $kind != invalid-upload ]]; then mkdir -- "$work/home/upload_files"; fi
if [[ $kind == invalid-log ]]; then chmod 500 -- "$out/app-logs"; fi
install -d -m 2770 -- "$out/monitor"
unzip -p "$repo/agent-app-leak.zip" "$member" > "$work/home/$member"
chmod 500 -- "$work/home/$member"
# B4-1 checks the resolved executable path and does not need a code change.
ln -s -- "$member" "$work/home/agent-app-linux-$arch"
case "$kind" in
  invalid-key) ;;
  invalid-key-value) printf '%s\n' wrong-test-value > "$work/home/api_keys/secret.key" ;;
  *) printf '%s\n' agent_api_key_test > "$work/home/api_keys/secret.key" ;;
esac
printf '%s\n' 'agent-admin:x:1001:1001:Agent Admin:/srv/agent-app:/bin/bash' > "$work/passwd"
printf '%s\n' 'agent-core:x:1001:agent-admin' > "$work/group"
{
  printf 'case=%s\nstarted_utc=%s\n' "$kind" "$(date -u '+%FT%TZ')"
  printf 'AGENT_PORT=%s\nMEMORY_LIMIT=%s\nCPU_MAX_OCCUPY=%s\nMULTI_THREAD_ENABLE=%s\nobservation_limit_seconds=%s\n' \
    "$port" "$memory" "$cpu" "$threads" "$duration"
  printf 'cpu.max=%s %s\nmemory.max=%s\nmemory.swap.max=%s\npids.max=%s\n' "$quota" "$period" "$ram" "$swap" "$tasks"
  printf 'namespace_host_net=%s\n' "$(readlink /proc/self/ns/net)"
  printf 'app_sha256=%s\nmonitor_sha256=%s\n' "$(sha256sum < "$work/home/$member" | cut -d ' ' -f 1)" \
    "$(sha256sum < "$monitor" | cut -d ' ' -f 1)"
} > "$out/conditions.txt"
cat "$control/memory.events" > "$out/memory.before"
if [[ $kind == cpu-*-threads ]]; then cat "$control/cpu.stat" > "$out/cpu.before"; fi

rc=0
timeout --kill-after=5s "$((duration + 15))s" \
  bwrap --unshare-user --unshare-net --unshare-pid --unshare-ipc --unshare-uts --die-with-parent --new-session \
  --uid 1001 --gid 1001 --clearenv --ro-bind /usr /usr --symlink usr/bin /bin --symlink usr/sbin /sbin \
  --symlink usr/lib /lib --symlink usr/lib64 /lib64 --dev /dev --proc /proc --tmpfs /tmp \
  --ro-bind /etc/alternatives /etc/alternatives --ro-bind "$work/passwd" /etc/passwd --ro-bind "$work/group" /etc/group \
  --bind "$work/home" /srv/agent-app --bind "$out" /evidence --bind "$out/monitor" /var/log/agent-app \
  --ro-bind "$repo/scripts/diagnostics.sh" /input/diagnostics.sh --ro-bind "$monitor" /input/monitor.sh \
  --setenv PATH /usr/sbin:/usr/bin:/sbin:/bin --setenv LC_ALL C --setenv TZ UTC --setenv HOME /srv/agent-app \
  --setenv AGENT_HOME /srv/agent-app --setenv AGENT_UPLOAD_DIR /srv/agent-app/upload_files \
  --setenv AGENT_KEY_PATH /srv/agent-app/api_keys --setenv AGENT_LOG_DIR /evidence/app-logs \
  --setenv AGENT_PORT "$port" --setenv MEMORY_LIMIT "$memory" --setenv CPU_MAX_OCCUPY "$cpu" \
  --setenv MULTI_THREAD_ENABLE "$threads" --chdir /srv/agent-app \
  -- /bin/bash -eu -s -- "$member" "$kind" "$duration" "$(readlink /proc/self/ns/net)" <<'ISOLATED' || rc=$?
app=$AGENT_HOME/$1 kind=$2 duration=$3 host_namespace=$4
out=/evidence
namespace=$(readlink /proc/self/ns/net)
[[ $EUID == 1001 && $namespace != "$host_namespace" ]]
# In a fresh net namespace, loopback should be the only interface.
[[ $(ip -o link show | awk -F ': ' '{print $2}') == lo ]]
printf 'namespace_test_net=%s\nuid=%s\n' "$namespace" "$EUID" >> "$out/conditions.txt"
ss -4 -H -ltn 'sport = :15034' > "$out/listener.before"
[[ ! -s $out/listener.before ]]
case "$kind" in
  invalid-*)
    if bash /input/diagnostics.sh preflight "$app" > "$out/preflight.log" 2>&1; then exit 1; fi ;;
  *) bash /input/diagnostics.sh preflight "$app" > "$out/preflight.log" 2>&1 ;;
esac

runner= listener= collector= watcher= thread_sampler=
stop_app() {
  local pid
  for pid in "$listener" "$runner"; do
    if [[ -n $pid && /proc/$pid/exe -ef $app ]]; then kill -TERM "$pid" 2>/dev/null || true; fi
  done
  sleep 1
  for pid in "$listener" "$runner"; do
    if [[ -n $pid && /proc/$pid/exe -ef $app ]]; then kill -KILL "$pid" 2>/dev/null || true; fi
  done
}
trap stop_app EXIT
start=$SECONDS
if [[ $kind == cpu-after-tty || $kind == cpu-*-threads ]]; then
  script -q -e -c "exec $app" /dev/null > "$out/console.log" 2>&1 &
else
  "$app" > "$out/console.log" 2>&1 &
fi
runner=$!
reason=app_exit
while kill -0 "$runner" 2>/dev/null; do
  if [[ -z $listener ]]; then
    row=$(ss -4 -H -ltnp 'sport = :15034')
    if [[ $row == *0.0.0.0:15034* && $row =~ pid=([0-9]+), ]]; then
      candidate=${BASH_REMATCH[1]}
      if [[ /proc/$candidate/exe -ef $app ]]; then
        listener=$candidate
        printf '%s\n' "$row" > "$out/listener.during"
        bash /input/diagnostics.sh collect "$listener" "$out/pid-samples" "$duration" 1 > "$out/collector.log" 2>&1 &
        collector=$!
        if [[ $kind == cpu-*-threads ]]; then
          stdbuf -oL top -b -H -w 120 -d 0.1 -n "$((duration * 10))" -p "$listener" \
            > "$out/top-threads.log" 2> "$out/top-threads.error" &
          thread_sampler=$!
        fi
        (
          while [[ /proc/$listener/exe -ef $app ]]; do
            /input/monitor.sh || break
            sleep 2
          done
        ) > "$out/monitor/console.log" 2>&1 &
        watcher=$!
      fi
    fi
  fi
  if [[ $kind == boot* && -n $listener && -s $out/monitor/monitor.log && -s $out/pid-samples/samples.log ]]; then
    reason=boot_observed
    break
  fi
  if (( SECONDS - start >= duration )); then reason=time_limit; break; fi
  sleep 0.2
done
elapsed=$((SECONDS - start))
if [[ $reason != app_exit ]]; then stop_app; fi
app_rc=0
wait "$runner" || app_rc=$?
if [[ -n $thread_sampler ]]; then
  if [[ /proc/$thread_sampler/exe -ef /usr/bin/top ]]; then kill -TERM "$thread_sampler" 2>/dev/null || true; fi
  wait "$thread_sampler" || true
fi
if [[ -n $collector ]]; then wait "$collector" || true; fi
if [[ -n $watcher ]]; then wait "$watcher" || true; fi
trap - EXIT
printf 'runner_pid=%s\nlistener_pid=%s\nend_reason=%s\nobservation_seconds=%s\napp_exit_code=%s\n' \
  "$runner" "${listener:-NA}" "$reason" "$elapsed" "$app_rc" >> "$out/conditions.txt"
ss -4 -H -ltn > "$out/listener.after"
[[ ! -s $out/listener.after ]]
for exe in /proc/[0-9]*/exe; do [[ ! $exe -ef $app ]] || exit 1; done
printf 'cleanup=PASS\n' >> "$out/conditions.txt"
ISOLATED
cat "$control/memory.events" > "$out/memory.after"
if [[ $kind == cpu-*-threads ]]; then cat "$control/cpu.stat" > "$out/cpu.after"; fi
printf 'harness_exit_code=%s\n' "$rc" >> "$out/conditions.txt"
printf 'Case %s, capture exit %s, evidence %s\n' "$kind" "$rc" "$out"
exit "$rc"
