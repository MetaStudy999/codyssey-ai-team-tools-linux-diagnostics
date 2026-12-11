# B4-2 실전 평가 현장 안내

공식 ID로 검색하여 핵심 답변 → 기술 설명 → 근거 → 재현 → 심화 순으로 확인한다. 실제 근거 없는 항목은 미검증이라고 답한다.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 사전 설계 DRAFTED, 실제 시험 NOT_VERIFIED.

## 사전 점검

격리 VM/컨테이너와 자원 상한·관측 시간·종료 및 복구 절차를 확보한다. 운영 호스트에 부하를 유발하거나 바이너리를 역공학하지 않는다. ZIP의 위치는 저장소 최상위이며, 실행은 미검증이다.
코드/증거 검색 10초, 재현 시작 30초는 자체 훈련 목표이다. 실제 장애 관측 시간은 별도 설정한다. 실패 시 로그 보존·안전 종료·복구, 대체 캡처는 실제 확보 후 사용한다.

[체크리스트](checklist.md) · [모의 평가](rehearsal.md)

## B4-2-E01

**공식 질의:** [OOM] 메모리 사용량이 선형적으로 증가하다가 프로세스가 강제 종료되는 패턴이 로그에 기록되어 있는가?

**핵심 답변 초안:** 프로세스의 RSS(물리 메모리 점유량)가 시간에 따라 증가하고 MemoryGuard 임계치 초과 로그와 종료가 연결되는지 관측한다. 커널 OOM과 구분한다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e01) · [explanations](explanations.md#b4-2-e01) · [evidence](evidence.md#b4-2-e01) · [reproduction](reproduction.md#b4-2-e01) · [expert-qa](expert-qa.md#b4-2-e01)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E02

**공식 질의:** [OOM] 환경변수(`MEMORY_LIMIT`) 조정 후 프로세스 생존 시간이 늘어난 Before & After 비교 결과가 있는가?

**핵심 답변 초안:** MEMORY_LIMIT를 허용 범위 50~512MB에서 변경하고 나머지 조건을 고정한 최소 2회 시험으로 생존 시간을 비교한다. 한도 증가는 임시 조치다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e02) · [explanations](explanations.md#b4-2-e02) · [evidence](evidence.md#b4-2-e02) · [reproduction](reproduction.md#b4-2-e02) · [expert-qa](expert-qa.md#b4-2-e02)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E03

**공식 질의:** [CPU] CPU 사용률이 임계치를 초과하여 프로세스가 종료되는 패턴이 로그에 기록되어 있는가?

**핵심 답변 초안:** 시스템 전체 CPU가 아니라 대상 PID의 사용률 급증과 Watchdog 보호 종료 로그를 함께 확인한다.

**학습:** 4·6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e03) · [explanations](explanations.md#b4-2-e03) · [evidence](evidence.md#b4-2-e03) · [reproduction](reproduction.md#b4-2-e03) · [expert-qa](expert-qa.md#b4-2-e03)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E04

**공식 질의:** [CPU] 환경변수(`CPU_MAX_OCCUPY`) 조정 후 프로세스 종료 여부/생존 시간이 변화한 Before & After 비교 결과가 있는가?

**핵심 답변 초안:** CPU_MAX_OCCUPY를 10~100% 범위에서 변경하고 동일 조건에서 종료 여부와 생존 시간을 비교한다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e04) · [explanations](explanations.md#b4-2-e04) · [evidence](evidence.md#b4-2-e04) · [reproduction](reproduction.md#b4-2-e04) · [expert-qa](expert-qa.md#b4-2-e04)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E05

**공식 질의:** [Deadlock] 프로세스가 살아있으나(PID 존재) CPU/메모리 변화 없이 로그가 멈춘 상태를 식별했는가?

**핵심 답변 초안:** PID 존재와 서비스 응답은 별개다. CPU/MEM 정체 및 로그 중단을 함께 확인하고 스레드 대기 상태를 조사한다.

**학습:** 4·7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e05) · [explanations](explanations.md#b4-2-e05) · [evidence](evidence.md#b4-2-e05) · [reproduction](reproduction.md#b4-2-e05) · [expert-qa](expert-qa.md#b4-2-e05)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E06

**공식 질의:** [Deadlock] 환경변수(`MULTI_THREAD_ENABLE`) 조정 후 데드락 재현/회피 비교 결과가 있는가?

**핵심 답변 초안:** MULTI_THREAD_ENABLE=true/false 조건을 비교하여 교착 재현과 회피 가능성을 검증한다. 비활성화는 임시 조치다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e06) · [explanations](explanations.md#b4-2-e06) · [evidence](evidence.md#b4-2-e06) · [reproduction](reproduction.md#b4-2-e06) · [expert-qa](expert-qa.md#b4-2-e06)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E07

**공식 질의:** [Format] 3건의 리포트 모두 GitHub Issue 구조(현상 → 증거 → 원인 → 조치)를 갖추고 있는가?

**핵심 답변 초안:** 각 장애를 Description, Evidence & Logs, Root Cause Analysis, Workaround & Verification 순서로 기록한다.

**학습:** 8·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01

[answers](answers.md#b4-2-e07) · [explanations](explanations.md#b4-2-e07) · [evidence](evidence.md#b4-2-e07) · [reproduction](reproduction.md#b4-2-e07) · [expert-qa](expert-qa.md#b4-2-e07)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E08

**공식 질의:** [Evidence] 리포트에 `PID`, 로그 타임스탬프, 핵심 로그 메시지가 포함된 증거(스크린샷 또는 로그 발췌)가 첨부되어 있는가?

**핵심 답변 초안:** PID와 타임스탬프, 핵심 로그, 동일 실행의 수치가 연결되어야 재현 가능한 증거가 된다.

**학습:** 4·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01; B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e08) · [explanations](explanations.md#b4-2-e08) · [evidence](evidence.md#b4-2-e08) · [reproduction](reproduction.md#b4-2-e08) · [expert-qa](expert-qa.md#b4-2-e08)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E09

**공식 질의:** `monitor.sh`에서 메모리 증가 패턴을 추적하기 위해 사용한 명령어와 데이터 추출 방법을 구체적으로 답변할 수 있는가?

**핵심 답변 초안:** 프로세스 RSS와 %MEM을 주기적으로 수집해 시간별 증가량을 비교한다. 4-1 monitor.sh가 시스템 전체 값만 수집하면 대상별 측정을 보완한다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e09) · [explanations](explanations.md#b4-2-e09) · [evidence](evidence.md#b4-2-e09) · [reproduction](reproduction.md#b4-2-e09) · [expert-qa](expert-qa.md#b4-2-e09)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E10

**공식 질의:** 프로세스의 CPU 사용률을 확인하기 위해 선택한 도구와 적용한 옵션의 의미를 구분하여 서술할 수 있는가?

**핵심 답변 초안:** ps의 %CPU는 일반적으로 실행 기간 평균에 가깝고 top은 측정 간격의 변화를 보여준다. 실제 도구 옵션과 코어 기준을 설명한다.

**학습:** 4·6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e10) · [explanations](explanations.md#b4-2-e10) · [evidence](evidence.md#b4-2-e10) · [reproduction](reproduction.md#b4-2-e10) · [expert-qa](expert-qa.md#b4-2-e10)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E11

**공식 질의:** 프로세스가 "살아있지만 멈춰있는 상태"를 진단하기 위해 어떤 도구를 어떤 순서로 사용했는지, 본인의 판단 흐름을 논리적으로 제시할 수 있는가?

**핵심 답변 초안:** PID 확인→응답/로그 진행 확인→반복 CPU/MEM 측정→스레드 상태와 마지막 WAITING/BLOCKED 로그를 대조한다.

**학습:** 4·7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e11) · [explanations](explanations.md#b4-2-e11) · [evidence](evidence.md#b4-2-e11) · [reproduction](reproduction.md#b4-2-e11) · [expert-qa](expert-qa.md#b4-2-e11)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E12

**공식 질의:** 메모리 누수가 발생했을 때 애플리케이션의 메모리 보호 정책이 해당 프로세스를 강제 종료하는 이유를 설명할 수 있는가?

**핵심 답변 초안:** MemoryGuard는 앱 자체 임계치 초과 시 시스템 전체의 불안정을 줄이기 위해 프로세스 종료를 선택하는 보호 정책이다.

**학습:** 5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e12) · [explanations](explanations.md#b4-2-e12) · [evidence](evidence.md#b4-2-e12) · [reproduction](reproduction.md#b4-2-e12) · [expert-qa](expert-qa.md#b4-2-e12)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E13

**공식 질의:** CPU 과점유 시 단일 프로세스를 종료하는 것이 시스템 보호에 왜 필요한지 근거를 제시할 수 있는가?

**핵심 답변 초안:** Watchdog은 과점유 프로세스가 다른 서비스의 자원을 독점하지 않도록 종료하는 보호 정책이다. 로그로 실제 원인을 확인한다.

**학습:** 6장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R04 / B4-2-T04

[answers](answers.md#b4-2-e13) · [explanations](explanations.md#b4-2-e13) · [evidence](evidence.md#b4-2-e13) · [reproduction](reproduction.md#b4-2-e13) · [expert-qa](expert-qa.md#b4-2-e13)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E14

**공식 질의:** 교착 상태(Deadlock)가 발생하는 원리를 "상호 배제"와 "순환 대기" 개념으로 설명할 수 있는가?

**핵심 답변 초안:** 상호 배제는 자원을 한 스레드만 쓰는 조건이고 순환 대기는 서로가 가진 자원을 기다리는 고리다. 점유 대기·비선점도 함께 필요하다.

**학습:** 7장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e14) · [explanations](explanations.md#b4-2-e14) · [evidence](evidence.md#b4-2-e14) · [reproduction](reproduction.md#b4-2-e14) · [expert-qa](expert-qa.md#b4-2-e14)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E15

**공식 질의:** 로그에서 스레드 간 순환 의존 관계(A→B, B→A)를 어떻게 파악했는지 추적 과정을 설명할 수 있는가?

**핵심 답변 초안:** 로그의 스레드 ID와 자원 요청/보유 메시지를 시간순으로 연결해 대기 그래프를 추론한다. 근거 부족 시 가설로 표시한다.

**학습:** 7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e15) · [explanations](explanations.md#b4-2-e15) · [evidence](evidence.md#b4-2-e15) · [reproduction](reproduction.md#b4-2-e15) · [expert-qa](expert-qa.md#b4-2-e15)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E16

**공식 질의:** 만약 이번 미션의 `agent-leak-app`이 실제 운영 서버에서 동작하고 있었다면, 메모리 누수를 장애 발생 전에 탐지하기 위해    현재의 `monitor.sh`를 어떻게 개선하겠는가?

**핵심 답변 초안:** 메모리 절대값·증가율·지속 시간의 경보를 추가하고 프로세스 재시작 및 PID 변경을 구분하는 방안을 제안한다.

**학습:** 4·5장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03

[answers](answers.md#b4-2-e16) · [explanations](explanations.md#b4-2-e16) · [evidence](evidence.md#b4-2-e16) · [reproduction](reproduction.md#b4-2-e16) · [expert-qa](expert-qa.md#b4-2-e16)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E17

**공식 질의:** 이번 미션에서 겪은 3가지 장애(OOM, CPU Spike, Deadlock) 중 실제 서비스 환경에서 가장 치명적인 것은 무엇이라고 생각하는가?    그 이유와 함께, 해당 장애를 근본적으로 예방하는 방법을 제안할 수 있는가?

**핵심 답변 초안:** 가장 치명적인 장애는 서비스 특성과 영향 범위에 따라 다르다. 메모리 고갈·CPU 독점·무응답의 영향과 예방을 비교한다.

**학습:** 5·6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e17) · [explanations](explanations.md#b4-2-e17) · [evidence](evidence.md#b4-2-e17) · [reproduction](reproduction.md#b4-2-e17) · [expert-qa](expert-qa.md#b4-2-e17)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E18

**공식 질의:** 만약 동일한 서버에서 OOM과 Deadlock이 동시에 발생했다면, 어떤 순서로 트러블슈팅을 진행하겠는가? 우선순위 판단의 근거를 설명할 수 있는가?

**핵심 답변 초안:** 시스템 안정성 및 증거 보존을 우선한다. 메모리 압박 완화와 교착 프로세스의 로그/스레드 상태 확보를 영향도에 맞춰 수행한다.

**학습:** 5·7·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e18) · [explanations](explanations.md#b4-2-e18) · [evidence](evidence.md#b4-2-e18) · [reproduction](reproduction.md#b4-2-e18) · [expert-qa](expert-qa.md#b4-2-e18)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E19

**공식 질의:** 이번 미션의 환경변수 조정은 임시 조치였다. 만약 소스 코드를 직접 수정할 수 있다면, 각 장애 유형별로 어떤 코드 레벨의 개선을 하겠는가?

**핵심 답변 초안:** 소스 수정이 가능하다는 가정에서 메모리 보유 제한/해제, 작업량 제한, 일관된 락 획득 순서를 제안한다. 제공 바이너리 수정·역공학은 금지다.

**학습:** 5·6·7·8장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R03 / B4-2-T03; B4-2-R04 / B4-2-T04; B4-2-R05 / B4-2-T05

[answers](answers.md#b4-2-e19) · [explanations](explanations.md#b4-2-e19) · [evidence](evidence.md#b4-2-e19) · [reproduction](reproduction.md#b4-2-e19) · [expert-qa](expert-qa.md#b4-2-e19)

**상태:** DRAFTED / NOT_VERIFIED.

## B4-2-E20

**공식 질의:** 다시 이 미션을 처음부터 수행한다면, 트러블슈팅 과정에서 어떤 점을 다르게 접근하겠는가?

**핵심 답변 초안:** 먼저 정상 기준선, 실행 환경과 재현 시나리오를 기록하고 장애별 변수 하나만 변경해 증거를 수집하는 순서를 개선안으로 제안한다.

**학습:** 2·4·8·10장 ([목차](../../README.md#13-장별-따라하기)) · B4-2-R01 / B4-2-T01; B4-2-R06 / B4-2-T06

[answers](answers.md#b4-2-e20) · [explanations](explanations.md#b4-2-e20) · [evidence](evidence.md#b4-2-e20) · [reproduction](reproduction.md#b4-2-e20) · [expert-qa](expert-qa.md#b4-2-e20)

**상태:** DRAFTED / NOT_VERIFIED.
