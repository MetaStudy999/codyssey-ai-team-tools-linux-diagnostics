# 입문자용 코드 흐름과 명령어 이해

목표: 코드를 암기하지 않고 어느 함수가 어떤 입력을 받고 어떤 증거를 남기는지 직접 설명한다. 실제 코드를 바꾸지 않는 읽기 안내다.

## 1. 가장 먼저 폴더 열기

| 파일 | 담당 |
|---|---|
| [scripts/diagnostics.sh](../../scripts/diagnostics.sh) | 실행 조건 확인과 실제 PID 관측 |
| [src/analysis/summarize.py](../../src/analysis/summarize.py) | 보존 로그의 일치 여부 검사 및 CSV/JSON 변환 |
| [tests/diagnostics-safe.sh](../../tests/diagnostics-safe.sh) | 장애를 유발하지 않는 일반 프로세스 시험 |
| [tests/diagnostics-live.sh](../../tests/diagnostics-live.sh) | 제공 앱 전용 격리 시험, 승인·상한 조건 필수 |

[함수별 입력 및 출력](../design/function-map.md) · [데이터 계약](../design/data-flow.md)

## 2. 한눈에 보는 실행 흐름

```mermaid
flowchart TD
  A[실행 인자] --> B{preflight 또는 collect}
  B -->|preflight| C[필수 변수·경로·ELF·포트 확인]
  B -->|collect| D[같은 계정의 PID와 시작 시각 확인]
  D --> E[ps RSS 및 스레드 상태 수집]
  D --> F[proc CPU 시간 차분 계산]
  E --> G[원본 로그]
  F --> G
  G --> H[read_capture 수집 로그 대조]
  H --> I[summarize 통계 또는 CSV 출력]
```

preflight는 앱을 시작하지 않고, collect는 대상 PID가 바뀌면 관측을 멈춘다. Python 분석기는 자동으로 장애를 판정하거나 종료하지 않는다.

## 3. 실제 코드 읽기 (저장소 루트)

```bash
grep -nE '^(usage|fail|in_range|preflight|read_process_stat|collect)\(' scripts/diagnostics.sh
grep -nE '^def (read_conditions|read_process_samples|read_capture|summarize|main)\(' src/analysis/summarize.py
```

grep은 문자열 검색, -n은 줄 번호, -E는 정규표현식이다. 파일을 읽기만 한다.

| 함수 | 기억할 한 문장 |
|---|---|
| preflight | 실행 파일·일반 계정·환경변수·시험 포트 조건을 미리 점검 |
| read_process_stat | PID의 시작 틱과 CPU 누적 틱 읽기, PID 재사용 방지 |
| collect | 같은 사용자 PID에 대해 UTC·RSS·스레드·구간 CPU 기록 |
| read_capture | PID·UTC·표본 수를 대조하고 새 clock.log의 경과 시간도 확인 |
| summarize | RSS와 CPU의 통계를 만들고 diagnosis는 NOT_DETERMINED |

## 4. 측정 명령과 단위 (E09~E11)

| 도구·명령 | 무슨 의미인가? |
|---|---|
| 4-1 monitor.sh | /proc/meminfo의 MemTotal과 MemAvailable로 시스템 MEM 기록. 대상 PID RSS 계산값 아님 |
| ps -p PID -o pid,ppid,lstart,stat,%cpu,rss,etime,comm | 지정 PID를 선택하고 원하는 열 출력. rss는 KiB, %cpu는 생존 기간 평균 |
| ps -L -p PID -o pid,lwp,stat,wchan:32,comm | 스레드 ID(LWP), 상태 및 커널 대기 위치 확인 |
| /proc/PID/stat, /proc/uptime, getconf CLK_TCK | CPU 누적 틱 차분을 실제 경과 시간으로 나눠 구간 CPU를 계산 |
| top -b -H -d 0.1 -p PID | 배치 출력, 스레드 보기, 0.1초 간격, 대상 PID. 과거 CPU 재시험에서 사용 |
| cgroup cpu.stat | 특정 PID 하나가 아니라 시험 제어 그룹 전체의 CPU 제한 작동 여부 |

B4-1 관제는 [실측에 사용한 고정 소스](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor/blob/1c081fcd9e218fbb426ce401055517f1f04d9583/bin/monitor.sh)에서 확인했다. B4-2 수집기는 첫 구간 CPU를 NA(이전 표본 없음)로 기록한다. CPU 100%는 구간 지표에서 한 코어 분량이다.

계산식: 구간 CPU(%) = 100 × (누적 CPU 틱 차이 / 초당 틱) / 실제 경과 초. 단순 예시(실측 아님): 초당 100틱인데 1초간 5틱을 사용했다면 5%. 실제 앱 내부 Current Load와 동일한 지표라고 가정하지 않는다.

## 5. 안전한 직접 실습

보존된 보고서만 먼저 읽는다.

```bash
cat docs/reports/oom.md
cat docs/reports/cpu.md
cat docs/reports/deadlock.md
```

일반 Linux 계정에서 Python 3과 표준 명령이 이미 있고 학습자가 실행을 승인할 경우 다음 시험을 수행할 수 있다. 제공 앱을 시작하지 않는다.

```bash
python3 -m unittest discover -s tests/unit -v
bash tests/diagnostics-safe.sh
```

[이전 원격 시험](../evidence/2026-12-16-b4-2-github-actions.md)은 단위 9개와 안전 연동/경계 3개 성공을 기록했다. 사용자 실습은 별도이다. 실제 제공 앱 재실행은 [승인 조건](cpu-confirmation-request.md)과 기존 격리 절차가 확인될 때만 실시한다.

## 6. 자신의 말로 설명하기

새 수집의 clock.log는 CPU를 계산할 때 사용한 실제 경과 시간을 남긴다. UTC는 시스템 시계 보정 때문에 뒤로 갈 수 있어 경고하고 그대로 보존하며, 실제 경과 시간이 역전되면 분석을 중단한다. [데이터 계약](../design/data-flow.md).

- PID가 같으면 항상 같은 프로세스인가? 시작 틱이 필요한 이유를 설명한다.
- RSS 146,108 KiB와 앱이 출력한 힙 150 MB를 바로 동일시할 수 있는가?
- 앱의 Watchdog가 종료했는데 실제 CPU 과점유 판정은 왜 남았는가?
- PID가 살아 있고 CPU가 0%라면 왜 로그와 스레드 상태부터 확인해야 하는가?

답변 후 [모의 평가 기록지](rehearsal-record.md)에 작성한다.
