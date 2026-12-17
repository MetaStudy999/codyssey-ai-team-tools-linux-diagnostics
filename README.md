# 미션 B4-2 · Linux Diagnostics

컴퓨터가 갑자기 느려지거나 멈췄을 때 원인 찾아 고치기 — 메모리 누수, CPU 과점유, 교착상태를 관측하고 증거 기반 장애 보고서를 작성한다.

> 현재 상태는 필수 기술 요구 4/6 PASS, 평가 기술·형식 7/20 PASS다. 2026-12-17 iMac OrbStack의 정상 부트와 장애 비교 6개 조건에서 보존한 126개 파일을 검증했다. CPU 실제 PID 과점유는 현장 실측 미충족으로 BLOCKED이며, 구두·공식 평가는 NOT_VERIFIED다.

**기술 보완:** [IP01~IP10](harness/plans/ip01-ip10.md) · [증거 무결성](docs/evidence/integrity.md) · [최신 검증 기록](docs/evidence/2026-12-16-b4-2-integrity.md)

**2026-12-17 현장 실습** [최종 현장 검증](docs/evidence/2026-12-17-b4-2-final-verification.md) · [평가 20문항 입문자 안내](docs/evaluation/2026-12-17-b4-2-field-review.md) · [기존 현장 증거 색인](docs/evidence/2026-12-17-b4-2-user-field.md) · [현장 보고서 3건](docs/reports/README.md#2026-12-17-사용자-현장-실습-보고서)

**네이토 FAIL #9~11, #13~20 보완:** [11문항 보완 및 근거](docs/evaluation/2026-12-17-naeto-remediation.md) · [신규 B4-2 PID 관제 monitor.sh](scripts/monitor.sh) · [RSS 경보 분석기](src/analysis/monitor_alerts.py) · [안전 검증 결과](docs/evidence/2026-12-17-naeto-remediation-verification.md). 문서·코드 보완과 공식 재평가 결과는 구분한다.

**최종 평가 준비:** [6요구·20문항 현황](docs/evaluation/final-readiness.md) · [장애 보고서 3건](docs/reports/README.md) · [입문자 코드 해설](docs/evaluation/beginner-code-guide.md) · [발표·시연](docs/presentation/slides.md) · [제출 확인](docs/submission/final-checklist.md)

**대상별 바로가기:** [AI 평가·전문가](docs/evaluation/EVALUATION_GUIDE.md) · [입문자](#13-장별-따라하기) · [개발자](#12-빠른-시작) · [발표·포트폴리오](#19-발표-및-포트폴리오) · [AI 운영 지침](AGENTS.md)

## 01. 프로젝트 소개
컴퓨터가 갑자기 느려지거나 멈췄을 때 원인 찾아 고치기 — 메모리 누수, CPU 과점유, 교착상태를 관측하고 증거 기반 장애 보고서를 작성한다.

## 02. 프로젝트 기본 정보
| 항목 | 내용 |
|---|---|
| 미션 | B4-2 |
| 분야 | AI/SW 기초 · Linux와 OS |
| 학습시간 | 40시간 (공식 기준, 실제 투입 시간 아님) |
| 학습 목차 | 10장 (신규) |
| 필수/선택 | 필수 |
| 저장소 | https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics |

[공식 미션](docs/mission.md) · [공통 양식](README_TEMPLATE.md) · [맞춤형 운영 전략](docs/mission-profile.md)

## 03. 문제 정의
로그 없이 재부팅하면 장애 원인이 사라지고 같은 장애가 반복될 수 있다. 실제 프로세스의 자원·로그 변화를 관측하고 조치 전후를 비교하여 원인을 추론하는 것이 목표다.

## 04. 학습 목표
메모리 구조와 누수, 특정 프로세스 CPU 과점유, 스레드 교착상태 및 네 가지 발생 조건을 설명하고 증거를 GitHub Issue 형태로 전달한다.

## 05. 구현 현황
공식 미션·평가 원문과 10장 교안·실습을 보존한다. 기존 x86_64 격리 시험에서 부트, 메모리 보호 종료, 교착상태, CPU Watchdog 종료를 확인했다. 실제 PID CPU 과점유는 미입증이며 제공 ZIP 위치를 변경하지 않았다. 새 읽기 전용 분석기는 기존 수집 파일을 CSV/JSON으로 변환한다. 이번 개선 중 제공 앱을 다시 실행하지 않았다. [개선 검증 기록](docs/evidence/2026-12-16-b4-2-improvements.md)

[10단계 진행 현황](docs/progress.md)

## 06. 핵심 기능
필수: 제공 앱 실행 조건 설정, OOM/CPU/Deadlock 세 유형 관측·환경 변수 조정·Before & After 비교, 객관적 증거 및 GitHub Issue 형태 리포트 3건. 선택: 스케줄링 알고리즘 추론.

## 07. 기술 스택
Linux 격리 환경, 제공 바이너리, 미션 4-1 monitor.sh, ps/top/htop/pstree/kill 및 표준 도구. 바이너리 디컴파일·리버스 엔지니어링 금지.

## 08. 시스템 아키텍처
전체 장애 분석 흐름은 아래와 같다. 현재 구현은 사전 점검 및 실행 중인 PID의 관측을 지원한다.

격리 Linux → agent-leak-app → 관제 스크립트·프로세스/스레드 도구·앱 로그 → 장애별 증거 수집 → 환경 변수 조정 → 동일 조건 재시험 → 기술 보고서 3건.

## 09. 내부 동작 원리
MemoryGuard/Watchdog 종료와 PID가 유지되는 교착상태를 구분한다. 프로세스별 자원 수치·시간·마지막 로그를 대조하고 조치 전후 생존 시간 및 상태를 비교한다.

## 10. 프로젝트 구조
[시스템 설계](docs/design/architecture.md) · [함수별 책임](docs/design/function-map.md) · [데이터 계약](docs/design/data-flow.md) · [설정 기준](config/README.md) · [개선 계획](harness/plans/kp01-kp10.md) · [분석기](src/analysis/summarize.py) · [제공 ZIP](agent-app-leak.zip) · [보관 교안](backup/docs/) · [미션](docs/mission.md) · [평가](docs/evaluation/criteria.md) · [사전 점검 및 증거 수집 도구](scripts/diagnostics.sh) · [4-1 인계를 반영한 실제 앱 시험](docs/evidence/2026-12-12-b4-2.md).

## 11. 개발환경
제공 바이너리를 실행할 수 있는 Linux, 일반 사용자, 격리 컨테이너/VM 권장. AGENT_PORT=15034, MEMORY_LIMIT=50~512MB, CPU_MAX_OCCUPY=10~100%, MULTI_THREAD_ENABLE=true/false. 미션 4-1과 키 경로·파일명을 혼용하지 않는다.

## 12. 빠른 시작
저장소 열기(기존 작업 폴더와 충돌하지 않는 위치에서 실행):

```bash
git clone https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics.git
cd codyssey-ai-team-tools-linux-diagnostics
```

### 간편 실행 (권장)

`./agent-leak-app-x86`을 환경 설정 없이 직접 실행하면 `AGENT_HOME` 누락으로 부트가 실패할 수 있다. [run-app.sh](scripts/run-app.sh)는 기존 격리 시험기를 호출하여 제공 ZIP 압축 해제, 실습용 디렉터리·키·환경변수 설정, 자원 제한, 부트 관측, 결과 보존 및 정리를 자동으로 처리한다. 제공 파일과 4-1 운영 관제 자체는 변경하지 않는다.

```bash
bash scripts/run-app.sh --help
bash scripts/run-app.sh check
bash scripts/run-app.sh boot
```

Linux 일반 계정, 사용자 systemd, cgroup v2, Bubblewrap, 기존 B4-1 실행 가능한 관제 파일이 필요하다. 기본 monitor 경로는 저장소의 형제 폴더 `codyssey-ai-team-tools-linux-monitor/bin/monitor.sh`이다. 실제 경로가 다르면 `--monitor`에 지정한다. `check`는 사전 조건만 검사하며 앱을 시작하지 않는다. 성공한 부트는 `RESULT=BOOT_OBSERVED`와 `EVIDENCE_DIR`을 출력한다. 실제 자원 제한 및 네임스페이스는 기존 시험기가 재확인한다. 사용 가능 조건이 아니면 종료하며 직접 실행으로 우회하지 않는다.

```bash
bash scripts/run-app.sh boot --monitor "$HOME/codyssey-ai-team-tools-linux-monitor/bin/monitor.sh"
```

결과는 기본적으로 HOME의 새 `b42-boot.XXXXXXXX` 폴더에 `launcher.log`, `launcher-status.txt`, `boot/conditions.txt`, `boot/console.log`, PID 표본과 B4-1 관제 로그로 보존한다. 이미 존재하는 다른 결과를 덮어쓰지 않는다. `--evidence-root`로 기존 쓰기 가능한 상위 폴더를 지정할 수 있다(저장소 내부는 Git 무시 폴더인 `run-results/`만 허용). 실제 사용자 환경의 부트는 별도 실측 대상이다. [간편 실행 및 결과 해석](docs/labs/03-diagnostic-app-environment.md#간편-실행-run-appsh) · [검증 기록](docs/evidence/2026-12-17-run-app-verification.md).

### 수동 설정 및 사전 점검

[환경 준비 실습](docs/labs/03-diagnostic-app-environment.md)에 따라 일반 계정에서 `APP`과 미션 환경 변수를 설정한다. `preflight`는 설정과 파일 형식을 확인하고 현재 네트워크의 TCP 15034 리슨 상태를 읽는다. 바인딩과 부트 성공은 별도 실측 항목이다.

```bash
bash scripts/diagnostics.sh preflight "$APP"
```

승인된 전용 환경의 CPU·메모리 상한과 중지·복구 절차, 4-1 실제 관제 근거가 갖춰지면 [메모리](docs/labs/05-memory-leak-and-guard.md), [CPU](docs/labs/06-cpu-spike-and-watchdog.md), [교착상태](docs/labs/07-deadlock-and-thread-wait.md) 실습에서 실행을 진행한다. 그 환경에서 동일 계정의 실제 앱 PID를 확인한 뒤 세션마다 새 폴더 이름을 사용한다.

```bash
bash scripts/diagnostics.sh collect "$PID" "$RUN_DIR/pid-samples" 30 1
```

### 관제 간편 실행 (입문자 권장)

저장소 루트의 Ubuntu 터미널에서 PID나 결과 폴더를 입력할 필요 없이 실행한다.

```bash
bash scripts/run-monitor.sh --practice
```

안전한 연습으로 실제 장애를 발생시키지 않는다. 약 6초 후 표와 원본 로그 위치가 출력된다. 실행 중인 본인 계정의 장애 앱을 관제하려면 다음 한 줄을 사용한다.

```bash
bash scripts/run-monitor.sh
```

앱이 한 개일 때만 자동 선택한다. 없으면 안내만 하고, 여러 개면 PID 선택 명령을 보여 준다. 기존 격리 실습과 함께 관제하려면 아래 명령을 사용한다(기존 run-app.sh의 격리 및 사전 조건 필요).

```bash
bash scripts/run-monitor.sh --case oom-before
```

격리 실습은 기존 실행기의 PID 표본을 종료 후 B4-2 증가율 분석기로 분석한다. 모든 결과는 HOME의 새 `b42-monitor.XXXXXXXX`에 보존하고 원본 로그 위치를 `MONITOR_LOG=`로 출력한다. 기존 프로세스 종료, 설정 변경 및 4-1 관제 변경은 하지 않는다. [입문자 따라하기](docs/labs/04-monitoring-and-evidence.md#관제-간편-실행).

대상 프로세스의 메모리 증가 패턴과 연속 증가 경보를 별도로 확인하려면 아래 신규 B4-2 관제 스크립트를 사용한다. 4-1의 시스템 전체 관제 스크립트는 변경하지 않는다. 실행 폴더는 새로 생성될 이름이어야 한다.

```bash
bash scripts/monitor.sh --help
bash scripts/monitor.sh "$PID" "$RUN_DIR/pid-monitor" 10 1 1024 3
cat "$RUN_DIR/pid-monitor/monitor.log"
```

표본 10개, 1초 간격, RSS 증가율 1024 KiB/s 이상 3구간 연속이면 관측 창 종료 시 경고한다. 첫 표본은 `NA`; 누수 확정 또는 자동 종료는 하지 않는다. [데이터 추출 및 운영 개선](docs/evaluation/2026-12-17-naeto-remediation.md#e09-monitorsh와-메모리-추적).

`30 1`은 최대 30개를 1초 간격으로 수집한다는 뜻이다. 첫 수집은 즉시 이뤄지고 대상이 바뀌거나 사라지면 관측을 멈춘다. 출력에는 환경·PID·시작 시점을 담은 `conditions.txt`, RSS(KiB)와 `ps` 생존 기간 평균 CPU의 `samples.log`, `ps -L`의 `threads.log`, 한 코어를 100%로 계산한 구간 CPU의 `cpu.log`가 있다. 구간의 첫 값 `NA`는 비교할 이전 표본이 없음을 뜻한다. `collector_status`는 수집기 상태를 설명한다. 앱의 `console.log`, 앱 로그, 설정값, 바이너리 지문, 종료 코드 및 근거는 실습에서 별도로 기록해 같은 실행 폴더에 보존한다. 4-1 호스트 지표와 비교할 때에는 대상 PID와 UTC 시각을 함께 기록한다.

수집이 끝난 후 원본을 변경하지 않고 측정 요약 및 표를 확인한다(Python 3 필요).

```bash
python3 src/analysis/summarize.py "$RUN_DIR/pid-samples"
python3 src/analysis/summarize.py "$RUN_DIR/pid-samples" --format csv
```

[데이터 항목 및 해석 한계](docs/design/data-flow.md). 앱 부하 자체를 진단한 결과로 사용하지 않는다.

## 13. 장별 따라하기

공식 미션 및 평가항목을 근거로 구성한 10장 학습 목차다. 과거 자료는 [원본 백업](backup/)에서 참고한다. 공식 평가 질문 원문은 별도 평가 문서에서 확인할 수 있다.

### 제1장. 미션 이해와 운영체제 장애 원리

[제1장 따라하기 교안](docs/chapters/01-mission-and-os-failures.md) · [제1장 실습](docs/labs/01-mission-and-os-failures.md) — 문서 작성 완료, 실제 실습 미검증.

- 1.1 프로세스·스레드·PID와 운영체제 자원
- 1.2 메모리 누수/OOM·CPU 과점유·교착상태 비교
- 1.3 증거 기반 진단 흐름과 리포트 3건의 목표

### 제2장. 격리 환경과 선행 미션 준비

[제2장 따라하기 교안](docs/chapters/02-isolation-and-prerequisites.md) · [제2장 실습](docs/labs/02-isolation-and-prerequisites.md) — 문서 작성 완료, 실제 실습 미검증.

- 2.1 Linux 환경·CPU 아키텍처·제공 ZIP 확인
- 2.2 4-1의 관제 스크립트 및 계정/포트 정책 확인
- 2.3 실습 자원 한도·종료·복구 기준 설정
- 2.4 바이너리 디컴파일·역공학 금지

### 제3장. 장애 재현 앱 실행 환경 구축

[제3장 따라하기 교안](docs/chapters/03-diagnostic-app-environment.md) · [제3장 실습](docs/labs/03-diagnostic-app-environment.md) — 문서 완료, 기존 x86_64 부트·오류 시험 PASS, 사용자 정상 부트 관측(외부 정리 오류 별도).

- 3.1 일반 사용자와 AGENT_HOME/PORT/UPLOAD_DIR/KEY_PATH/LOG_DIR
- 3.2 secret.key와 디렉터리 권한 및 15034 바인딩
- 3.3 MEMORY_LIMIT 50~512·CPU_MAX_OCCUPY 10~100·MULTI_THREAD_ENABLE 설정
- 3.4 부트 시퀀스 정상·실패 확인

### 제4장. 관제 도구 및 증거 수집

[제4장 따라하기 교안](docs/chapters/04-monitoring-and-evidence.md) · [제4장 실습](docs/labs/04-monitoring-and-evidence.md) — 문서 완료, 기존 격리 관측 근거 확보, 사용자 환경의 PID 관측 출력 확인(원시 파일 미검증).

- 4.1 monitor.sh와 프로세스별 CPU·물리 메모리 측정
- 4.2 ps/top/htop/pstree 및 스레드 도구 옵션
- 4.3 PID·타임스탬프·로그·캡처 기록과 비교 조건 통제
- 4.4 현상·관측 사실·원인 가설 구분

### 제5장. 메모리 누수와 보호 종료 분석

[제5장 따라하기 교안](docs/chapters/05-memory-leak-and-guard.md) · [제5장 실습](docs/labs/05-memory-leak-and-guard.md) — 문서 완료, 기존 메모리 조치 전후 PASS, 사용자 18→33초 확인.

- 5.1 힙·물리 메모리·누수 증가 패턴
- 5.2 MemoryGuard 임계치 초과 및 SELF-TERMINATED 증거
- 5.3 OS OOM Killer와 앱 자체 종료 구분
- 5.4 MEMORY_LIMIT 변경 전후 최소 2회 실행·생존 시간 비교
- 5.5 조기 탐지와 코드 수준 개선 제안

### 제6장. CPU 과점유와 Watchdog 분석

[제6장 따라하기 교안](docs/chapters/06-cpu-spike-and-watchdog.md) · [제6장 실습](docs/labs/06-cpu-spike-and-watchdog.md) — Watchdog 종료·전후 비교 PASS, 실제 PID 과점유 BLOCKED, 사용자 실제 PID 최대 4.95%로 미충족 유지.

- 6.1 전체 CPU 부하와 특정 프로세스 사용률의 차이
- 6.2 CPU 급상승 구간과 보호 종료 로그 수집
- 6.3 CPU_MAX_OCCUPY 변경 전후 종료 여부·생존 시간 비교
- 6.4 시스템 보호 원리와 재발 방지 제안

### 제7장. 교착상태와 스레드 대기 분석

[제7장 따라하기 교안](docs/chapters/07-deadlock-and-thread-wait.md) · [제7장 실습](docs/labs/07-deadlock-and-thread-wait.md) — 기존 x86_64 교착상태 조치 전후 PASS, 사용자 true/false 비교 확인.

- 7.1 식사하는 철학자 문제와 교착상태 4대 조건
- 7.2 PID 유지·CPU/MEM 정체·마지막 WAITING/BLOCKED 로그
- 7.3 top -H·ps -L과 순환 자원 대기 근거
- 7.4 MULTI_THREAD_ENABLE true/false 재현·회피 비교
- 7.5 여러 장애 동시 발생 시 진단 우선순위

### 제8장. 장애 분석 리포트 3건 작성

[제8장 따라하기 교안](docs/chapters/08-three-incident-reports.md) · [제8장 실습](docs/labs/08-three-incident-reports.md) — 보고서 3건 및 형식·증거 연결 완료, CPU 실제 과점유 증거 미충족, 사용자 현장 보고서 추가.

- 8.1 GitHub Issue 형태의 Description/Evidence/Root Cause/Workaround
- 8.2 OOM·CPU·Deadlock별 필수 증거 및 Before & After 표
- 8.3 확인된 원인·가설·임시 조치·근본 개선 구분
- 8.4 육하원칙과 협업 커뮤니케이션

### 제9장. 선택 과제: 스케줄링 알고리즘 추론

[제9장 따라하기 교안](docs/chapters/09-scheduling-inference.md) · [제9장 실습](docs/labs/09-scheduling-inference.md) — 선택 모의 분석 3/3 PASS, 실제 환경 미검증.

- 9.1 타임스탬프·스레드 작업 순서와 교체 주기
- 9.2 Round-Robin·FCFS·Priority 비교
- 9.3 관측 패턴에 따른 가설 및 서비스별 장단점
- 9.4 로그만으로 정책을 확정할 수 없는 한계

### 제10장. 통합 검증과 실습 환경 복구

[제10장 따라하기 교안](docs/chapters/10-integration-and-environment-recovery.md) · [제10장 실습](docs/labs/10-integration-and-environment-recovery.md) — 증거 파일 구조 시험 4/4 PASS, 기존 격리 정리 19/19 PASS, CPU 필수 증거 미충족, 사용자 정리 및 B4-1 최종 조회 증거 추가.

- 10.1 세 장애의 재현 조건·증거 누락 점검
- 10.2 안전한 프로세스 종료·환경 변수 원상복구
- 10.3 PDF 또는 GitHub 링크 제출 자료 정리
- 10.4 실제 장애 해결의 한계 및 개선 방향

## 14. 실행 화면 및 시연
[OOM](docs/reports/oom.md) · [CPU](docs/reports/cpu.md) · [Deadlock](docs/reports/deadlock.md) 보고서에 격리 환경의 실제 관측값을 반영했다. 메모리 보호 종료와 교착상태는 조치 전후를 확인했다. CPU 시험은 Watchdog 종료와 설정 전후 차이를 확인했으며 실제 PID의 CPU 급등은 관측되지 않았다.

## 15. 기능 시험 및 검증
OOM 최소 2회 실행 및 MEMORY_LIMIT 비교, CPU 사용률 급증 및 Watchdog 로그/CPU_MAX_OCCUPY 비교, Deadlock PID·스레드 정체·WAITING/BLOCKED 로그/MULTI_THREAD_ENABLE 비교. 기존 격리 환경에서 정상·오류·자원 회수 증거를 확보했으며 CPU 실제 과점유는 미입증이다. 새 안전 시험은 제공 앱을 시작하지 않는다. 아래 명령은 일반 Linux 프로세스 및 인공 로그만 사용한다.

```bash
python3 -m unittest discover -s tests/unit -v
bash tests/diagnostics-safe.sh
```

[안전 CI](.github/workflows/safe-checks.yml) · [개선 시험 증거](docs/evidence/2026-12-16-b4-2-improvements.md). 지정 개발 브랜치·IP 브랜치·main의 코드·시험·문서·CI 변경 시 안전 시험과 증거 해시·문서 구문 검사를 실행한다. 제공 앱은 실행하지 않는다. [이전 안전 CI](docs/evidence/2026-12-16-b4-2-github-actions.md)와 [최신 보완 증거](docs/evidence/2026-12-16-b4-2-integrity.md)는 구분한다.

[요구사항·시험 추적표](docs/evaluation/traceability.md) · [사전 점검 시험 기록](docs/progress.md#mission-dev-20261212-01) · [제공 앱 실행 명령 및 증거](docs/evidence/2026-12-12-b4-2.md). x86_64 Linux 격리 환경의 시험 결과이며, 이전 시험 결과이며 사용자 환경은 [12월 17일 별도 실습 기록](docs/evidence/2026-12-17-b4-2-user-field.md)으로 구분한다.

## 16. 평가 준비
[공식 평가 원문](docs/evaluation/criteria.md) · [요구사항 및 평가 추적표](docs/evaluation/traceability.md) · [미션 요구사항](docs/mission.md)

공식 체크리스트 20문항의 순서를 유지하고 문항별 답변·설명·제품 근거·재현 명령을 연결했다. 기술·형식 기준 7/20을 검증했다. 사용자의 현장 실습은 별도 기록했다. 학습자 구두 설명 및 공식 평가는 미실시다.

[실전 평가 안내](docs/evaluation/EVALUATION_GUIDE.md) · [답변 초안](docs/evaluation/answers.md) · [근거 목록](docs/evaluation/evidence.md) · [재현 계획](docs/evaluation/reproduction.md) · [모의 평가](docs/evaluation/rehearsal.md). 공식 채점 방식 및 점수는 확인되지 않았다.

## 17. 트러블슈팅
프로세스 전체/개별 자원 수치 구분, 포트 충돌·키 파일·로그 쓰기 권한 확인. MemoryGuard 자체 종료와 OS OOM Killer를 구분하며 스레드 정체만으로 원인을 단정하지 않는다.

## 18. 한계 및 확장 방향
바이너리 내부 소스 수정·역공학은 범위 밖. 환경 변수 조정은 임시 조치이며 스케줄링 정책은 로그만으로 확정할 수 없다. 근본 해결은 가설과 제안으로 구분한다.

## 19. 발표 및 포트폴리오
장애 진단 및 문제 해결 역량: 세 가지 실제 장애의 증거와 조치 전후 비교, 판단 흐름, 개선 제안을 기록한다.

[실측 비교 시각화](docs/presentation/visual-evidence.md) · [슬라이드](docs/presentation/slides.md) · [발표 대본](docs/presentation/script.md) · [핵심 시연](docs/presentation/demo.md) · [포트폴리오 요약](docs/presentation/portfolio.md) · [학습자 리허설 체크리스트](docs/evaluation/checklist.md). 발표와 리허설 직접 수행은 미실시다.

## 20. 개발 이력 및 참고 자료
기존 교안과 공식 원문·평가를 보존했다. x86_64 격리 시험에서 메모리 보호 종료와 교착상태를 검증했다. CPU의 Watchdog 보호 종료는 확인했고 실제 PID 과점유 기준은 미충족이다. [최종 준비 기록](docs/progress.md#mission-final-prep-20261212-03)

[Git 이력](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics/commits/main/) · [원본 백업](backup/) · [이전 목차 원본(참고)](backup/README.md) · [공통 운영 지침](AGENTS.md). 기술 선택 기록·라이선스·사용자 직접 수행 기록은 확인 후 반영한다.
