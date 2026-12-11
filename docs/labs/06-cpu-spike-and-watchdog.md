# B4-2 제6장 실습. CPU 과점유와 Watchdog 분석

> 실제 사용자 환경 미검증. 운영 호스트에서 실행하지 않는다.

[교안](../chapters/06-cpu-spike-and-watchdog.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 6.1 — 선행 환경 및 안전 확인

제2~5장 기준의 전용 격리 VM, 자원 상한, 일반 계정, 복구 콘솔 및 제한 시간을 확보한다. 실제 운영 서버에 CPU 과부하를 유발하지 않는다. 제3장의 APP 및 환경 변수와 제공 바이너리를 확인한 동일 Bash 세션에서만 진행한다.

```bash
id -u
nproc
free -m
ss -ltn 'sport = :15034'
test -n "$APP" && test -x "$APP" && sha256sum "$APP"
printf 'MEMORY_LIMIT=%s THREAD=%s\n' "$MEMORY_LIMIT" "$MULTI_THREAD_ENABLE"
```

UID가 0이거나 포트가 사용 중이거나 자원 제한이 확인되지 않으면 중단한다.

## 실습 6.2 — 제한 시간별 대상 CPU 관측

아래 함수는 timeout의 직접 자식 PID를 관측한다. 실제 자식이 앱인지 ps/pstree로 확인하며 워커가 따로 존재하면 해당 PID별 근거를 추가한다. top -b의 반복 샘플은 제4장 방법으로 별도 콘솔에서 수집할 수 있다.

```bash
run_cpu_case() (
  set -u
  limit="$1"
  if [ "$(id -u)" -eq 0 ] || ! [[ "$limit" =~ ^[0-9]+$ ]] || [ "$limit" -lt 10 ] || [ "$limit" -gt 100 ]; then
    echo 'STOP: invalid account or limit'; exit 1
  fi
  out=$(mktemp -d) || exit 1
  mkdir "$out/app-logs" || exit 1
  printf 'Evidence directory: %s\n' "$out"
  printf 'CPU_MAX_OCCUPY=%s MEMORY_LIMIT=%s THREAD=%s\n' "$limit" "$MEMORY_LIMIT" "$MULTI_THREAD_ENABLE" > "$out/conditions.txt"
  SECONDS=0
  date -u '+%FT%TZ' >> "$out/conditions.txt"
  timeout --signal=INT --kill-after=5s 60s env CPU_MAX_OCCUPY="$limit" AGENT_LOG_DIR="$out/app-logs" "$APP" > "$out/console.log" 2>&1 &
  runner=$!
  while kill -0 "$runner" 2>/dev/null; do
    date -u '+%FT%TZ' >> "$out/cpu.log"
    ps --ppid "$runner" -o pid,ppid,%cpu,rss,stat,etime,comm >> "$out/cpu.log" || true
    sleep 1
  done
  rc=0
  wait "$runner" || rc=$?
  printf 'wrapper_exit=%s elapsed_seconds=%s\n' "$rc" "$SECONDS" | tee -a "$out/conditions.txt"
  tail -n 20 "$out/console.log"
)
```

timeout 60초와 5초 강제 종료 유예는 보조 제한이며 VM 자원 상한을 대신하지 않는다. 실제 종료 상태 124는 일반적으로 관측 시간 초과다. 안전 조건 위반·잔류 프로세스·로그 실패 시 다음 실행을 중단한다.

## 실습 6.3 — 전후 비교

```bash
run_cpu_case 30
ss -ltn 'sport = :15034'
free -m
```

첫 시험 후 실제 앱이 종료되고 자원이 복구되었음을 확인한 경우에만:

```bash
run_cpu_case 80
ss -ltn 'sport = :15034'
free -m
```

두 실행의 CPU 수치·Watchdog 실제 메시지·시간·종료 코드를 동일 기준으로 비교한다. 다른 원인 종료 및 관측 중단은 구분한다. 결과 폴더의 로그에서 핵심 구간을 발췌하되 비밀정보를 제외한다.

## 실습 6.4 — 보고서 및 평가 재현

| 기록 | Before | After |
|---|---|---|
| 실제 CPU 한도/기타 설정 | 미기록 | 미기록 |
| PID/시작 시각/관측 간격 | 미확인 | 미확인 |
| CPU 급증·실제 보호 로그 | 미확인 | 미확인 |
| 종료 이유/생존 시간 또는 관측 중단 | 미확인 | 미확인 |
| 원인 판단 및 개선 제안 | 미작성 | 미작성 |

보고서는 Description → Evidence & Logs → Root Cause Analysis → Workaround & Verification 순서로 작성한다. 실제 CPU 과점유가 재현되지 않으면 PASS로 표시하지 않는다. 증거 없이 예상 수치를 기재하지 않는다.

## 완료 확인

- [ ] 실제 환경 및 승인·복구 조건 확인
- [ ] 명령과 예상/실제 결과 비교, 증거 기록
- [ ] 관련 평가 질문에 직접 답변

실제 날짜·환경·커밋·출력: 미기록. 사용자 직접 재현: NOT_VERIFIED.

### 제공 ZIP 독립 검증 기록

2026-12-12, 제공된 로컬 ZIP의 Git blob SHA-1을 계산하여 GitHub의 agent-app-leak.zip와 일치함을 확인: f358efd928d694b80f1260e971179f90c2d88f93. Python zipfile CRC 검사 정상(손상 항목 없음). 실제 바이너리 항목: agent-leak-app-x86, agent-leak-app-arm64 (원문 표기와 실제 이름을 구분). __MACOSX 항목은 실행 파일이 아니다. 이 검사는 압축 파일의 동일성·무결성에 한정되며 실행 또는 장애 재현 성공은 아니다.
