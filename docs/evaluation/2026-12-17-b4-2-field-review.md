# B4-2 공식 평가 20문항 입문자 안내와 현장 근거

2026-12-17 한국 표준시(KST) 현장 관측을 기준으로 설명한다. E01~E20은 저장소의 내부 추적 ID이며 [평가 원문](criteria.md)의 순서를 따른다. 문항마다 답변을 먼저 말해 보고, 관련 함수에서 수치의 출처를 찾은 뒤 해당 다이어그램의 화살표를 따라 근거를 설명한다. 기술·형식 판정은 7 PASS, E03은 BLOCKED다. E09~E20의 학습자 설명·판단과 공식 채점은 NOT_VERIFIED다. [최종 현장 검증](../evidence/2026-12-17-b4-2-final-verification.md) · [기존 답변·시연 안내](EVALUATION_GUIDE.md)

네이토 지적 이후 보완된 내용은 [E09·10·11·13~20 문항별 근거와 실행 명령](2026-12-17-naeto-remediation.md)을 먼저 확인한다. 이 문서의 현장 관측과 당시 판정을 보존하며, E09·16의 새 관제 구현은 과거 현장 증거와 구분한다.

## 처음 읽을 때 보는 용어

| 용어 | 표에서 읽는 방법 |
|---|---|
| 프로세스 식별 번호(PID), 시작 틱 | PID는 실행 중인 프로그램의 번호다. 시작 틱은 리눅스가 기록한 시작 시점 정보다. 이 실습에서는 격리 실행마다 PID 18이 다시 나와 실행 폴더와 시작 틱도 같이 확인한다. |
| 상주 메모리(RSS), 앱의 힙(Heap) | RSS는 운영체제가 관측한 실제 메모리 상주량이며 KiB(1,024바이트)로 표시한다. 힙 값은 앱이 로그에 적은 동적 메모리 수치이며 앱 표기 단위 MB를 유지한다. |
| 중앙 처리 장치(CPU) 사용률 | `ps`의 `%CPU`는 실행 시작 이후 평균이다. 구간 CPU는 두 표본 사이의 사용량을 논리 CPU 하나를 100%로 두고 계산한다. 앱 내부 부하와 시스템 전체 CPU는 다른 곳에서 측정한다. |
| 관측 시간과 종료 이유 | `time_limit`은 정해진 관측 시간이 끝났다는 뜻이고 `app_exit`는 관측 중 앱이 종료됐다는 뜻이다. 종료 원인은 같은 실행의 로그와 종료 기록을 대조해 판단한다. |
| 스레드와 교착상태(Deadlock) | 스레드는 한 프로세스 안에서 작업을 맡는 실행 단위다. 두 스레드가 자원을 하나씩 보유한 채 상대 자원을 기다리면 어느 쪽도 다음 작업으로 넘어가지 못한다. |

## 터미널에서 근거 열기

B4-2 저장소 루트의 Bash에서 아래 함수를 불러온 뒤 표의 명령을 실행한다. 첫 인자는 실습 조건 폴더 이름이다. `b42_summary`는 요약을, `b42_rss_tail`은 마지막 12개 표본의 협정 세계시(UTC)·PID·RSS·구간 CPU를 보여 준다. `b42_conditions`는 설정과 종료 사유를, `b42_app`은 지정 문구가 있는 앱 로그 줄을, `b42_threads`는 마지막 세 스레드 표본을 보여 준다. `b42_report`는 저장소의 공개 보고서를 검색한다. 일치 행이 없으면 `rg`는 종료 코드 1을 반환한다.

원시 파일을 읽는 명령은 현장 원본에 접근할 수 있는 로컬 환경에서 실행한다. 공개 발표에서는 아래 도식과 검증 보고서의 요약값을 사용한다. `B42_EVIDENCE`에는 자신의 보존 폴더를 지정한다.

```bash
# B42_EVIDENCE="$HOME/보존한-현장-증거-폴더"
: "${B42_EVIDENCE:?먼저 B42_EVIDENCE에 현장 증거 폴더를 지정하세요}"

b42_summary() {
  python3 src/analysis/summarize.py "$B42_EVIDENCE/$1/pid-samples"
}

b42_conditions() {
  rg -n '^(started_utc|AGENT_PORT|MEMORY_LIMIT|CPU_MAX_OCCUPY|MULTI_THREAD_ENABLE|listener_pid|end_reason|observation_seconds|app_exit_code|cleanup|harness_exit_code)=' "$B42_EVIDENCE/$1/conditions.txt"
}

b42_app() {
  rg -n -- "$2" "$B42_EVIDENCE/$1/app-logs/agent_app.log"
}

b42_rss_tail() {
  python3 src/analysis/summarize.py "$B42_EVIDENCE/$1/pid-samples" --format csv |
    cut -d, -f1,2,5,7 | tail -n 12
}

b42_threads() {
  awk '/^\[/ { n++ } { block[n] = block[n] $0 ORS }
       END { for (i = (n > 2 ? n - 2 : 1); i <= n; i++) printf "%s", block[i] }' \
    "$B42_EVIDENCE/$1/pid-samples/threads.log"
}

b42_report() {
  rg -n -- "$1" docs/reports/2026-12-17-user/{oom,cpu,deadlock}.md
}
```

[수집 스크립트](../../scripts/diagnostics.sh)에서 `preflight()`는 설정을 점검한다. `collect()`는 `ps -p`의 PID별 RSS·평균 CPU, `ps -L -p`의 스레드 표본과 구간 CPU를 저장한다. `read_process_stat()`는 `/proc/PID/stat`에서 시작 틱과 CPU 누적 틱을 읽는다. [분석기](../../src/analysis/summarize.py)의 `read_capture()`는 표본의 PID·시각·개수를 맞춰 읽고, `validate_clock()`은 실제 경과 시간 자료를 확인한다. `summarize()`는 관측 수치를 집계한다. [격리 시험기](../../tests/diagnostics-live.sh)의 `stop_app()`은 시험기가 시작한 앱을 식별하고 정리하는 함수다. 제공 앱은 배포 바이너리로, 보호 정책과 워커 동작은 원본 로그에 근거해 설명한다.

## 기능 동작 검증 E01~E08

| ID | 실제 근거와 소스·함수 | 읽기 전용 명령 | 입문자용 답변과 부족한 사항 | 다이어그램 |
|---|---|---|---|---|
| E01 | 메모리 128 MB에서 RSS 18,260→146,280 KiB, 힙 150 MB에서 MemoryGuard 자체 종료, 코드 137. [`collect()`](../../scripts/diagnostics.sh#L84), [`summarize()`](../../src/analysis/summarize.py#L173). [메모리](../evidence/2026-12-17-b4-2-final-verification.md#cp05-메모리-누수) | `b42_summary oom-before` 및 `b42_app oom-before 'Current Heap\|MemoryGuard'` | 앱에 데이터가 쌓여 실제 메모리도 계단식으로 늘었다. 앱이 한도를 넘긴 뒤 자신을 종료했다. **PASS**는 지속 증가와 보호 종료에 근거한다. 엄밀한 직선 적합은 미실시다. | [메모리](#메모리-관측과-보호-종료) |
| E02 | 128→256 MB, 18→33초, 두 실행 코드 137. [시험기 조건 분기](../../tests/diagnostics-live.sh#L14)와 [앱 종료 기록](../../tests/diagnostics-live.sh#L166), [`summarize()`](../../src/analysis/summarize.py#L173). [메모리 보고서](../reports/2026-12-17-user/oom.md) | `b42_conditions oom-before` 및 `b42_conditions oom-after` | 메모리 한도를 높이니 15초 더 버텼다. 데이터 누적은 계속되므로 근본 수정을 설명해야 한다. **PASS**. | [메모리](#메모리-관측과-보호-종료) |
| E03 | 실제 PID 최고 4.90%·4.95%, 앱 내부 30.00%·51.95%, 80% 설정의 위반 줄과 코드 143. [`read_process_stat()`](../../scripts/diagnostics.sh#L70), [`collect()`](../../scripts/diagnostics.sh#L84), [`read_capture()`](../../src/analysis/summarize.py#L145). [CPU 검증](../evidence/2026-12-17-b4-2-final-verification.md#cp06-cpu-장애) | `b42_summary cpu-before`, `b42_summary cpu-after`, `b42_app cpu-after 'Threshold Violated\|Watchdog\|SIGTERM\|EMERGENCY ABORT'` | 앱 자체 표시값과 운영체제에서 잰 실제 CPU 사용률을 각각 읽는다. 위반 줄만 나오며 이 실행의 Watchdog 메시지나 대상 CPU 급등은 확보하지 못했다. 관측 **FAIL**, 공식 조건 확인까지 **BLOCKED**. | [CPU](#cpu-지표와-종료-사유) |
| E04 | 30% 설정에서는 60초 상한 후 시험기 종료, 80%에서는 33초에 앱 종료. 둘 다 143. [`stop_app()`](../../tests/diagnostics-live.sh#L115) 및 `end_reason` 기록. [CPU 보고서](../reports/2026-12-17-user/cpu.md) | `b42_conditions cpu-before` 및 `b42_conditions cpu-after` | 같은 종료 코드여도 30%는 시험기가 멈췄고 80%는 관측 도중 앱이 끝났다. 종료 사유와 경과 시간을 함께 읽는다. **PASS**. | [CPU](#cpu-지표와-종료-사유) |
| E05 | PID 18 및 시작 틱 2583210, 마지막 12표본 RSS 18,156 KiB·CPU 0.00%, 마지막 작업 로그 05:05:11.217 UTC. [`read_process_stat()`](../../scripts/diagnostics.sh#L70), [`collect()`](../../scripts/diagnostics.sh#L84). [교착 검증](../evidence/2026-12-17-b4-2-final-verification.md#cp07-교착상태) | `b42_summary deadlock-before-low`, `b42_rss_tail deadlock-before-low`, `b42_app deadlock-before-low BLOCKED` | PID가 살아 있어도 작업은 멈출 수 있다. 같은 인스턴스의 자원 표본과 마지막 작업 로그를 맞춰 봤다. **PASS**. | [교착](#스레드-자원과-순환-대기) |
| E06 | 메모리 512 MB·CPU 30% 고정, `true`는 순환 대기, `false`는 05:07:03.196 UTC까지 작업. [시험기 조건 분기](../../tests/diagnostics-live.sh#L14), [`collect()`](../../scripts/diagnostics.sh#L84). [교착 보고서](../reports/2026-12-17-user/deadlock.md) | `b42_conditions deadlock-before-low`, `b42_conditions deadlock-after-low`, `b42_app deadlock-after-low 'Current Load'` | 멀티스레드 설정 하나만 바꾸어 비교했다. 끈 조건에서는 60초 관측에서 작업이 계속됐다. **PASS**. | [교착](#스레드-자원과-순환-대기) |
| E07 | 병합 보고서 3개에서 현상 → 증거 → 원인 → 조치 네 제목을 확인했다. 평가 대상은 보고서 구조이며 관련 소스 함수는 해당 없음. [`check_repository()`](../../scripts/check_docs.py#L81)는 공통 문서 링크와 Mermaid를 검사한다. [보고서 대조](../evidence/2026-12-17-b4-2-final-verification.md#cp08-github-병합-보고서-대조) | `b42_report '^\[Bug\]\|^## [1-4]\.'` | 다른 사람이 어떻게 관측하고 무엇을 바꿨는지 순서대로 읽을 수 있다. 형식 **PASS**. | [보고서](#표본에서-보고서까지) |
| E08 | 3개 보고서의 PID 18, UTC 발췌, 각 보호·위반·대기 메시지를 원본에 연결했다. [`collect()`](../../scripts/diagnostics.sh#L84), [`read_capture()`](../../src/analysis/summarize.py#L145). [세 보고서](../reports/README.md) | `b42_report '대상 PID\|^2026-12-17.*(MemoryGuard\|Threshold Violated\|WAITING)'` | PID가 반복될 때 조건 폴더·시작 시각·시작 틱을 같이 보여 준다. 증거 구성 **PASS**, 실제 CPU 급등 충족은 E03에서 따로 판정한다. | [보고서](#표본에서-보고서까지) |

## 구현 구조 설명 E09~E11

| ID | 실제 근거와 소스·함수 | 읽기 전용 명령 | 입문자용 답변과 부족한 사항 | 다이어그램 |
|---|---|---|---|---|
| E09 | B4-1 관제 `MEM`은 `/proc/meminfo`의 `MemTotal`과 `MemAvailable`로 계산한 시스템 전체 비율이다. B4-2 수집 [`collect()`](../../scripts/diagnostics.sh#L84)는 `ps -p PID -o pid,ppid,lstart,stat,%cpu,rss,etime,comm`의 RSS 열을, [`read_process_samples()`](../../src/analysis/summarize.py#L80)는 그 KiB 값을 읽는다. [B4-1 monitor.sh mem_percent()](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor/blob/9d6fad2998a7945ddd26c6b955658b21bec96aa1/bin/monitor.sh#L93) | `tail -n 3 "$B42_EVIDENCE/oom-before/monitor/monitor.log"` 및 `b42_rss_tail oom-before` | 컴퓨터 전체에서 차지한 비율과 앱 하나가 차지한 실제 메모리 크기를 구분해 설명한다. 신규 [B4-2 monitor.sh](../../scripts/monitor.sh)로 PID별 RSS 증가율을 기록한다. 학습자 설명 **NOT_VERIFIED**. | [메모리](#메모리-관측과-보호-종료) · [보고서](#표본에서-보고서까지) |
| E10 | [`collect()`](../../scripts/diagnostics.sh#L84), [`read_process_stat()`](../../scripts/diagnostics.sh#L70)에서 `ps -p`는 PID 선택, `-o`는 열 선택, `%cpu`는 생존 기간 평균이다. 구간 CPU는 누적 틱 차이를 실제 경과 시간으로 나눈다. `ps -L`은 스레드 표본을 남긴다. [시험기의 `top -H`](../../tests/diagnostics-live.sh#L145) 옵션은 이전 별도 시험의 스레드 관측용이다. [측정 계약](../design/data-flow.md) | `python3 src/analysis/summarize.py "$B42_EVIDENCE/cpu-after/pid-samples" --format cpu-text` | 처음부터의 평균과 방금 1초 남짓의 사용량은 서로 다른 질문에 답한다. `-H`는 스레드별 화면을 연다. 학습자 설명 **NOT_VERIFIED**. | [CPU](#cpu-지표와-종료-사유) · [보고서](#표본에서-보고서까지) |
| E11 | PID·시작 틱 유지 → RSS·CPU 정체 → 마지막 작업 로그 → `ps -L`의 스레드 대기와 앱 보유·요청을 대조했다. [`read_process_stat()`](../../scripts/diagnostics.sh#L70), [`collect()`](../../scripts/diagnostics.sh#L84). [교착 검증](../evidence/2026-12-17-b4-2-final-verification.md#cp07-교착상태) | `b42_summary deadlock-before-low`, `b42_rss_tail deadlock-before-low`, `b42_app deadlock-before-low BLOCKED`, `b42_threads deadlock-before-low` | 살아 있는지 먼저 보고, 진행이 끊긴 시점과 서로 무엇을 기다리는지 확인한다. 학습자 설명·시연 **NOT_VERIFIED**. | [교착](#스레드-자원과-순환-대기) · [보고서](#표본에서-보고서까지) |

## 핵심 개념 이해 E12~E15

| ID | 실제 근거와 소스·함수 | 읽기 전용 명령 | 입문자용 답변과 부족한 사항 | 다이어그램 |
|---|---|---|---|---|
| E12 | MemoryGuard 메시지와 137, cgroup `oom`·`oom_kill` 증가 0. [시험기 앱 종료 기록](../../tests/diagnostics-live.sh#L166)과 [종료 후 메모리 이벤트 저장](../../tests/diagnostics-live.sh#L184). 앱 정책 함수명은 미제공이다. [메모리](../evidence/2026-12-17-b4-2-final-verification.md#cp05-메모리-누수) | `b42_app oom-after MemoryGuard` 및 `diff -u "$B42_EVIDENCE/oom-after/memory.before" "$B42_EVIDENCE/oom-after/memory.after"` | 앱이 한계 없이 메모리를 쓰면 다른 작업도 영향을 받는다. 그래서 앱이 임계치에서 자체 종료했고, 당시 그룹의 커널 OOM 카운터는 그대로였다. 학습자 설명 **NOT_VERIFIED**. | [메모리](#메모리-관측과-보호-종료) |
| E13 | 현장에는 위반 줄과 종료만 있다. 이전 별도 시험에 명시적 Watchdog SIGTERM 기록이 있다. [`collect()`](../../scripts/diagnostics.sh#L84), [`summarize()`](../../src/analysis/summarize.py#L173)는 실제 PID 사용률을 집계한다. 앱 정책 함수명은 미제공이다. [이전 실측](../evidence/2026-12-12-b4-2-cpu-retest.md#관측-결과) | `b42_summary cpu-after` 및 `rg -ni 'watchdog\|SIGTERM' docs/evidence/2026-12-12-b4-2-cpu-retest.md` | 한 프로세스가 CPU 시간을 과도하게 쓰면 다른 요청이 기다린다. 제한이나 종료는 영향을 줄일 수 있다. 현장 실측과 이전 보호 로그를 구분해 답한다. 학습자 설명 **NOT_VERIFIED**. | [CPU](#cpu-지표와-종료-사유) |
| E14 | 워커 1은 A를 보유하고 B를 기다렸고, 워커 2는 B를 보유하고 A를 기다렸다. [`collect()`](../../scripts/diagnostics.sh#L84)의 스레드 스냅샷은 보조 증거다. [교착 보고서](../reports/2026-12-17-user/deadlock.md) | `b42_app deadlock-before-low 'LOCK ACQUIRED\|Status: BLOCKED'` | 자원을 한 번에 한 스레드만 쓰는 상호 배제와, 상대가 돌려줘야만 진행하는 고리인 순환 대기를 예로 들어 설명한다. 학습자 설명 **NOT_VERIFIED**. | [교착](#스레드-자원과-순환-대기) |
| E15 | 워커 이름별로 보유 이벤트와 요청·대기 이벤트를 연결했다. [`collect()`](../../scripts/diagnostics.sh#L84)는 LWP와 WCHAN을 제공한다. [교착 검증](../evidence/2026-12-17-b4-2-final-verification.md#cp07-교착상태) | `b42_app deadlock-before-low 'LOCK ACQUIRED\|Status: BLOCKED'` 및 `b42_threads deadlock-before-low` | 보유·요청 로그를 워커별 두 줄로 묶어 A→B→A를 설명한다. 작업자 이름과 운영체제 스레드 ID의 매핑, 학습자 추적 설명은 **NOT_VERIFIED**. | [교착](#스레드-자원과-순환-대기) |

## 확장 사고 및 문제 해결 E16~E20

| ID | 실제 근거와 소스·함수 | 읽기 전용 명령 | 입문자용 답변과 부족한 사항 | 다이어그램 |
|---|---|---|---|---|
| E16 | 두 메모리 케이스의 계단식 RSS 상승과 서로 다른 시작 틱이 근거다. [`collect()`](../../scripts/diagnostics.sh#L84), [`read_capture()`](../../src/analysis/summarize.py#L145), [`validate_clock()`](../../src/analysis/summarize.py#L108). [기존 답변 초안](answers.md#b4-2-e16) | `b42_summary oom-before` 및 `b42_rss_tail oom-after` | 신규 B4-2 monitor.sh로 PID와 시작 틱별 RSS 증가율을 기록하고 설정 구간만큼 연속 상승하면 관측 창 종료 후 경고한다. [구현과 운영 제안](2026-12-17-naeto-remediation.md#e16-운영-관제-개선). 제공 앱의 경보 오탐률·학습자 설명 **NOT_VERIFIED**. | [메모리](#메모리-관측과-보호-종료) · [운영](#운영-개선안을-설명하는-순서) |
| E17 | 가령 응답이 필요한 서비스에서는 PID가 살아 있는 교착이 단순 프로세스 점검에 가려질 수 있다. [`collect()`](../../scripts/diagnostics.sh#L84)가 생존·자원 추이를 제공한다. [세 현장 사례](../reports/README.md) | `b42_summary deadlock-before-low`, `b42_summary oom-after`, `b42_summary cpu-after` | 예시는 요청이 중요한 서비스에서 교착을 우선시하고 공통 락 획득 순서와 응답 시간 감시를 제안한다. 실제 서비스 영향과 학습자 판단 **NOT_VERIFIED**. | [교착](#스레드-자원과-순환-대기) · [운영](#운영-개선안을-설명하는-순서) |
| E18 | 메모리 압력과 교착 증거는 서로 다른 실행에서 확보했다. [시험기 메모리 이벤트 저장](../../tests/diagnostics-live.sh#L82)과 [`collect()`](../../scripts/diagnostics.sh#L84)의 스레드 관측 근거가 있다. [기존 답변 초안](answers.md#b4-2-e18) | `b42_app oom-after MemoryGuard` 및 `b42_threads deadlock-before-low` | 먼저 시스템이 메모리 고갈로 악화되는지와 사용자 영향을 확인한다. 안전하게 확보할 수 있으면 로그·스레드 상태를 보존하고, 격리 후 대기 고리를 분석한다. 동시 장애 실측 및 학습자 판단 **NOT_VERIFIED**. | [메모리](#메모리-관측과-보호-종료) · [교착](#스레드-자원과-순환-대기) · [운영](#운영-개선안을-설명하는-순서) |
| E19 | RSS 증가, 내부 CPU 위반, 자원 순환 대기가 실제 근거다. [`collect()`](../../scripts/diagnostics.sh#L84)는 관측 함수이며 앱 결함을 수정할 수 있는 소스는 제공되지 않았다. [기존 답변 초안](answers.md#b4-2-e19) | `b42_app oom-after MemoryGuard`, `b42_app cpu-after 'Threshold Violated'`, `b42_app deadlock-before-low 'LOCK ACQUIRED\|Status: BLOCKED'` | 메모리는 보관 데이터 개수·수명을 제한하고, CPU는 배치당 작업량을 제한하며, 교착은 락 획득 순서를 통일하는 개선안을 제시한다. 코드 적용·검증 및 학습자 설명 **NOT_VERIFIED**. | [운영](#운영-개선안을-설명하는-순서) |
| E20 | 자원 상한·리스너 정리 7/7, CPU 지표 차이 및 부트 바깥쪽 정리 실패가 회고 근거다. [`preflight()`](../../scripts/diagnostics.sh#L24), [`collect()`](../../scripts/diagnostics.sh#L84), [`stop_app()`](../../tests/diagnostics-live.sh#L115). [검증 및 복구 기록](../evidence/2026-12-17-b4-2-final-verification.md#cp03cp04-원본-구성과-무결성) | `b42_conditions boot` 및 `b42_conditions cpu-after` | 처음부터 지표 정의와 중단 기준을 적어 두고 변수 하나씩 바꾼다. 앱 시작, 시험기 내부 정리, 외부 실행 결과를 각각 기록한다. 학습자 회고·직접 재현 **NOT_VERIFIED**. | [보고서](#표본에서-보고서까지) · [운영](#운영-개선안을-설명하는-순서) |

남은 공식 근거는 E03의 실제 대상 PID 과점유와 해당 실행의 종료 주체다. 학습자 설명·시연 결과는 [모의 평가 기록지](rehearsal-record.md)에 직접 수행한 내용으로 남긴다.

## 메모리 관측과 보호 종료

```mermaid
flowchart TD
    A[운영체제 표본: 128 MB 설정에서 RSS 18260 → 146280 KiB] --> D[같은 실행의 PID·시각으로 연결]
    B[앱 로그: 힙 150 MB에서 MemoryGuard 자체 종료] --> D
    C[앱 코드 137과 제어 그룹 OOM Kill 증가 0] --> D
    D --> E[한도만 256 MB로 변경: 생존 18초 → 33초]
```

운영체제의 RSS를 먼저 확인하고, 시각과 PID가 같은 앱 로그에서 종료 이유를 찾는다. 한도 변경 효과는 생존 시간으로 설명한다. [실측 표](../evidence/2026-12-17-b4-2-final-verification.md#cp05-메모리-누수)

## CPU 지표와 종료 사유

```mermaid
flowchart TD
    A[4-1 monitor.sh의 CPU: 시스템 전체 사용률] --> D[출처와 측정 범위를 적어 둠]
    B[앱 Current Load 최대 51.95%: 앱 내부 지표] --> D
    C[대상 PID 구간 CPU 최대 4.95%: 약 1초 표본] --> D
    D --> E[30%: 관측 상한 60초 / 80%: 앱 종료 33초]
    D --> F[실제 PID 급등 미충족 / 이 실행의 Watchdog 귀속 미확인]
```

같은 퍼센트 단위라도 어떤 값을 어디에서 읽었는지 말한다. 30%와 80%의 비교에는 `end_reason`과 관측 시간을 사용한다. [실측 표](../evidence/2026-12-17-b4-2-final-verification.md#cp06-cpu-장애)

## 스레드 자원과 순환 대기

```mermaid
flowchart LR
    A[워커 1: 공유 메모리 A 보유] -->|소켓 풀 B 기다림| B[워커 2: 소켓 풀 B 보유]
    B -->|공유 메모리 A 기다림| A
    A --> C[PID 유지 / 마지막 12표본 CPU 0.00% / RSS 18156 KiB]
    C --> D[멀티스레드 끔: 60초 동안 작업 로그 진행]
```

앞의 두 화살표는 앱 로그의 보유·요청 관계다. PID와 자원 표본은 정체를 보강한다. 두 워커의 이름과 운영체제 스레드 번호 간 대응은 확인되지 않았다. [실측 표](../evidence/2026-12-17-b4-2-final-verification.md#cp07-교착상태)

## 표본에서 보고서까지

```mermaid
flowchart LR
    A[실행 폴더의 PID와 시작 틱] --> B[collect: 시각·RSS·CPU·스레드 표본 저장]
    B --> C[read_capture: PID·시각·표본 수 대조]
    C --> D[summarize: 수치 집계]
    E[앱 로그의 핵심 메시지와 시험기 종료 사유] --> F[보고서: 현상 → 증거 → 원인 → 조치]
    D --> F
```

수집기와 분석기에서 나온 수치를 같은 실행의 로그와 연결한 뒤 보고서에 넣는다. 보고서 형식과 장애 요구 충족 여부를 각각 확인한다. [측정 항목과 형식](../design/data-flow.md) · [보고서 대조](../evidence/2026-12-17-b4-2-final-verification.md#cp08-github-병합-보고서-대조)

## 운영 개선안을 설명하는 순서

```mermaid
flowchart TD
    A[실측 근거: RSS 증가 / 내부 CPU 위반 / 락 순환] --> B[서비스에서 감시할 지표와 사용자 영향 선택]
    B --> C[제안: 지속 RSS 증가율 / 응답 시간 / 공통 락 순서]
    C --> D[가정한 상황, 검증할 조건, 정리 결과 설명]
```

이 도식은 E16~E20의 답변을 구성하는 순서다. 운영 상시 관제와 제공 앱의 코드 개선은 실측 결과에 기반한 설계 예시다. 신규 PID별 유한 창 경보는 별도 구현·안전 검증 범위다. [문항별 기존 답변](answers.md#b4-2-e16) · [현장 점검 결과](../evidence/2026-12-17-b4-2-final-verification.md#cp01cp10-판정)
