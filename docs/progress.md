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
| 06 장별 실습 및 개발 | IN_PROGRESS | 실습 문서 10/10, 사전 점검·PID 관측 도구, 보고서 3건 작성 |
| 07 실제 검증 및 근거 확보 | BLOCKED | 제공 ZIP 검사와 도구 시험 완료. 실제 앱 부트·장애 3종·복구는 NOT_VERIFIED |
| 08 평가 대응 자료 최종 완성 | IN_PROGRESS | DRAFTED 20/20, E07 보고서 형식 확인. 실제 장애 근거 및 학습자 시연 0/20 |
| 09 발표 및 포트폴리오 제작 | TODO | 미작성 |
| 10 독립 모의 평가 및 최종 인수 | TODO | 사용자 수행 미실시 |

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
