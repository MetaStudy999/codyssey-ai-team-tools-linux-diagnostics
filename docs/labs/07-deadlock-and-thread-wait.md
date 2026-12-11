# B4-2 제7장 실습. 교착상태와 스레드 대기 분석

> 실제 제공 앱 미검증. 실제 사용자 VM 및 평가 재현 NOT_VERIFIED.

[교안](../chapters/07-deadlock-and-thread-wait.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 7.1 — 사전 점검과 관측 계획

제2~6장과 동일한 전용 격리 VM, 일반 계정, 자원 상한·복구 콘솔, 최대 관측 시간을 확인한다. 실제 APP 경로와 환경 변수가 준비된 동일 셸에서만 수행한다. 기존 서비스에 교착이나 부하를 유발하지 않는다.

```bash
id -u
test -n "$APP" && test -x "$APP" && sha256sum "$APP"
printf 'MEMORY_LIMIT=%s CPU_MAX_OCCUPY=%s\n' "$MEMORY_LIMIT" "$CPU_MAX_OCCUPY"
ss -ltn 'sport = :15034'
free -m
```

UID 0, 포트 점유, 자원 제한 미확인 시 중단한다. 제공 앱을 직접 실행할 조건이 없으면 BLOCKED로 기록한다.

## 실습 7.2 — 제한 시간 관측 함수

```bash
run_thread_case() (
  set -u
  mode="$1"
  if [ "$(id -u)" -eq 0 ] || ! [[ "$mode" == true || "$mode" == false ]]; then
    echo 'STOP: invalid account or mode'; exit 1
  fi
  out=$(mktemp -d) || exit 1
  mkdir "$out/app-logs" || exit 1
  printf 'Evidence directory: %s\n' "$out"
  printf 'MULTI_THREAD_ENABLE=%s MEMORY_LIMIT=%s CPU_MAX_OCCUPY=%s\n' "$mode" "$MEMORY_LIMIT" "$CPU_MAX_OCCUPY" > "$out/conditions.txt"
  date -u '+%FT%TZ' >> "$out/conditions.txt"
  SECONDS=0
  timeout --signal=INT --kill-after=5s 60s env MULTI_THREAD_ENABLE="$mode" AGENT_LOG_DIR="$out/app-logs" "$APP" > "$out/console.log" 2>&1 &
  runner=$!
  while kill -0 "$runner" 2>/dev/null; do
    date -u '+%FT%TZ' >> "$out/samples.log"
    ps --ppid "$runner" -o pid,ppid,%cpu,rss,stat,etime,comm >> "$out/samples.log" || true
    for pid in $(ps --ppid "$runner" -o pid=); do
      ps -L -p "$pid" -o pid,lwp,stat,wchan,comm >> "$out/threads.log" || true
    done
    sleep 1
  done
  rc=0
  wait "$runner" || rc=$?
  printf 'wrapper_exit=%s elapsed_seconds=%s\n' "$rc" "$SECONDS" | tee -a "$out/conditions.txt"
  tail -n 20 "$out/console.log"
)
```

timeout은 최대 60초 관측 및 5초 종료 유예 예시다. VM 자원 제한을 대신하지 않는다. 직접 자식이 실제 앱인지 이름/시작 시각으로 확인한다. 별도 자식 워커가 있다면 pstree 등으로 확인하고 관측한다. 124는 보통 관측 제한 도달이며 교착 판정이 아니다.

## 실습 7.3 — 전후 비교 (조건부)

```bash
run_thread_case true
ss -ltn 'sport = :15034'
free -m
```

잔류 앱이 없고 자원 복구가 확인된 때만 다음을 실행한다.

```bash
run_thread_case false
ss -ltn 'sport = :15034'
free -m
```

실제 PID가 존재하는 동안 별도 콘솔에서 top -H -p PID 또는 ps -L -p PID를 실행한다. PID는 실제 본인 앱의 값으로 교체한다. 로그와 타임스탬프를 비교하고 대기 관계가 확인되는지 판단한다. 안전 조건 위반 또는 증거 수집 실패 시 중단한다.

## 실습 7.4 — 모의 로그 분석

```bash
printf '%s\n' 'SIMULATED A holds X; waits Y' 'SIMULATED B holds Y; waits X'
```

A→B→A의 대기 관계를 손으로 그린다. 실제 스레드 로그가 아니므로 보고서 증거로 사용하지 않는다.

| 비교 | true | false |
|---|---|---|
| PID/시간/관측 조건 | 미확인 | 미확인 |
| CPU/RSS/진행 로그 | 미확인 | 미확인 |
| 실제 보유/대기 관계 | 미확인 | 미확인 |
| 종료 또는 관측 중단 | 미확인 | 미확인 |
| 교착 판정 및 근거 | 미검증 | 미검증 |

실제 증거를 제8장 보고서에 연결한다. 제공 앱 실행 및 교착 재현은 이번 작업에서 하지 않았다.

## 사용자 수행 기록

- [ ] 환경·승인·복구 조건 확인
- [ ] 실제 실행/출력·환경·날짜·커밋·증거 경로 기록
- [ ] 평가 질의에 직접 설명 및 재현

사용자 직접 수행 및 실제 앱 상태: NOT_VERIFIED.
