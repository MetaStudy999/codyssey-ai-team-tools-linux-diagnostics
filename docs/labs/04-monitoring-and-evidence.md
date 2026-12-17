# B4-2 제4장 실습. 관제 도구 및 증거 수집

> 문서 작성 완료. 사용자 환경 실행 NOT_VERIFIED. 실제 계정·앱 상태를 변경하거나 확인했다고 주장하지 않는다.

[교안](../chapters/04-monitoring-and-evidence.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 관제 간편 실행

Ubuntu 일반 계정의 미션 저장소 루트에서 아래 명령을 복사해 실행한다. 필요 도구: Bash, Python 3, ps 등 기존 관제 도구. 사용자 실환경 실행은 별도 확인 대상이다.

1. 먼저 장애를 일으키지 않는 안전한 연습을 한다(약 6초).

```bash
bash scripts/run-monitor.sh --practice
```

2. 실제 앱이 이미 격리 환경에서 실행 중이면 해당 앱을 볼 수 있는 같은 Linux 환경에서 다음을 실행한다.

```bash
bash scripts/run-monitor.sh
```

PID(프로세스 식별 번호)를 자동으로 찾는다. 여러 개면 출력된 선택 명령을 사용한다. 앱을 볼 수 없거나 실행 중이 아니면 자동으로 실행하지 않는다.

3. 기존 자원 제한 및 격리 실행기를 통해 메모리 장애를 재현하면서 관제하려면 다음 명령을 실행한다. [제3장 사전 조건](03-diagnostic-app-environment.md)이 필요하며 실패 시 우회 실행하지 않는다.

```bash
bash scripts/run-monitor.sh --case oom-before
```

실제 장애 실습에서는 기존 실행기가 앱을 실행·수집·정리한 뒤 동일 PID의 원시 자료를 B4-2 분석기로 처리한다. 추가 비교는 `--case oom-after`, `--case cpu-before`, `--case cpu-after`, `--case deadlock-before`, `--case deadlock-after`로 진행할 수 있다.

결과 표는 RSS(실제 점유 메모리, KiB), CPU(중앙처리장치 사용률, %), 메모리 증가율(KiB/s), 상태를 보여 준다. `MONITOR_LOG=` 뒤에 원본 로그 전체 경로가 나온다. 연습 모드의 로그는 실제 장애 증거가 아니다. 기존 관제 도구는 경보를 관측 창이 끝난 뒤 표시하며 자동 종료나 누수 확정은 하지 않는다.

## 실습 4.1 — 선행 monitor.sh 확인

4-1 저장소의 보관본을 읽기 전용으로 확인한다. 실제 경로는 사용자가 확인한다.

```bash
bash -n backup/scripts/monitor.sh
grep -nE 'pgrep|ps |free|top|CPU|MEM|DISK' backup/scripts/monitor.sh
```

bash -n은 실행하지 않고 문법만 검사한다. 기존 코드의 전체 지표와 대상 지표를 구별한다. 기존 파일이 없으면 BLOCKED로 기록한다. 4-1의 정상 코드 수정이나 실행은 하지 않는다.

## 실습 4.2 — 안전한 대상 관측 예제

Linux Bash에서 실제 장애를 유발하지 않는 sleep 프로세스를 본인 계정으로 실행하고, 본인이 생성한 PID만 관측한다. 이 예제는 앱 장애 증거가 아니다.

```bash
(
  set -e
  sleep 20 &
  pid=$!
  trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
  ps -p "$pid" -o pid,ppid,stat,%cpu,rss,etime,comm
  ps -L -p "$pid" -o pid,lwp,stat,wchan,comm
  top -b -d 1 -n 3 -p "$pid"
  if command -v pstree >/dev/null; then pstree -p "$pid"; fi
)
```

$!는 자신이 시작한 마지막 백그라운드 PID, trap은 이 예제의 자식만 종료한다. 실제 앱 PID를 임의로 대입해 종료하지 않는다. htop은 설치된 경우 별도 관측만 한다. 예상 출력은 PID와 상태·RSS 등이며 값은 환경에 따라 다르다.

## 실습 4.3 — 반복 샘플 수집

다음은 같은 일반 계정의 안전한 예제 프로세스를 관측해 임시 파일에 기록하는 Bash 실습이다.

```bash
(
  set -e
  work=$(mktemp -d)
  sleep 15 &
  pid=$!
  trap 'kill "$pid" 2>/dev/null || true; wait "$pid" 2>/dev/null || true' EXIT
  for i in 1 2 3; do
    date -u '+%Y-%m-%dT%H:%M:%SZ'
    ps -p "$pid" -o pid,lstart,%cpu,rss,stat,comm || break
    sleep 1
  done > "$work/samples.log"
  cat "$work/samples.log"
  printf 'Practice log: %s\n' "$work/samples.log"
)
```

예상: 시간과 대상 PID가 포함된 샘플 3회. 실제 앱에서는 제2~3장 격리·자원 상한·관측 종료 조건을 확인하고, 소유한 대상 프로세스의 실제 PID를 read-only 관측한다. PID 변경/종료 시 동일 실행으로 연결하지 않는다. 실제 증거에는 앱 로그와 환경값 및 실행 조건을 함께 기록한다. 샘플 로그는 교육 예제로만 사용하며 경로 확인 후 본인 임시 파일을 정리한다.

## 실습 4.4 — 증거 기록 및 가설 판단

| 항목 | 기록 |
|---|---|
| 실행 ID/PID/시작 시각/커밋 | 미기록 |
| 앱 지문/OS/환경 변수/관측 간격 | 미기록 |
| 실제 ps/top/스레드 및 앱 로그 | 미확보 |
| 관측 사실 및 별도 원인 가설 | 미작성 |
| 조치 전후 조건/결과 | 후속 장 |

도구가 없거나 프로세스가 종료되면 오류·시각을 기록한다. 임의로 기존 앱을 재시작하거나 강제 종료하지 않는다. 보고서에 실제 수치가 없는 경우 미확인으로 유지한다.

## 완료 점검 및 실제 기록

- [ ] 환경·승인·복구 조건 확인
- [ ] 명령 직접 실행 및 예상/실제 결과 비교
- [ ] 관련 평가 질의 설명 및 증거 연결

| 기록 | 상태 |
|---|---|
| 사용자 환경·날짜·Git 커밋 | 미기록 |
| 실제 실행/출력·증거 경로 | 미확인 |
| 사용자 숙달·재현 | NOT_VERIFIED |
