# B4-2 요구사항·평가·검증 추적표

[공식 요구사항](../mission.md) · [공식 평가 원문](criteria.md). 내부 ID이며 공식 배점이 아니다. 세부 조건은 원문을 우선한다. 문항별 답변·설명·근거·재현은 [평가 현장 안내](EVALUATION_GUIDE.md), 최신 시험은 [미션 진행 기록](../progress.md#mission-final-prep-20261212-03)에 있다.

## 필수 요구사항 및 시험 계획

| REQ-ID | 원문 절 | 요구사항 | TEST-ID / 계획 | 코드·증거 | 상태 |
|---|---|---|---|---|---|
| B4-2-R01 | 2.1~2.3 | PDF 또는 저장소 링크·Issue 형태 리포트 3건·필수 증거 및 비교 | B4-2-T01: 3건의 템플릿·증거·결과 확인 | [OOM](../reports/oom.md) · [CPU](../reports/cpu.md) · [Deadlock](../reports/deadlock.md) | NOT_VERIFIED (실제 PID CPU 급등 증거) |
| B4-2-R02 | 4.1 | 일반 계정·필수 환경변수·15034·secret.key·권한·범위 | B4-2-T02: 정상 부트 및 잘못된 조건 실패 검증 | [제공 앱 부트 및 오류 시험 10건](../evidence/2026-12-12-b4-2.md#제한-및-부트-관측) | PASS (x86_64 격리) |
| B4-2-R03 | 4.2 | 물리 메모리 상승·MemoryGuard 종료·MEMORY_LIMIT 비교(최소 2회) | B4-2-T03: 프로세스 메모리 추이 및 종료 전후 로그/생존시간 | [RSS·종료 및 17→32초](../reports/oom.md) | PASS |
| B4-2-R04 | 4.3 | 프로세스별 CPU 급증·Watchdog 보호 종료·CPU_MAX_OCCUPY 비교 | B4-2-T04: CPU 수치·SIGTERM 등 로그·생존시간 | [실측 결과](../evidence/2026-12-12-b4-2-cpu-retest.md#관측-결과) · [공급자 확인 문서](../evidence/2026-12-12-b4-2-cpu-closeout.md) | BLOCKED (새 공식 재현 조건 대기, 이전 실측 2건 FAIL) |
| B4-2-R05 | 4.4 | PID 유지·자원/로그 정체·스레드 대기·MULTI_THREAD_ENABLE 비교 | B4-2-T05: ps/top -H/ps -L 및 마지막 로그 비교 | [PID 유지·순환 대기·모드 변경](../reports/deadlock.md) | PASS |
| B4-2-R06 | 6~7 | 격리 실행·역공학 금지·표준 Linux 도구 | B4-2-T06: 환경/도구·제약 준수 확인 | [격리 상한·커널 OOM 및 복구](../evidence/2026-12-12-b4-2.md#결과-집계-및-복구) | PASS (x86_64 격리) |

## 평가 문항별 추적 (원문 순서, 줄바꿈만 정리)

| EVAL-ID | 공식 평가 문항 | 관련 REQ / TEST | 답변·시연·증거 | 학습 장 / 준비 상태 | 시험 상태 |
|---|---|---|---|---|---|
| B4-2-E01 | [OOM] 메모리 사용량이 선형적으로 증가하다가 프로세스가 강제 종료되는 패턴이 로그에 기록되어 있는가? | B4-2-R03 / B4-2-T03 | [answers](answers.md#b4-2-e01) · [evidence](evidence.md#b4-2-e01) · [reproduction](reproduction.md#b4-2-e01) · [실측 근거](../reports/oom.md) | 4·5장 / DRAFTED | PASS |
| B4-2-E02 | [OOM] 환경변수(`MEMORY_LIMIT`) 조정 후 프로세스 생존 시간이 늘어난 Before & After 비교 결과가 있는가? | B4-2-R03 / B4-2-T03 | [answers](answers.md#b4-2-e02) · [evidence](evidence.md#b4-2-e02) · [reproduction](reproduction.md#b4-2-e02) · [실측 근거](../reports/oom.md) | 5장 / DRAFTED | PASS |
| B4-2-E03 | [CPU] CPU 사용률이 임계치를 초과하여 프로세스가 종료되는 패턴이 로그에 기록되어 있는가? | B4-2-R04 / B4-2-T04 | [answers](answers.md#b4-2-e03) · [evidence](evidence.md#b4-2-e03) · [reproduction](reproduction.md#b4-2-e03) · [공급자 확인 문서](../evidence/2026-12-12-b4-2-cpu-closeout.md) | 4·6장 / DRAFTED | BLOCKED (실제 PID 과점유 기준 확인 대기, 이전 실측 2건 FAIL) |
| B4-2-E04 | [CPU] 환경변수(`CPU_MAX_OCCUPY`) 조정 후 프로세스 종료 여부/생존 시간이 변화한 Before & After 비교 결과가 있는가? | B4-2-R04 / B4-2-T04 | [answers](answers.md#b4-2-e04) · [evidence](evidence.md#b4-2-e04) · [reproduction](reproduction.md#b4-2-e04) · [실측 근거](../reports/cpu.md) | 6장 / DRAFTED | PASS (종료 여부·시간 비교) |
| B4-2-E05 | [Deadlock] 프로세스가 살아있으나(PID 존재) CPU/메모리 변화 없이 로그가 멈춘 상태를 식별했는가? | B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e05) · [evidence](evidence.md#b4-2-e05) · [reproduction](reproduction.md#b4-2-e05) · [실측 근거](../reports/deadlock.md) | 4·7장 / DRAFTED | PASS |
| B4-2-E06 | [Deadlock] 환경변수(`MULTI_THREAD_ENABLE`) 조정 후 데드락 재현/회피 비교 결과가 있는가? | B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e06) · [evidence](evidence.md#b4-2-e06) · [reproduction](reproduction.md#b4-2-e06) · [실측 근거](../reports/deadlock.md) | 7장 / DRAFTED | PASS |
| B4-2-E07 | [Format] 3건의 리포트 모두 GitHub Issue 구조(현상 → 증거 → 원인 → 조치)를 갖추고 있는가? | B4-2-R01 / B4-2-T01 | [answers](answers.md#b4-2-e07) · [evidence](evidence.md#b4-2-e07) · [reproduction](reproduction.md#b4-2-e07) · [형식 검사](../progress.md#mission-dev-20261212-01) | 8·10장 / DRAFTED | PASS (형식) |
| B4-2-E08 | [Evidence] 리포트에 `PID`, 로그 타임스탬프, 핵심 로그 메시지가 포함된 증거(스크린샷 또는 로그 발췌)가 첨부되어 있는가? | B4-2-R01 / B4-2-T01; B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e08) · [evidence](evidence.md#b4-2-e08) · [reproduction](reproduction.md#b4-2-e08) · [실측 근거](../evidence/2026-12-12-b4-2.md) | 4·8장 / DRAFTED | PASS (PID·시각·핵심 로그) |
| B4-2-E09 | `monitor.sh`에서 메모리 증가 패턴을 추적하기 위해 사용한 명령어와 데이터 추출 방법을 구체적으로 답변할 수 있는가? | B4-2-R03 / B4-2-T03 | [answers](answers.md#b4-2-e09) · [evidence](evidence.md#b4-2-e09) · [reproduction](reproduction.md#b4-2-e09) | 4·5장 / DRAFTED | NOT_VERIFIED |
| B4-2-E10 | 프로세스의 CPU 사용률을 확인하기 위해 선택한 도구와 적용한 옵션의 의미를 구분하여 서술할 수 있는가? | B4-2-R04 / B4-2-T04 | [answers](answers.md#b4-2-e10) · [evidence](evidence.md#b4-2-e10) · [reproduction](reproduction.md#b4-2-e10) | 4·6장 / DRAFTED | NOT_VERIFIED |
| B4-2-E11 | 프로세스가 "살아있지만 멈춰있는 상태"를 진단하기 위해 어떤 도구를 어떤 순서로 사용했는지, 본인의 판단 흐름을 논리적으로 제시할 수 있는가? | B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e11) · [evidence](evidence.md#b4-2-e11) · [reproduction](reproduction.md#b4-2-e11) | 4·7장 / DRAFTED | NOT_VERIFIED |
| B4-2-E12 | 메모리 누수가 발생했을 때 애플리케이션의 메모리 보호 정책이 해당 프로세스를 강제 종료하는 이유를 설명할 수 있는가? | B4-2-R03 / B4-2-T03 | [answers](answers.md#b4-2-e12) · [evidence](evidence.md#b4-2-e12) · [reproduction](reproduction.md#b4-2-e12) | 5장 / DRAFTED | NOT_VERIFIED |
| B4-2-E13 | CPU 과점유 시 단일 프로세스를 종료하는 것이 시스템 보호에 왜 필요한지 근거를 제시할 수 있는가? | B4-2-R04 / B4-2-T04 | [answers](answers.md#b4-2-e13) · [evidence](evidence.md#b4-2-e13) · [reproduction](reproduction.md#b4-2-e13) | 6장 / DRAFTED | NOT_VERIFIED |
| B4-2-E14 | 교착 상태(Deadlock)가 발생하는 원리를 "상호 배제"와 "순환 대기" 개념으로 설명할 수 있는가? | B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e14) · [evidence](evidence.md#b4-2-e14) · [reproduction](reproduction.md#b4-2-e14) | 7장 / DRAFTED | NOT_VERIFIED |
| B4-2-E15 | 로그에서 스레드 간 순환 의존 관계(A→B, B→A)를 어떻게 파악했는지 추적 과정을 설명할 수 있는가? | B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e15) · [evidence](evidence.md#b4-2-e15) · [reproduction](reproduction.md#b4-2-e15) | 7·8장 / DRAFTED | NOT_VERIFIED |
| B4-2-E16 | 만약 이번 미션의 `agent-leak-app`이 실제 운영 서버에서 동작하고 있었다면, 메모리 누수를 장애 발생 전에 탐지하기 위해    현재의 `monitor.sh`를 어떻게 개선하겠는가? | B4-2-R03 / B4-2-T03 | [answers](answers.md#b4-2-e16) · [evidence](evidence.md#b4-2-e16) · [reproduction](reproduction.md#b4-2-e16) | 4·5장 / DRAFTED | NOT_VERIFIED |
| B4-2-E17 | 이번 미션에서 겪은 3가지 장애(OOM, CPU Spike, Deadlock) 중 실제 서비스 환경에서 가장 치명적인 것은 무엇이라고 생각하는가?    그 이유와 함께, 해당 장애를 근본적으로 예방하는 방법을 제안할 수 있는가? | B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e17) · [evidence](evidence.md#b4-2-e17) · [reproduction](reproduction.md#b4-2-e17) | 5·6·7·8장 / DRAFTED | NOT_VERIFIED |
| B4-2-E18 | 만약 동일한 서버에서 OOM과 Deadlock이 동시에 발생했다면, 어떤 순서로 트러블슈팅을 진행하겠는가? 우선순위 판단의 근거를 설명할 수 있는가? | B4-2-R03 / B4-2-T03; B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e18) · [evidence](evidence.md#b4-2-e18) · [reproduction](reproduction.md#b4-2-e18) | 5·7·10장 / DRAFTED | NOT_VERIFIED |
| B4-2-E19 | 이번 미션의 환경변수 조정은 임시 조치였다. 만약 소스 코드를 직접 수정할 수 있다면, 각 장애 유형별로 어떤 코드 레벨의 개선을 하겠는가? | B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05 | [answers](answers.md#b4-2-e19) · [evidence](evidence.md#b4-2-e19) · [reproduction](reproduction.md#b4-2-e19) | 5·6·7·8장 / DRAFTED | NOT_VERIFIED |
| B4-2-E20 | 다시 이 미션을 처음부터 수행한다면, 트러블슈팅 과정에서 어떤 점을 다르게 접근하겠는가? | B4-2-R01 / B4-2-T01; B4-2-R06 / B4-2-T06 | [answers](answers.md#b4-2-e20) · [evidence](evidence.md#b4-2-e20) · [reproduction](reproduction.md#b4-2-e20) | 2·4·8·10장 / DRAFTED | NOT_VERIFIED |

## 선택 과제와 검증 기록

스케줄링 추론(§5)은 선택. 로그의 교차 실행은 정책을 확정하는 증거가 아니며 가설을 구분한다. 확장 질문은 기술 설명 대상이다. 실행한 시험의 일시·환경·명령·기대/실제 결과와 평가 ID별 근거는 [진행 기록](../progress.md#mission-next-20261212-02)에 있다.

## 2026-12-16 분석·교육 연결 보강 (기존 공식 판정 유지)

[함수 지도](../design/function-map.md) · [데이터 계약](../design/data-flow.md) · [안전 검증](../evidence/2026-12-16-b4-2-improvements.md) · [발표 시각화](../presentation/visual-evidence.md). 새 분석기는 E08~E11에서 데이터 단위와 로그 대조의 설명을 보조한다. 미측정 값을 보정하거나 E03 장애 실측 및 E09~E20 학습자 수행을 대체하지 않는다. 필수 4/6 및 평가 7/20 기술·형식 판정은 유지한다.

## FP 최종 평가 준비 (2026-12-16)

[요구사항·20문항 빠른 검토](final-readiness.md) · [입문자 코드 해설](beginner-code-guide.md) · [직접 모의 평가 기록지](rehearsal-record.md). 공식 판정은 기존 4/6 및 7/20 유지, CPU 실제 PID 과점유 BLOCKED, 사용자 직접 수행 및 공식 평가 미실시.

## 2026-12-17 현장 실습 근거 연결

- **2026-12-17 사용자 현장 실습:** [현장 관측 및 한계](../evidence/2026-12-17-b4-2-user-field.md) · [보고서 3건](../reports/README.md#2026-12-17-사용자-현장-실습-보고서). 사용자 제공 터미널 출력 기반, 원본 전체·공식 평가 미검증. 기존 보존 및 기술 판정 유지.

| 요구·문항 | 추가 연결 | 기존 판정 |
|---|---|---|
| R01 / E07·E08 | [새 보고서 3건](../reports/README.md#2026-12-17-사용자-현장-실습-보고서) | R01 NOT_VERIFIED, E07·E08 형식 PASS |
| R02·R06 | [격리, 정상 부트, 정리 및 B4-1 최종 조회](../evidence/2026-12-17-b4-2-user-field.md) | PASS 유지 |
| R03 / E01·E02 | [메모리](../reports/2026-12-17-user/oom.md) | PASS |
| R04 / E03·E04 | [CPU](../reports/2026-12-17-user/cpu.md) | R04·E03 BLOCKED, E04 PASS |
| R05 / E05·E06 | [교착상태](../reports/2026-12-17-user/deadlock.md) | PASS |
| E09~E20 | [최종 평가 현황](final-readiness.md#2026-12-17-사용자-현장-평가-근거) | 학습자 설명 NOT_VERIFIED |
