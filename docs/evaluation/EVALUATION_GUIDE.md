# B4-2 실전 평가 현장 안내

공식 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [격리 시험](../evidence/2026-12-12-b4-2.md) · [CPU 재시험](../evidence/2026-12-12-b4-2-cpu-retest.md)

**12월 17일 현장 원본 기준** [20문항 입문자 안내와 실행 명령](2026-12-17-b4-2-field-review.md) · [최종 현장 검증](../evidence/2026-12-17-b4-2-final-verification.md). 아래 기존 답변은 작성 당시 실행의 수치를 보존한다.

**네이토 재평가 우선 확인:** [FAIL 11문항(#9·10·11·13~20) 보완 및 증거](2026-12-17-naeto-remediation.md). 신규 `scripts/monitor.sh`와 경보 시험, 현장 보고서 보완, 판단 절차 및 예방책을 연결했다. 기존 공식/실측 미확인 상태는 유지한다.

- **2026-12-17 사용자 현장 실습:** [현장 관측 및 한계](../evidence/2026-12-17-b4-2-user-field.md) · [보고서 3건](../reports/README.md#2026-12-17-사용자-현장-실습-보고서). 사용자 제공 터미널 출력 기반, 원본 전체·공식 평가 미검증. 기존 보존 및 기술 판정 유지.

위 문서가 기존 답변의 수치와 다를 경우 각각의 실행 날짜를 구분한다.

## 사전 점검

격리 VM/컨테이너와 자원 상한·관측 시간·종료 및 복구 절차를 확보한다. 운영 호스트에 부하를 유발하거나 바이너리를 역공학하지 않는다. 발표와 모의 평가는 보존한 실측 로그 확인부터 시작한다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. 실제 장애 관측 시간은 별도 설정한다. 실패 시 로그 보존·안전 종료·복구, 대체 캡처는 실제 확보 후 사용한다.

[체크리스트](checklist.md) · [모의 평가](rehearsal.md)

## B4-2-E01

**공식 질의:** [OOM] 메모리 사용량이 선형적으로 증가하다가 프로세스가 강제 종료되는 패턴이 로그에 기록되어 있는가?

**핵심 답변** PID 18에서 RSS가 18,088→146,108 KiB로 증가한 뒤 MemoryGuard 로그와 종료 코드 137을 관측했다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e01) · [explanations](explanations.md#b4-2-e01) · [evidence](evidence.md#b4-2-e01) · [reproduction](reproduction.md#b4-2-e01) · [expert-qa](expert-qa.md#b4-2-e01)

**검증 상태** PASS. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E02

**공식 질의:** [OOM] 환경변수(`MEMORY_LIMIT`) 조정 후 프로세스 생존 시간이 늘어난 Before & After 비교 결과가 있는가?

**핵심 답변** 128→256 MB로 조정하자 생존 시간이 17→32초로 늘었다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e02) · [explanations](explanations.md#b4-2-e02) · [evidence](evidence.md#b4-2-e02) · [reproduction](reproduction.md#b4-2-e02) · [expert-qa](expert-qa.md#b4-2-e02)

**검증 상태** PASS. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E03

**공식 질의:** [CPU] CPU 사용률이 임계치를 초과하여 프로세스가 종료되는 패턴이 로그에 기록되어 있는가?

**핵심 답변** Watchdog SIGTERM은 기록됐고 100% 설정의 0.1초 표본에서 50.0%가 관측됐다. 실제 PID 임계치 초과는 확인하지 못했다.

**학습:** 4·6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e03) · [explanations](explanations.md#b4-2-e03) · [evidence](evidence.md#b4-2-e03) · [reproduction](reproduction.md#b4-2-e03) · [expert-qa](expert-qa.md#b4-2-e03)

**검증 상태** 현재 BLOCKED. 이전 두 시험의 FAIL 근거는 실제 PID 과점유 임계치 초과 미관측이다. 학습자 직접 설명·시연 및 공식 평가는 미실시다. [공급자 확인 문서](../evidence/2026-12-12-b4-2-cpu-closeout.md)

## B4-2-E04

**공식 질의:** [CPU] 환경변수(`CPU_MAX_OCCUPY`) 조정 후 프로세스 종료 여부/생존 시간이 변화한 Before & After 비교 결과가 있는가?

**핵심 답변** CPU 설정 30%에서는 60초까지 생존했고 80%에서는 21초에 앱이 종료했다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e04) · [explanations](explanations.md#b4-2-e04) · [evidence](evidence.md#b4-2-e04) · [reproduction](reproduction.md#b4-2-e04) · [expert-qa](expert-qa.md#b4-2-e04)

**검증 상태** PASS. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E05

**공식 질의:** [Deadlock] 프로세스가 살아있으나(PID 존재) CPU/메모리 변화 없이 로그가 멈춘 상태를 식별했는가?

**핵심 답변** PID 18은 살아 있었고 약 50초간 구간 CPU 0.00% 표본 50개가 이어졌다. 작업 로그는 멈췄다.

**학습:** 4·7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e05) · [explanations](explanations.md#b4-2-e05) · [evidence](evidence.md#b4-2-e05) · [reproduction](reproduction.md#b4-2-e05) · [expert-qa](expert-qa.md#b4-2-e05)

**검증 상태** PASS. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E06

**공식 질의:** [Deadlock] 환경변수(`MULTI_THREAD_ENABLE`) 조정 후 데드락 재현/회피 비교 결과가 있는가?

**핵심 답변** 멀티스레드 모드 true에서는 순환 대기가 있었고 false에서는 작업 로그가 60초 동안 진행됐다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e06) · [explanations](explanations.md#b4-2-e06) · [evidence](evidence.md#b4-2-e06) · [reproduction](reproduction.md#b4-2-e06) · [expert-qa](expert-qa.md#b4-2-e06)

**검증 상태** PASS. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E07

**공식 질의:** [Format] 3건의 리포트 모두 GitHub Issue 구조(현상 → 증거 → 원인 → 조치)를 갖추고 있는가?

**핵심 답변** OOM·CPU·교착상태 보고서 3건에서 현상, 증거, 원인, 조치 순서를 확인했다.

**학습:** 8·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01

[answers](answers.md#b4-2-e07) · [explanations](explanations.md#b4-2-e07) · [evidence](evidence.md#b4-2-e07) · [reproduction](reproduction.md#b4-2-e07) · [expert-qa](expert-qa.md#b4-2-e07)

**검증 상태** PASS — 구조. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E08

**공식 질의:** [Evidence] 리포트에 `PID`, 로그 타임스탬프, 핵심 로그 메시지가 포함된 증거(스크린샷 또는 로그 발췌)가 첨부되어 있는가?

**핵심 답변** 세 보고서는 각 실행의 PID, UTC 시각, 핵심 앱 로그 및 보존 증거에 연결된다.

**학습:** 4·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01; B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e08) · [explanations](explanations.md#b4-2-e08) · [evidence](evidence.md#b4-2-e08) · [reproduction](reproduction.md#b4-2-e08) · [expert-qa](expert-qa.md#b4-2-e08)

**검증 상태** PASS — 증거 연결. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E09

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e09-monitorsh와-메모리-추적)

**공식 질의:** `monitor.sh`에서 메모리 증가 패턴을 추적하기 위해 사용한 명령어와 데이터 추출 방법을 구체적으로 답변할 수 있는가?

**핵심 답변** 4-1 monitor.sh는 시스템 MEM을 기록한다. 신규 B4-2 scripts/monitor.sh는 기존 PID 수집기를 호출해 ps의 RSS 열(KiB)과 실제 경과 초를 이용해 증가율을 기록한다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e09) · [explanations](explanations.md#b4-2-e09) · [evidence](evidence.md#b4-2-e09) · [reproduction](reproduction.md#b4-2-e09) · [expert-qa](expert-qa.md#b4-2-e09)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E10

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e10-도구-선택과-cpu-옵션)

**공식 질의:** 프로세스의 CPU 사용률을 확인하기 위해 선택한 도구와 적용한 옵션의 의미를 구분하여 서술할 수 있는가?

**핵심 답변** ps의 %CPU는 생존 기간 평균, /proc 차분은 약 1초 PID 구간, top -H는 0.1초 스레드 우선 관측이다.

**학습:** 4·6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e10) · [explanations](explanations.md#b4-2-e10) · [evidence](evidence.md#b4-2-e10) · [reproduction](reproduction.md#b4-2-e10) · [expert-qa](expert-qa.md#b4-2-e10)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E11

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e11-무응답-진단-흐름)

**공식 질의:** 프로세스가 "살아있지만 멈춰있는 상태"를 진단하기 위해 어떤 도구를 어떤 순서로 사용했는지, 본인의 판단 흐름을 논리적으로 제시할 수 있는가?

**핵심 답변** 리슨 PID를 확인하고 자원 표본, 작업 로그의 시간, ps -L의 대기 상태를 대조했다.

**학습:** 4·7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e11) · [explanations](explanations.md#b4-2-e11) · [evidence](evidence.md#b4-2-e11) · [reproduction](reproduction.md#b4-2-e11) · [expert-qa](expert-qa.md#b4-2-e11)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E12

**공식 질의:** 메모리 누수가 발생했을 때 애플리케이션의 메모리 보호 정책이 해당 프로세스를 강제 종료하는 이유를 설명할 수 있는가?

**핵심 답변** 앱 MemoryGuard 로그는 한도 초과 자체 종료를 보여 줬다. cgroup OOM 카운터는 증가하지 않았다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e12) · [explanations](explanations.md#b4-2-e12) · [evidence](evidence.md#b4-2-e12) · [reproduction](reproduction.md#b4-2-e12) · [expert-qa](expert-qa.md#b4-2-e12)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E13

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e13-cpu-과점유와-시스템-보호)

**공식 질의:** CPU 과점유 시 단일 프로세스를 종료하는 것이 시스템 보호에 왜 필요한지 근거를 제시할 수 있는가?

**핵심 답변** 과점유가 확인된 프로세스를 제한하거나 종료하면 다른 작업으로 영향을 넓히는 것을 줄일 수 있다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e13) · [explanations](explanations.md#b4-2-e13) · [evidence](evidence.md#b4-2-e13) · [reproduction](reproduction.md#b4-2-e13) · [expert-qa](expert-qa.md#b4-2-e13)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E14

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e14-교착상태의-네-조건)

**공식 질의:** 교착 상태(Deadlock)가 발생하는 원리를 "상호 배제"와 "순환 대기" 개념으로 설명할 수 있는가?

**핵심 답변** 각 워커가 잠근 자원을 보유한 채 상대가 잠근 자원을 기다렸고 대기 고리가 생겼다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e14) · [explanations](explanations.md#b4-2-e14) · [evidence](evidence.md#b4-2-e14) · [reproduction](reproduction.md#b4-2-e14) · [expert-qa](expert-qa.md#b4-2-e14)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E15

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e15-순환-대기-추적과-스택)

**공식 질의:** 로그에서 스레드 간 순환 의존 관계(A→B, B→A)를 어떻게 파악했는지 추적 과정을 설명할 수 있는가?

**핵심 답변** LOCK ACQUIRED를 보유, WAITING을 요청으로 표시하면 Thread-1→B→Thread-2→A→Thread-1이 된다.

**학습:** 7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e15) · [explanations](explanations.md#b4-2-e15) · [evidence](evidence.md#b4-2-e15) · [reproduction](reproduction.md#b4-2-e15) · [expert-qa](expert-qa.md#b4-2-e15)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E16

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e16-운영-관제-개선)

**공식 질의:** 만약 이번 미션의 `agent-leak-app`이 실제 운영 서버에서 동작하고 있었다면, 메모리 누수를 장애 발생 전에 탐지하기 위해    현재의 `monitor.sh`를 어떻게 개선하겠는가?

**핵심 답변** 신규 B4-2 monitor.sh는 PID와 시작 틱을 기록하고 RSS 증가율이 설정값 이상인 구간이 연속될 때 수집 창 종료 시 경고한다. 운영 상시 감시와 외부 알림은 후속 제안이다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e16) · [explanations](explanations.md#b4-2-e16) · [evidence](evidence.md#b4-2-e16) · [reproduction](reproduction.md#b4-2-e16) · [expert-qa](expert-qa.md#b4-2-e16)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E17

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e17-위험도와-예방)

**공식 질의:** 이번 미션에서 겪은 3가지 장애(OOM, CPU Spike, Deadlock) 중 실제 서비스 환경에서 가장 치명적인 것은 무엇이라고 생각하는가?    그 이유와 함께, 해당 장애를 근본적으로 예방하는 방법을 제안할 수 있는가?

**핵심 답변** 응답이 중요한 요청형 서비스에서는 PID는 살아 있으나 응답이 무기한 정체되는 교착상태를 가장 치명적으로 본다. 락 순서와 진행 감시로 예방한다. 호스트 OOM이 임박하면 그 위험을 우선한다.

**학습:** 5·6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e17) · [explanations](explanations.md#b4-2-e17) · [evidence](evidence.md#b4-2-e17) · [reproduction](reproduction.md#b4-2-e17) · [expert-qa](expert-qa.md#b4-2-e17)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E18

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e18-동시-장애-대응)

**공식 질의:** 만약 동일한 서버에서 OOM과 Deadlock이 동시에 발생했다면, 어떤 순서로 트러블슈팅을 진행하겠는가? 우선순위 판단의 근거를 설명할 수 있는가?

**핵심 답변** 시스템 고갈 임박성·사용자 영향·데이터 안전을 우선한다. OOM이 임박하면 메모리 위험을 먼저 안정화하고 교착 추적·복구로 진행한다. 안전한 범위에서 증거를 먼저 보존한다.

**학습:** 5·7·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e18) · [explanations](explanations.md#b4-2-e18) · [evidence](evidence.md#b4-2-e18) · [reproduction](reproduction.md#b4-2-e18) · [expert-qa](expert-qa.md#b4-2-e18)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E19

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e19-리소스-해제와-스레드-안전)

**공식 질의:** 이번 미션의 환경변수 조정은 임시 조치였다. 만약 소스 코드를 직접 수정할 수 있다면, 각 장애 유형별로 어떤 코드 레벨의 개선을 하겠는가?

**핵심 답변** 메모리는 객체와 파일·소켓 해제 책임, CPU는 작업량·동시성·취소 시 자원 해제, 교착은 동일 락 순서·타임아웃·예외 시 해제와 공유 상태 동기화를 개선한다(설계 제안).

**학습:** 5·6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e19) · [explanations](explanations.md#b4-2-e19) · [evidence](evidence.md#b4-2-e19) · [reproduction](reproduction.md#b4-2-e19) · [expert-qa](expert-qa.md#b4-2-e19)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## B4-2-E20

[네이토 지적 보완 및 구체적 근거](2026-12-17-naeto-remediation.md#e20-회고와-자동화)

**공식 질의:** 다시 이 미션을 처음부터 수행한다면, 트러블슈팅 과정에서 어떤 점을 다르게 접근하겠는가?

**핵심 답변** 문서화와 자동화를 분리한다. 실행 전 지표·자원 한도·중단 및 복구 기준을 기록하고, 수집·경보·안전 시험·증거 해시 검사·정리 검증을 자동화한다.

**학습:** 2·4·8·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01; B4-2-R06 / B4-2-T06

[answers](answers.md#b4-2-e20) · [explanations](explanations.md#b4-2-e20) · [evidence](evidence.md#b4-2-e20) · [reproduction](reproduction.md#b4-2-e20) · [expert-qa](expert-qa.md#b4-2-e20)

**검증 상태** NOT_VERIFIED — 학습자 직접 설명·적용. 학습자 직접 설명·시연 및 공식 평가 미실시.

## 최종 평가 준비 링크 (2026-12-16)

[6개 요구 및 20문항 빠른 답변](final-readiness.md) · [입문자 코드 해설](beginner-code-guide.md) · [직접 모의 평가 기록지](rehearsal-record.md) · [발표 시연](../presentation/demo.md) · [CPU 확인 요청](cpu-confirmation-request.md). 실제 사용자 수행 및 공식 평가를 확인한 후에만 준비 상태를 갱신한다.
