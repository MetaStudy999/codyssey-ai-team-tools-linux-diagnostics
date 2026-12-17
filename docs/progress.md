# B4-2 진행 관리

- 기준: 2026-12-12 문서 표준화 V1.3.0. [미션](mission.md) · [평가](evaluation/criteria.md) · [추적표](evaluation/traceability.md) · [README](../README.md).
- 과거 11장 고정 조건 취소, 신규 10장 재설계. 공식 미션·평가 원문과 백업 유지. [제공 ZIP](../agent-app-leak.zip) 무결성 확인, 앱 실행 미검증. 공식 미션 문서에는 자료 정리 당시의 미등록 기록이 남아 있다.

| 단계 | 상태 | 근거 |
|---|---|---|
| 01 미션 원문 분석 | DONE | 제공 원문 확보 |
| 02 공식 평가항목 분석 | DONE | 20개 원문·ID 유지 |
| 03 평가 대응 사전 설계 | DONE | 답변·근거·재현·심화 초안 20개, 시험 미실시 |
| 04 학습 목차 검토 및 연결 | DONE | 현행 10장과 평가 ID 연결 |
| 05 장별 따라하기 교안 | COMPLETE | 현행 10장 중 제1~10장 작성 완료 (10/10); 기존 자료 유지 |
| 06 장별 실습 및 개발 | IN_PROGRESS | 실습 문서 10/10, 기존 사전 점검·PID 관측 도구, 격리 앱 시험기와 실측 보고서 3건 |
| 07 실제 검증 및 근거 확보 | IN_PROGRESS | 기존 기능 판정 14 PASS / 1 FAIL, 필수 4/6. CPU 재시험 2건 FAIL, 추가 검증은 공급자 조건 확인까지 BLOCKED |
| 08 평가 대응 자료 최종 완성 | IN_PROGRESS | 문항별 답변·설명·근거·재현 20/20 연결. 기술·증거·형식 7/20 검증, E03 미충족 |
| 09 발표 및 포트폴리오 제작 | DONE | Markdown 슬라이드·대본·증거 시연·포트폴리오 정리. 발표 직접 수행은 미실시 |
| 10 독립 모의 평가 및 최종 인수 | IN_PROGRESS | 20개 기존 질문과 재현 체크리스트 준비. 사용자 수행·독립 검증 미실시 |

## 문서 표준화
초기 표준화 6종 반영 후 사용자 요청에 따라 AGENTS/README_TEMPLATE/README/mission-profile/progress 5종 갱신. 추적표·공식 원문·백업 유지. 이번 범위는 개발·배포·실습이 아님. 다음 작업은 승인된 장 또는 요청 범위만 수행한다.

## 이전 이력
[표준화 전 진행 기록](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics/blob/af882a3ccc2d0ffb45aa3d906498509eaa555092/docs/progress.md). [기존 자료](../backup/).

## 평가 우선 적용
[평가 현장 안내](evaluation/EVALUATION_GUIDE.md). DRAFTED 20/20, 실제 VERIFIED/REPRODUCED/REHEARSED/READY 각 0/20. 다음은 장별 교안·실습과 해당 평가 자료 보완이다.

## 현행 제1장 작성 기록

- [교안](chapters/01-mission-and-os-failures.md) · [실습](labs/01-mission-and-os-failures.md): 문서 작성 완료.
- 관련 기초 평가 ID: B4-2-E01, B4-2-E03, B4-2-E05, B4-2-E07, B4-2-E08, B4-2-E11, B4-2-E12, B4-2-E13, B4-2-E14, B4-2-E15, B4-2-E17, B4-2-E18. 기존 추적표 및 공식 원문 유지.
- 실제 명령 실행·미션 구현·시험 증거·학습자 숙달: NOT_VERIFIED. 다음: 제2장. 격리 환경과 선행 미션 준비.

## 현행 제2장 작성 기록

- [교안](chapters/02-isolation-and-prerequisites.md) · [실습](labs/02-isolation-and-prerequisites.md): 작성 완료.
- 관련 기초·준비 평가 ID: B4-2-E01, B4-2-E02, B4-2-E03, B4-2-E04, B4-2-E05, B4-2-E06, B4-2-E08, B4-2-E09, B4-2-E10, B4-2-E11, B4-2-E18, B4-2-E20. 기존 추적표 및 공식 원문 유지.
- 실제 환경 설정·앱 실행·증거·학습자 숙달: NOT_VERIFIED. 다음: 제3장. 장애 재현 앱 실행 환경 구축.

## 현행 제3장 작성 기록

- [교안](chapters/03-diagnostic-app-environment.md) · [실습](labs/03-diagnostic-app-environment.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E02, B4-2-E03, B4-2-E04, B4-2-E05, B4-2-E06, B4-2-E08, B4-2-E20. 원문 및 추적표 유지.
- 실제 설정·실행·검증 증거·학습자 숙달: NOT_VERIFIED. 다음: 제4장. 관제 도구 및 증거 수집.

## 현행 제4장 작성 기록

- [교안](chapters/04-monitoring-and-evidence.md) · [실습](labs/04-monitoring-and-evidence.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E03, B4-2-E05, B4-2-E08, B4-2-E09, B4-2-E10, B4-2-E11, B4-2-E16, B4-2-E20. 원문·추적표 보존.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제5장. 메모리 누수와 보호 종료 분석.

## 현행 제5장 작성 기록

- [교안](chapters/05-memory-leak-and-guard.md) · [실습](labs/05-memory-leak-and-guard.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E02, B4-2-E09, B4-2-E12, B4-2-E16, B4-2-E17, B4-2-E18, B4-2-E19. 원문·추적표 보존.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제6장. CPU 과점유와 Watchdog 분석.

## 현행 제6장 작성 기록

- [교안](chapters/06-cpu-spike-and-watchdog.md) · [실습](labs/06-cpu-spike-and-watchdog.md): 작성 완료.
- 관련 평가 ID: B4-2-E03, B4-2-E04, B4-2-E10, B4-2-E13, B4-2-E17, B4-2-E19. 원문·추적표 유지.
- 사용자 VM 실행 및 실제 증거 NOT_VERIFIED. 다음: 제7장. 교착상태와 스레드 대기 분석.

## 현행 제7장 작성 기록

- [교안](chapters/07-deadlock-and-thread-wait.md) · [실습](labs/07-deadlock-and-thread-wait.md): 작성 완료.
- 관련 평가 ID: B4-2-E05, B4-2-E06, B4-2-E11, B4-2-E14, B4-2-E15, B4-2-E17, B4-2-E18, B4-2-E19. 원문·추적표 유지.
- 실제 제공 앱 미검증. 사용자 VM 및 평가 근거 NOT_VERIFIED. 다음: 제8장. 장애 분석 리포트 3건 작성.

## 현행 제8장 작성 기록

- [교안](chapters/08-three-incident-reports.md) · [실습](labs/08-three-incident-reports.md): 작성 완료.
- 보고서 초안 3건 작성 · 실제 증거 미검증. 평가 ID: B4-2-E07, B4-2-E08, B4-2-E15, B4-2-E17, B4-2-E19, B4-2-E20. 공식 추적표 유지.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제9장. 선택 과제: 스케줄링 알고리즘 추론.

## 현행 제9장 작성 기록

- [교안](chapters/09-scheduling-inference.md) · [실습](labs/09-scheduling-inference.md): 작성 완료.
- 선택 과제 모의 로그 분석 3/3 PASS. 실제 앱 정책과 사용자 숙달 NOT_VERIFIED.
- 공식 선택 과제 유지, 신규 평가 ID 없음. 다음: 제10장. 통합 검증과 실습 환경 복구.

## 현행 제10장 작성 기록

- [교안](chapters/10-integration-and-environment-recovery.md) · [실습](labs/10-integration-and-environment-recovery.md): 작성 완료. 확정 학습 목차 10/10장 완료.
- 증거 파일 구조 모의 시험 4/4 PASS. E07/E18/E20 연결. 실제 앱 장애·환경 복구·보고서 최종 제출·사용자 숙달 NOT_VERIFIED.
- 공식 원문·추적표 유지. 다음 단계는 실제 검증 및 근거 확보(07)이며 추가 장은 만들지 않는다.

## MISSION-DEV-20261212-01

2026-12-12 KST에 기존 B4-2 CLI 세션에서 수행했다. 작업 경로와 Git 루트는 `/home/metastudy9997479/workspaces/codyssey-ai-team-tools-linux-diagnostics`다. 깨끗한 로컬 `main`은 `a815e0fd97b33256f91f611838cce8054cdff382`였다. 원격 `MetaStudy999/codyssey-ai-team-tools-linux-diagnostics`의 `main`이 그 후손임을 확인하고 `c63ffecefe53de57eb2a83cba88792a1f3d97110`에서 `codex/b4-2-mission-dev-20261212-01`을 만들었다.

### 단계 06 — 도구 및 보고서

- [진단 도구](../scripts/diagnostics.sh)는 일반 계정·환경 변수·테스트 키·경로·실행 파일 형식·TCP 15034 리슨 상태를 사전 점검한다. 기존 동일 계정 PID의 시작 판별값, 상주 메모리(RSS), 구간 CPU, `ps -L`과 UTC 시각을 새 폴더에 기록한다. 실행·종료 제어는 기존 격리 실습 절차를 따른다.
- [OOM](reports/oom.md) · [CPU](reports/cpu.md) · [Deadlock](reports/deadlock.md) 보고서에 전후 비교 항목, 수집할 로그, 해석 기준을 기록했다. 장애 관측값과 종료 로그는 모두 `NOT_VERIFIED`다.

### 단계 07 — 실행 환경과 시험

Linux `7.2.12-orbstack-00394-gbecdd6130068` x86_64, Bash 5.2.21, procps-ng 4.0.4, 일반 계정에서 실행했다. 앱 장애 대신 임시 설정 파일과 정상 종료하는 `sleep`을 도구 시험에 사용했다.

| 명령 또는 검사 | 기대 결과와 실제 결과 | 상태 |
|---|---|---|
| `sha256sum agent-app-leak.zip`, `unzip -tq agent-app-leak.zip`, `zipinfo -l agent-app-leak.zip` | CRC 오류 0건. 실행 파일 2개와 `__MACOSX` 항목 2개. ZIP SHA-256 `249c9c2841718cb29ef2ed680668f328f5ee253354090225347e130a2e456641` | PASS |
| `unzip -p agent-app-leak.zip <항목명> \| file -` | `agent-leak-app-x86`은 x86-64 ELF, `agent-leak-app-arm64`는 AArch64 ELF. 실행 없이 형식과 아키텍처 확인 | PASS |
| `bash -n` 및 `shellcheck scripts/diagnostics.sh tests/diagnostics-smoke.sh` | 두 스크립트 각각 `bash -n` 종료 0, ShellCheck 진단 0건 | PASS |
| `bash tests/diagnostics-smoke.sh` | 사전 점검의 정상·경계·오류 입력 10/10, `sleep` PID 관측·형식·정상 종료 검출 및 잘못된 PID/경로 6/6. 점유 포트 분기는 미실행 | PASS 16/16 (도구 시험) |
| [제10장 실습 10.1](labs/10-integration-and-environment-recovery.md)의 `bash test_check_evidence.sh` | 기존 코드 그대로 실행. 세 종류 모의 증거 폴더 인식과 빈 `threads.log` 거부 | PASS 4/4 (모의 회귀) |
| `python3`로 `docs/reports/{oom,cpu,deadlock}.md` 구조 검사 | 세 문서 모두 `[Bug]` 제목, 원문 순서의 네 제목, Before/After 표와 미검증 상태를 갖춤 | PASS 3/3 (문서 형식) |
| `bash -n ../codyssey-ai-team-tools-linux-monitor/backup/scripts/monitor.sh` 및 정적 검토 | 선행 로컬 HEAD `c05a4f6b794cd12dc0f690a8f9a232f2359ce1e3`의 보관본 구문 정상. 4-1 계정·바이너리·로그 전용이며 CPU와 메모리는 호스트 지표. 실제 4-1 대상 실행 증거 미확보 | PASS (구문) / NOT_VERIFIED (선행 실행) |
| `cat /sys/fs/cgroup/cpu.max /sys/fs/cgroup/memory.max /sys/fs/cgroup/pids.max` 및 격리 상태 조회 | 각각 `max 100000`, `max`, `max`. 현재 cgroup은 읽기 전용이며 전용 복구 콘솔과 제한을 갖춘 승인 환경 미확보. `unshare --user --map-current-user --net` 내부에서 `socket.socket()` 확인은 `EPERM`으로 실패 | FAIL (현재 샌드박스의 소켓 시험) / BLOCKED (실행 환경) |
| B4-2-T02 앱 정상·오류 부트와 리슨, B4-2-T03~T05 조치 전후, B4-2-T06 장애 실행 후 복구 | 4-1 실제 근거와 자원 제한 및 복구 수단을 확보한 환경 필요. 제공 앱 실행, 장애 실측 및 사용자 환경 검증 미실시 | NOT_VERIFIED |

### 단계 08 — 평가 ID별 근거

형식 한정 1/20, 실제 앱 장애 및 학습자 검증 0/20. 공식 20개 평가 ID는 기존 [추적표](evaluation/traceability.md)를 따른다.

| 평가 ID | 확보한 근거 또는 미검증 사유 |
|---|---|
| B4-2-E01 | [OOM](reports/oom.md). 정상 PID에서 RSS 수집 확인. 앱 RSS 상승과 MemoryGuard 종료 미관측 |
| B4-2-E02 | [OOM](reports/oom.md). `MEMORY_LIMIT` 전후 생존 시간 미관측 |
| B4-2-E03 | [CPU](reports/cpu.md). 구간 CPU 파일 생성 시험 통과. 실제 임계치 초과 및 Watchdog 종료 미관측 |
| B4-2-E04 | [CPU](reports/cpu.md). `CPU_MAX_OCCUPY` 전후 비교 미실행 |
| B4-2-E05 | [교착상태](reports/deadlock.md). 정상 PID 및 `ps -L` 수집 확인. 실제 앱의 자원·로그 정체 미관측 |
| B4-2-E06 | [교착상태](reports/deadlock.md). `MULTI_THREAD_ENABLE` 전후 재현 및 회피 미실행 |
| B4-2-E07 | 세 보고서의 GitHub Issue 형식 3/3 확인. 실제 장애 내용과 비교는 미검증 |
| B4-2-E08 | 수집기의 PID·시각 기록 확인. 실제 앱의 PID·시각·메시지 연결 미확보 |
| B4-2-E09 | 4-1 보관본 지표 범위 정적 확인 및 B4-2 PID별 RSS 수집 확인. 선행 도구 실측과 학습자 설명 미검증 |
| B4-2-E10 | [도구](../scripts/diagnostics.sh)의 `ps` 생존 기간 평균과 구간 CPU 계산을 확인. 실제 부하·학습자 설명 미검증 |
| B4-2-E11 | [도구](../scripts/diagnostics.sh)의 PID 생존·스레드 스냅샷 수집 확인. 실제 무응답 진단 순서와 시연 미검증 |
| B4-2-E12 | [OOM 원인 가설](reports/oom.md). 실제 보호 종료 및 학습자 설명 미검증 |
| B4-2-E13 | [Watchdog 원인 가설](reports/cpu.md). 실제 보호 종료 및 학습자 설명 미검증 |
| B4-2-E14 | [교착상태 원인 가설](reports/deadlock.md). 상호 배제·순환 대기 학습자 설명 미검증 |
| B4-2-E15 | [자원 보유·요청 대조 절차](reports/deadlock.md). 실제 순환 대기 로그 미확보 |
| B4-2-E16 | [조기 탐지 답변 초안](evaluation/answers.md#b4-2-e16). 실측 RSS 경보 기준과 학습자 설명 미검증 |
| B4-2-E17 | [심각도 판단 답변 초안](evaluation/answers.md#b4-2-e17). 실제 3종 장애 및 학습자 판단 미검증 |
| B4-2-E18 | [복합 장애 대응 초안](evaluation/answers.md#b4-2-e18). 실제 장애 근거와 판단 과정 미검증 |
| B4-2-E19 | [코드 개선 답변 초안](evaluation/answers.md#b4-2-e19). 실측 기반 검토 및 학습자 설명 미검증 |
| B4-2-E20 | [재수행 답변 초안](evaluation/answers.md#b4-2-e20). 10.1 모의 회귀 통과. 실제 복구·학습자 회고 미검증 |

### Git 기록

- 구현 및 시험 기록 커밋 `9efd44a6f8a8fc688945423becbc35a89d1f037b`, 브랜치 `codex/b4-2-mission-dev-20261212-01`.
- `git diff --cached --check` 종료 0. B4-2 교안·실습 각 10개와 공식 평가 질문 20개 유지 확인. 공식 미션·평가 원문, 백업 및 제공 ZIP은 기준 커밋과 동일하다.

## MISSION-NEXT-20261212-02

2026-12-12 KST. 기존 브랜치 `codex/b4-2-mission-dev-20261212-01`의 시작 HEAD와 원격이 `e1bdb92fd85ccfe883e9251a593b52d0a71f71e0`으로 일치했다. 시작 작업 트리는 깨끗했다. 4-1 인계 커밋 `1c081fcd9e218fbb426ce401055517f1f04d9583`에서 실제 x86 앱 부트·PID·TCP 15034 리슨과 `bin/monitor.sh` 기록을 확보했다. [제공 앱 시험 기록](evidence/2026-12-12-b4-2.md)

### 단계 06 — 격리 재현 준비

기존 `scripts/diagnostics.sh`를 그대로 사용했다. [실제 앱 시험기](../tests/diagnostics-live.sh)는 cgroup v2 CPU·메모리·프로세스 상한을 확인한 뒤 별도 파일시스템·PID·네트워크에서 제공 앱과 읽기 전용 4-1 `monitor.sh`를 실행한다. 4-1 시스템 지표, 앱 로그, B4-2 PID별 데이터를 분리 저장한다. 공식 미션·평가 원문, 10장 교안·실습, 백업과 제공 ZIP은 기준 커밋과 동일하다.

### 단계 07 — 실제 기능·복구 시험

| 명령 또는 검사 | 실제 결과 | 판정 |
|---|---|---|
| `systemd-run --user --wait --pipe --collect --quiet`에 CPU 100%, 768 MiB, 스왑 0, 48 태스크, 90초 상한을 적용하고 `bwrap --unshare-net --unshare-pid` 사용 | x86_64 Linux에서 제한값·전용 루프백 확인. 상세 인자와 작업별 실행 명령은 [격리 검증](evidence/2026-12-12-b4-2.md#실행-명령) | PASS (환경) |
| `bash -n tests/diagnostics-live.sh`, `shellcheck tests/diagnostics-live.sh` | 구문과 정적 검사 종료 0 | PASS (도구) |
| `tests/diagnostics-live.sh` 부트 10건 | 정상 및 하한 2건은 6/6 부트와 리슨. 오류 8건은 예상 원인과 종료 코드 1 | PASS 10/10 (T02) |
| `oom-before`, `oom-after` | 128→256 MB에서 생존 17→32초. RSS 증가·MemoryGuard 종료, cgroup OOM 증가 0 | PASS (T03) |
| `cpu-before`, `cpu-after`, `cpu-after-tty` | 30%에서는 60초까지 생존, 80%에서는 21초에 앱 종료. 가상 터미널 재시험에서 Watchdog SIGTERM 확인. 고한도 PID 구간 CPU 최고 3.96%, 실제 급등 미관측 | PASS 2 / FAIL 1 (T04의 세 판정) |
| `deadlock-before-low`, `deadlock-after-low` | CPU 30%에서 `true`는 두 워커 순환 대기, PID 유지, 구간 CPU 50개 0.00%. `false`는 60초까지 작업 로그 진행 | PASS (T05) |
| 결과의 `conditions.txt`, `listener.after`, `memory.before`, `memory.after` 대조 | 완전 수집 19건 모두 포트·앱 종료 확인, cgroup `oom_kill` 증가 0 | PASS (T06) |

실제 기능 판정은 **PASS 14 / FAIL 1**이다. 환경·구문 검사와 복구 확인 19/19는 별도 집계했다. 최초 샌드박스 내부 Bubblewrap 접근은 네트워크 소켓 제한으로 실패했고, 승인된 임시 사용자 서비스에서 격리와 자원 상한을 확인했다. 첫 교착상태 조건은 CPU 보호 종료에 가려져 추가 자료로 남겼다. `deadlock-after-low` 수집 중 시험기를 수정해 종료 기록 처리 오류 1건이 발생했다. 최종 판정은 구문·정적 검사 후 완료한 `deadlock-after-low-rerun`을 사용했다. 영구 증거는 [2026-12-12-b4-2.md](evidence/2026-12-12-b4-2.md), 원본은 `/tmp/b4-2-next-20261212.DTPhpqwo/`에 있다.

### 단계 08 — 평가 ID별 판정

| 평가 ID | 판정과 증거 |
|---|---|
| B4-2-E01 | PASS. PID별 RSS 증가, MemoryGuard 로그, 종료 코드 137 확인 |
| B4-2-E02 | PASS. 128→256 MB에서 생존 시간 17→32초 |
| B4-2-E03 | FAIL. 앱 내부 부하 임계 위반과 Watchdog는 관측했지만 실제 PID 구간 CPU가 급등하지 않음 |
| B4-2-E04 | PASS. 30%에서 60초 이상 생존, 80%에서 앱이 21초에 종료 |
| B4-2-E05 | PASS. PID 18 생존, 약 50초간 0.00% CPU와 근사한 RSS 범위, 작업 로그 정체 및 futex 대기 |
| B4-2-E06 | PASS. `true` 순환 대기, `false` 작업 로그 지속 |
| B4-2-E07 | PASS. 세 보고서의 현상·증거·원인·조치 형식 확인 |
| B4-2-E08 | PASS. 세 보고서에 PID·UTC 시각·핵심 앱 로그 연결 |
| B4-2-E09 | NOT_VERIFIED. 4-1 시스템 지표와 B4-2 PID RSS 측정 근거 확보, 학습자 설명 미실시 |
| B4-2-E10 | NOT_VERIFIED. 실제 PID CPU와 앱 내부 부하 및 시스템 지표 차이 확인, 학습자 설명 미실시 |
| B4-2-E11 | NOT_VERIFIED. PID·자원·스레드·마지막 로그 순서의 증거 확보, 학습자 시연 미실시 |
| B4-2-E12 | NOT_VERIFIED. MemoryGuard 및 커널 카운터 근거 확보, 학습자 설명 미실시 |
| B4-2-E13 | NOT_VERIFIED. Watchdog 로그 확보, 실제 PID 과점유 및 학습자 설명 미검증 |
| B4-2-E14 | NOT_VERIFIED. 자원 보유와 순환 대기 근거 확보, 학습자 설명 미실시 |
| B4-2-E15 | NOT_VERIFIED. 실제 A↔B 보유·요청 로그 확보, 학습자 추적 설명 미실시 |
| B4-2-E16 | NOT_VERIFIED. 실제 RSS 자료 확보, 조기 탐지 기준과 학습자 설명 미검증 |
| B4-2-E17 | NOT_VERIFIED. 세 실행 자료 확보, 학습자 심각도 판단 미실시 |
| B4-2-E18 | NOT_VERIFIED. CPU 보호가 교착상태보다 먼저 발생한 사례 확보, 동시 장애와 학습자 판단 미검증 |
| B4-2-E19 | NOT_VERIFIED. 조치 및 원인 보고서 보완, 학습자 개선 설명 미실시 |
| B4-2-E20 | NOT_VERIFIED. 격리 포트·PID 복구 완료 확인, 학습자 회고 및 설명 미실시 |

필수 요구는 R02·R03·R05·R06 **4/6**을 검증했다. R04의 실제 PID CPU 급등이 남아 있으며 R01의 세 보고서 중 CPU 증거도 같은 항목의 영향을 받는다. 승인된 환경에서 관측 가능한 실제 과점유 조건 또는 제공 측의 재현 절차를 확보한 후 T04를 재시험하고, 결과를 CPU 보고서에 추가한다. x86_64 격리 시험 기준이며 ARM64와 학습자 환경·직접 수행은 미검증이다.

## MISSION-FINAL-PREP-20261212-03

2026-12-12 KST. 기존 브랜치 `codex/b4-2-mission-dev-20261212-01`의 작업 트리가 깨끗했고 시작 HEAD와 원격은 `67d03b2e4de733d944a27b2fac811c0688b28aa9`로 일치했다. 각 10장의 교안·실습과 평가 20개, 공식 원문·백업·제공 바이너리를 보존했다. 이번 실행은 CPU 사례 2건이다. 메모리 및 교착상태의 근거는 기존 실측 기록을 사용했다.

### CPU 재시험 및 판정

동일 제공 앱과 4-1 관제 파일을 사용했다. `CPU_MAX_OCCUPY=80`에서 0.1초 스레드 관측을 추가하고, 다음 실행에서 공식 설정 상한인 100%로 변경했다. CPU 1개·메모리 768 MiB·스왑 0·48 태스크와 전용 네트워크를 모두 유지했다. [실행 명령·원본 경로·발췌](evidence/2026-12-12-b4-2-cpu-retest.md)

| 명령 또는 검사 | 실제 결과 | 상태 |
|---|---|---|
| `systemd-run --user ... /bin/bash tests/diagnostics-live.sh cpu-80-threads` | 28초 후 Watchdog SIGTERM. PID 1초 최고 4.95%, 스레드 0.1초 최고 30.0%. cgroup 제한 1회, 561 µs | FAIL (실제 PID 과점유) |
| 같은 명령의 `cpu-100-threads` | 39초 후 Watchdog SIGTERM. PID 1초 최고 4.95%, 스레드 0.1초 최고 50.0%(두 표본). cgroup 제한 증가 0회 | FAIL (실제 PID 과점유) |
| 두 사례에서 `conditions.txt`, `listener.after`, `memory.before`, `memory.after`, `top-threads.error` 확인 | 앱 PID·포트 정리 2/2, cgroup OOM 변화 없이 수집 완료 | PASS (정리 및 수집) |
| `bash -n tests/diagnostics-live.sh`, `shellcheck tests/diagnostics-live.sh`, `git diff --check` | 구문·정적 검사와 변경 검사 종료 0 | PASS |
| 발표·평가 자료의 링크, 20문항 원문, 시연 명령 확인 | 기존 10장/20문항 유지, 저장된 증거를 읽는 명령과 문서 구조 확인 | PASS (자료) |

이번 CPU 과점유 재시험 판정은 **0 PASS / 2 FAIL**이다. 같은 요구의 두 재시험 결과는 별도 집계하며, 기존 기능 판정 14 PASS / 1 FAIL과 필수 요구 4/6은 유지했다. `T04/R04/E03`은 FAIL, `R01`은 CPU 필수 증거가 남아 NOT_VERIFIED다. Watchdog 종료와 `E04` 설정 전후 비교는 기존 PASS 근거를 유지한다. 공급자 조치는 이 빌드에서 실제 PID 과점유를 일으키는 공식 재현 절차와 지표·임계치 정의를 요청하는 것이다.

### 단계 08–10 산출물

- **08 진행 중.** 기존 평가 ID별 [답변·설명·근거·재현](evaluation/EVALUATION_GUIDE.md)을 20/20 연결했다. PASS는 E01·E02·E04~E08, FAIL은 E03, 나머지 12개는 NOT_VERIFIED다. 학습자 설명·재현 및 공식 평가는 미실시다.
- **09 자료 완료.** [슬라이드](presentation/slides.md), [대본](presentation/script.md), [실측 로그 시연 절차](presentation/demo.md), [포트폴리오](presentation/portfolio.md)를 작성했다. 포트폴리오에는 실제 수행 범위와 확인되지 않은 기여를 표시했다.
- **10 준비만 완료.** 기존 [모의 평가 질문](evaluation/rehearsal.md)과 [직접 재현 체크리스트](evaluation/checklist.md)를 연결했다. 학습자 직접 수행과 독립 검증은 미실시다.

변경 파일은 `tests/diagnostics-live.sh`, `README.md`, `docs/progress.md`, `docs/reports/cpu.md`, `docs/evidence/2026-12-12-b4-2-cpu-retest.md`, `docs/evaluation/{EVALUATION_GUIDE,answers,explanations,evidence,reproduction,traceability,rehearsal,checklist}.md`, `docs/presentation/{slides,script,demo,portfolio}.md`다.

## MISSION-CLOSEOUT-20261212-04

2026-12-12 KST. 기존 브랜치 `codex/b4-2-mission-dev-20261212-01`의 로컬·원격 시작 HEAD `40f45248ea8eb109822eca5d99fd81bc17f55215`와 깨끗한 작업 트리를 확인했다. T04/R04/E03만 검토했다. 10장 교안, 평가 20개, 공식 원문, 제공 파일 및 기존 관측 기록을 기준으로 삼았다.

| 확인 | 명령·자료 | 결과 |
|---|---|---|
| 제공 원문 및 빌드 | `docs/mission.md` §4.1·4.3·8.2·9, Notion 따라하기·평가 참고 자료, `git hash-object`, `sha256sum`, `unzip -tq`, x86 항목의 `file -` | ZIP 및 x86 해시 일치. 동일 빌드의 릴리스 버전·공식 과점유 재현 입력·내부 지표 산식 미확인 |
| 보존 로그만 재검산 | `python3 - /tmp/b4-2-final-prep-20261212.Zux6FM7J`로 이전 80%·100% 실행 자료 대조 | PASS. Watchdog SIGTERM과 PID 1초 최고 4.95% 두 건, 스레드 최고 30.0%·50.0%, 해당 cgroup 제한 1회·0회를 확인 |
| 새 앱 실행 T04 | 실행 0건 | BLOCKED. 기존 실행과 구별되는 공식 재현 조건 미확보. 이전 두 실측의 FAIL 판정 유지 |

실행 결과 재검산, 조건 대조, 공급자 질문과 회신 요청 자료는 [CPU 공급자 확인 문서](evidence/2026-12-12-b4-2-cpu-closeout.md)에 있다. T04/R04/E03은 추가 검증 `BLOCKED`, R01은 CPU 필수 실측이 없어 `NOT_VERIFIED`다. 이전 Watchdog 종료와 E04 결과는 유효하다. 새 시험은 승인된 격리·상한·복구 안에서 판정할 수 있는 공식 조건이 확인된 경우에만 가능하다.

변경 범위는 이 진행 기록, CPU 확인 문서, CPU 보고서 및 E03 평가 안내·추적표다. 원격 저장소는 공개 상태이며 이번 공급자 확인 초안이 포함된 변경은 외부 전송 금지 범위에 따라 로컬 브랜치에만 기록한다.

## KP-IMPROVE-20261216

[개선 작업 계획 KP01~KP10](../harness/plans/kp01-kp10.md) · [구성도](design/architecture.md) · [함수 지도](design/function-map.md) · [데이터 계약](design/data-flow.md) · [검증 근거](evidence/2026-12-16-b4-2-improvements.md) · [발표 시각화](presentation/visual-evidence.md).

- KP01~KP06: 설계·경로·함수 해설·설정 기준·읽기 전용 CSV/JSON 분석·시각화 자료 반영. 기존 Bash 실행 경로와 명령을 그대로 두고 주석만 보강했다. 제공 앱·기존 실습·시험기·공식 원문·10장 및 20문항 보존.
- KP07: 단위시험 9/9, 일반 PID 안전 시험 3/3, 셸 문법 4/4. 수동 CI 실행 및 기존 제공 앱 재시험은 미실행. CPU 실제 과점유 BLOCKED, 이전 FAIL 유지.
- KP08~KP09: README의 기존 10장 목차와 평가 문항 추적을 보존하면서 코드·데이터·평가·발표 연결 및 오래된 상태 설명 보정. 발표 원고/대본/직접 시연은 실제 학습자 수행과 구별한다.
- KP10: 기존 개발 브랜치에 비파괴 반영하며 main 병합은 이번 범위 밖. 후속 검증은 CPU 공식 조건, 과거 원시 로그 확보, 학습자 직접 수행 및 공식 평가에 한정한다.

## KP-CI-20261216

2026-12-16 KST. 기본 브랜치에 없는 수동 워크플로를 직접 실행할 수 없어, 기존 개발 브랜치의 코드·시험·CI 변경 시에만 안전 검증을 실행하도록 설정한다. 배포, 제공 앱 실행, 원시 로그 공개 및 main 병합은 범위 밖이다. 기존 시험 결과·공식 평가 판정은 유지한다. GitHub Actions 실행 여부 및 결론은 실제 실행 결과를 확인할 때 별도 기록한다.

원격 안전 검증에서 GitHub Actions 작업 `49628767619` / `152843745263`의 완료·성공을 확인했다. 시험 대상 커밋은 `80d778b4a4d168e6bc6b30f45c23f868d2d85c74`다. Bash 문법 4/4, 단위시험 9/9, 일반 프로세스 연동 및 경계 3/3 PASS. [원격 증거](evidence/2026-12-16-b4-2-github-actions.md). KP-T06을 PASS로 갱신하며 기존 장애·학습자 상태는 유지한다. CPU 확인 이슈 #1은 조회 당시 답변이 없었다.

## FP-FINAL-PREP-20261216

[FP01~FP10 계획](../harness/plans/fp01-fp10.md) · [검증 기록](evidence/2026-12-16-b4-2-final-prep.md).

- FP01/03/04/05/06/07: 공식 6요구와 20문항, 3건 보고서 형식, 빠른 답변, 읽기 전용 시연, 기존 10개 발표 주제 및 8분 대본, 입문자 코드 해설 준비 완료. 기준 문서·보고서 원본·소스·시험·제공 ZIP·기존 실습을 보존한다.
- FP02: 공식 CPU 재현 조건 확인 대기(BLOCKED). 이슈 #1 댓글 0건, 외부 문의 초안 미전송, 신규 제공 앱 실행 0건.
- FP08/09: 모의 평가 기록지·제출 준비 완료, 실제 학습자 수행과 공식 제출은 미실시.
- FP10: 문서 정적 검사 및 원본 보존 대조 후 별도 문서 브랜치로 반영하는 범위. main 병합은 별도 승인 대상이다.
- 기존 필수 4/6 PASS, 평가 7/20 PASS, 이전 안전 CI 16/16 PASS 유지. 실제 CPU 및 직접 수행·공식 평가 미검증을 완료로 바꾸지 않는다.

## IP-INTEGRITY-20261216

[IP01~IP10 계획](../harness/plans/ip01-ip10.md) · [검증 기록](evidence/2026-12-16-b4-2-integrity.md) · [증거 무결성](evidence/integrity.md).

- 새 clock.log와 목표/실제 표본 수 검증 및 UTC 시계 보정 경고, 읽기 전용 CPU 텍스트 요약을 추가한다. 기존 CSV/JSON·수집 명령·로그 열 유지.
- 기록 문서 9개 SHA-256 확인, 활성 문서 상대 링크·앵커·제한된 Mermaid 구문 검사, 기본 브랜치와 지정 브랜치의 안전 자동 검증을 준비한다.
- 임시 Linux 검증: Bash 4/4, 단위시험 28/28, 일반 프로세스 연동/경계 3/3, 기존 증거 해시 9/9, 인공 변조 탐지 PASS. 활성 문서 검사 오류 0. 기존 공식 판정 4/6, 7/20 및 CPU 실측 미충족 유지. 사용자의 직접 수행과 실제 제공 앱 재실행, 배포 범위는 제외한다.

## 2026-12-17 사용자 현장 실습

[현장 증거 색인](evidence/2026-12-17-b4-2-user-field.md) · [보고서 3건](reports/README.md#2026-12-17-사용자-현장-실습-보고서). 기존 기록은 해당 시점의 역사로 유지한다. iMac OrbStack x86_64에서 정상 부트와 장애 비교 6개 조건의 사용자 제공 출력을 확인했다. B4-1 cron, PID 17259 리스너 및 14:11:02 KST까지 관제 기록 확인. 부트 외부 정리 오류는 사용자 수동 정리로 별도 처리했다.

단계 06/07: 사용자 현장 실행 및 출력 확보. 단계 08: 새 보고서 3건과 공식 평가 ID 연결. 단계 10: 구두 시연·공식 평가 미검증. 기존 4/6, 7/20 유지(CPU 실제 PID 과점유 미입증). 원시 로그 전체 독립 검증은 미실시. 소스·10장 교안·실습·원문·기존 해시 고정 증거 유지.

## 2026-12-17 B4-2 최종 검증 및 평가 보완

- **DONE** CP01·CP02·CP03·CP04·CP05·CP07·CP08·CP09·CP10. 기준 커밋과 GitHub main 일치, B4-1 cron·TCP 15034·관제 갱신, 현장 원본 126개, 메모리·교착, 병합 보고서 3건을 확인했다. 사용자 수락 후 20문항 모두 입문자 설명, 함수와 소스 경로, 읽기 전용 명령, 실제 근거 및 다이어그램을 연결했다. [최종 현장 검증](evidence/2026-12-17-b4-2-final-verification.md) · [문항별 입문자 안내](evaluation/2026-12-17-b4-2-field-review.md)
- **BLOCKED** R04/E03. CP06 현장 실측은 실제 PID CPU 급등 기준 미충족(FAIL)이다. 설정 30%→80% 전후 비교 E04는 PASS다. 공급자 조건 확인과 현장 Watchdog 종료 근거가 남았다.
- **DONE** 로컬 안전 회귀. Bash 문법 4/4, 단위시험 28/28, 일반 프로세스 연동 및 경계 3/3, 사전 점검·수집기 스모크 시험 16/16, 기존 공개 증거 해시 9/9를 확인했다.
- **NOT_VERIFIED** 수집 시점의 원본 해시 비교, 학습자 구두 설명·직접 재현 및 공식 채점. 현장 원본과 현 시점 SHA-256 목록은 로컬 보관 범위다.

## 2026-12-17 네이토 평가 보완

- #9·10·11·13~20의 11개 대응을 [보완 문서](evaluation/2026-12-17-naeto-remediation.md)에 연결했다. 새 PID 관제 스크립트와 RSS 경보 분석기, 기존 수집 명령 옵션 주석, 세 현장 보고서 및 공식 문항별 재평가 답변을 보강했다.
- [안전 검증](evidence/2026-12-17-naeto-remediation-verification.md): 셸 구문 5/5, 단위 41/41, 일반 PID 연동·경계 6/6, 기존 증거 해시 9/9, 문서 검사 오류 0. 기존 바이너리·B4-1 운영 관제·공식 원문은 변경하지 않았다.
- 실제 제공 앱 재실행·CPU 과점유·현장 앱 호출 스택 미확보, 학습자 직접 설명 및 네이토 공식 재채점은 별도 확인 대상이다. 운영 상시 감시·알림 연동은 제안이며 신규 스크립트는 유한 관측 창 종료 후 경보를 출력한다.

## 2026-12-17 간편 실행기 추가

- `AGENT_HOME` 누락 오류를 예방하기 위해 [run-app.sh](../scripts/run-app.sh)를 구현했다. 기존 격리 시험기에 환경 설정과 앱 실행을 위임하고, 호스트의 사전 조건을 검사한 뒤 제한된 사용자 systemd 단위를 시작한다. 고유 증거 폴더와 종료 결과를 기록하며 부트 성공과 단순 관측 성공을 구분한다.
- [검증 기록](evidence/2026-12-17-run-app-verification.md): Bash 6/6, 단위 53/53, 안전 연동 6/6, 기존 증거 해시 9/9. 실제 `boot` 실행 요청은 검증 환경의 ZIP·cgroup·systemd 조건 부족으로 안전하게 차단됐다. 실제 제공 앱의 현장 부트는 BLOCKED이며 기존 장애/평가 판정은 변경하지 않는다.

## 2026-12-18 입문자 관제 간편 실행

- DONE: [run-monitor.sh](../scripts/run-monitor.sh)에서 실행 중 앱 자동 선택, 안전한 연습 및 기존 격리 실행기 기반 사례 분석, 한글 결과 안내와 로그 위치를 제공한다. 기존 수집기·분석기·4-1 관제는 수정하지 않는다.
- 검증: 단위시험 61/61, 안전 연동/경계 6/6, Bash 문법 7/7, 기존 증거 해시 9/9 PASS. [실제 검증 기록](evidence/2026-12-18-run-monitor-verification.md).
- NOT_VERIFIED: 사용자 환경의 실제 앱 관제, 장애 재현, 공식 평가 및 학습자 직접 시연.
