# B4-2 제5장 실습. 메모리 누수와 보호 종료 분석

> 문서 작성 완료. 실제 사용자 환경 실행 NOT_VERIFIED. 안전 조건 미충족 시 중단한다.

[교안](../chapters/05-memory-leak-and-guard.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 5.1 — 기준선 및 선행 조건

실제 제공 앱은 제2~3장에 따라 자원 상한을 설정한 전용 격리 VM에서만 실행한다. 일반 계정, 외부 네트워크 격리, 콘솔 복구, 호스트 여유, 강제 종료 및 최대 관측 시간 조건을 먼저 확인한다. 운영 호스트의 OOM을 발생시키지 않는다. 미충족 시 BLOCKED로 기록한다.

제3장에서 준비한 같은 Bash 세션의 APP 및 AGENT_HOME/PORT/UPLOAD_DIR/KEY_PATH 변수를 사용한다. 아래 값은 비밀을 출력하지 않는다.

```bash
id -u
uname -m
free -m
ss -ltn 'sport = :15034'
test -n "$APP" && test -x "$APP" && sha256sum "$APP"
test -d "$AGENT_UPLOAD_DIR" && test -f "$AGENT_KEY_PATH/secret.key"
printf 'PORT=%s CPU=%s THREAD=%s\n' "$AGENT_PORT" "$CPU_MAX_OCCUPY" "$MULTI_THREAD_ENABLE"
```

일반 계정 및 포트 미점유, 공식 조건을 확인한다. 실제 키 값은 출력하지 않는다. 4-1 monitor.sh의 대상/경로/측정 범위를 확인하고 실제 앱 PID별 RSS가 없으면 제4장의 ps 관측을 보완 증거로 사용한다. 기존 운영 스크립트를 덮어쓰지 않는다.

## 실습 5.2 — 제한 시간 실행 및 PID 관측 (조건부)

다음 함수는 새 임시 결과 폴더에 앱 로그와 반복 ps 결과를 저장한다. 실제 APP은 제3장의 제공 파일로 확인한 경우에만 사용한다. 직접 자식 프로세스만 관측하며 앱이 자식/워커를 추가로 생성하면 ps/pstree로 확인하고 대상 PID를 별도 기록한다. 60초와 5초는 예시 최대 시간이다. VM 제한·복구를 대신하지 않는다.

```bash
run_case() (
  set -u
  limit="$1"
  if [ "$(id -u)" -eq 0 ] || [ "$limit" -lt 50 ] || [ "$limit" -gt 512 ]; then
    echo 'STOP: invalid account or limit'; exit 1
  fi
  out=$(mktemp -d) || exit 1
  mkdir "$out/app-logs" || exit 1
  printf 'Evidence directory: %s\n' "$out"
  printf 'MEMORY_LIMIT=%s CPU=%s THREAD=%s\n' "$limit" "$CPU_MAX_OCCUPY" "$MULTI_THREAD_ENABLE" > "$out/conditions.txt"
  date -u '+%Y-%m-%dT%H:%M:%SZ' >> "$out/conditions.txt"
  SECONDS=0
  timeout --signal=INT --kill-after=5s 60s env MEMORY_LIMIT="$limit" AGENT_LOG_DIR="$out/app-logs" "$APP" > "$out/console.log" 2>&1 &
  runner=$!
  while kill -0 "$runner" 2>/dev/null; do
    date -u '+%Y-%m-%dT%H:%M:%SZ' >> "$out/samples.log"
    ps --ppid "$runner" -o pid,ppid,rss,%cpu,stat,etime,comm >> "$out/samples.log" || true
    sleep 1
  done
  rc=0
  wait "$runner" || rc=$?
  printf 'wrapper_exit=%s elapsed_seconds=%s\n' "$rc" "$SECONDS" | tee -a "$out/conditions.txt"
  tail -n 20 "$out/console.log"
)
```

timeout의 직접 자식이 앱인지 실제 실행 이름과 PID로 확인한다. ps --ppid는 그 자식의 RSS·CPU 등을 출력한다. 종료 코드 124는 일반적으로 제한 시간 도달, 137은 강제 종료 가능성을 의미할 수 있다. 실제 로그와 대조한다. 시간값은 초 단위의 관측 종료 시간이며 보호 종료 시각과 구분한다.

## 실습 5.3 — Before/After 두 실행

실행 전에 VM 자원 제한과 종료 기준을 확인한다. 아래는 승인된 예시 한도이다. 두 실행 사이에 프로세스·포트·자원 상태를 복구하고 잔류 앱이 없음을 확인한다. 다른 프로그램은 종료하지 않는다.

```bash
run_case 128
ss -ltn 'sport = :15034'
free -m
```

첫 실행이 안전하게 종료되었고 조건이 맞을 때만 다음을 실행한다.

```bash
run_case 256
ss -ltn 'sport = :15034'
free -m
```

안전 한도 초과 징후, 잔류 앱, 다른 서비스 영향, 로그 수집 실패면 중지한다. 실제 VM이 감당하지 못하면 결과 확보보다 안전 종료를 우선한다. 관측 데이터는 각 결과 폴더의 conditions.txt, samples.log, console.log, app-logs에서 확보한다. 파일명을 확인한 뒤 MemoryGuard/SELF-TERMINATED 등 실제 핵심 구간을 발췌한다. OS OOM 여부는 해당 시각의 journalctl -k 출력 또는 사용 가능한 cgroup 기록을 읽기 전용 확인한다. 접근 권한이 없으면 미확인으로 기록한다.

## 실습 5.4 — 근거와 비교 리포트 작성

| 기록 | Before | After |
|---|---|---|
| 실제 한도/CPU/스레드 설정 | 미기록 | 미기록 |
| PID/시작/종료 시각 | 미기록 | 미기록 |
| RSS 추이/단위/측정 간격 | 미확인 | 미확인 |
| 종료 코드·실제 로그 | 미확인 | 미확인 |
| 생존 시간 또는 관측 중단 | 미확인 | 미확인 |
| 보호 종료 판정·차이 | 미확인 | 미확인 |

조치 전후 동일한 조건과 실제 차이를 설명한다. 실제 로그를 얻지 못하면 미확인 또는 BLOCKED이지 PASS가 아니다. 보고서 양식은 원문의 Description → Evidence & Logs → Root Cause Analysis → Workaround & Verification 구조를 따른다.

## 실습 5.5 — 조기 탐지 판단 연습 (모의 수치)

```bash
printf '%s\n' 'SIMULATED t=0 RSS_KiB=50000' 'SIMULATED t=10 RSS_KiB=60000' 'SIMULATED t=20 RSS_KiB=70000'
```

10초당 10000KiB의 상승 후보를 관측한다. 이것은 계산 연습이며 앱을 실행한 것이 아니다. 실제 리포트에 증거로 사용하지 않는다. 누수 확정을 위해 장기 패턴·부하·종료 로그가 필요하다. 실제 장애 분석은 사용자 환경에서만 검증한다.

## 완료 점검 및 실제 기록

- [ ] 환경·승인·복구 조건 확인
- [ ] 직접 실행과 기대/실제 결과 비교
- [ ] 평가 질의 설명 및 근거 연결

| 기록 | 상태 |
|---|---|
| 환경·날짜·Git 커밋 | 미기록 |
| 실제 출력·증거 경로 | 미확인 |
| 사용자 숙달·재현 | NOT_VERIFIED |
