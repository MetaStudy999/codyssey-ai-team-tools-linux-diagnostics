# B4-2 모의 평가 계획

정답을 먼저 제시하지 않는다. 사용자 직접 답변·시연 및 추가 질문, 실제 독립 평가 역할 유무를 기록한다. 10~30초 핵심, 1~3분 상세, 30초 재현 시작은 훈련 목표. 실제 수행·점수 없음.

[공식 평가](criteria.md) · [추적표](traceability.md) · [평가 현장 안내](EVALUATION_GUIDE.md). 사전 설계 DRAFTED, 실제 시험 NOT_VERIFIED.

- B4-2-E01: [OOM] 메모리 사용량이 선형적으로 증가하다가 프로세스가 강제 종료되는 패턴이 로그에 기록되어 있는가? — 추가: RSS 증가만으로 누수 확정? — [reproduction](reproduction.md#b4-2-e01) — 미실시
- B4-2-E02: [OOM] 환경변수(`MEMORY_LIMIT`) 조정 후 프로세스 생존 시간이 늘어난 Before & After 비교 결과가 있는가? — 추가: 오래 생존하면 근본 해결인가? — [reproduction](reproduction.md#b4-2-e02) — 미실시
- B4-2-E03: [CPU] CPU 사용률이 임계치를 초과하여 프로세스가 종료되는 패턴이 로그에 기록되어 있는가? — 추가: CPU 100%가 항상 장애인가? — [reproduction](reproduction.md#b4-2-e03) — 미실시
- B4-2-E04: [CPU] 환경변수(`CPU_MAX_OCCUPY`) 조정 후 프로세스 종료 여부/생존 시간이 변화한 Before & After 비교 결과가 있는가? — 추가: 한도 상향의 위험? — [reproduction](reproduction.md#b4-2-e04) — 미실시
- B4-2-E05: [Deadlock] 프로세스가 살아있으나(PID 존재) CPU/메모리 변화 없이 로그가 멈춘 상태를 식별했는가? — 추가: CPU가 낮으면 교착인가? — [reproduction](reproduction.md#b4-2-e05) — 미실시
- B4-2-E06: [Deadlock] 환경변수(`MULTI_THREAD_ENABLE`) 조정 후 데드락 재현/회피 비교 결과가 있는가? — 추가: 단일 스레드로 바꾸면 성능은? — [reproduction](reproduction.md#b4-2-e06) — 미실시
- B4-2-E07: [Format] 3건의 리포트 모두 GitHub Issue 구조(현상 → 증거 → 원인 → 조치)를 갖추고 있는가? — 추가: 추론을 사실처럼 쓰면? — [reproduction](reproduction.md#b4-2-e07) — 미실시
- B4-2-E08: [Evidence] 리포트에 `PID`, 로그 타임스탬프, 핵심 로그 메시지가 포함된 증거(스크린샷 또는 로그 발췌)가 첨부되어 있는가? — 추가: 스크린샷만 충분한가? — [reproduction](reproduction.md#b4-2-e08) — 미실시
- B4-2-E09: `monitor.sh`에서 메모리 증가 패턴을 추적하기 위해 사용한 명령어와 데이터 추출 방법을 구체적으로 답변할 수 있는가? — 추가: RSS와 %MEM은? — [reproduction](reproduction.md#b4-2-e09) — 미실시
- B4-2-E10: 프로세스의 CPU 사용률을 확인하기 위해 선택한 도구와 적용한 옵션의 의미를 구분하여 서술할 수 있는가? — 추가: 멀티코어에서 100% 초과 가능? — [reproduction](reproduction.md#b4-2-e10) — 미실시
- B4-2-E11: 프로세스가 "살아있지만 멈춰있는 상태"를 진단하기 위해 어떤 도구를 어떤 순서로 사용했는지, 본인의 판단 흐름을 논리적으로 제시할 수 있는가? — 추가: 로그가 멈춘 원인은 여러 가지인가? — [reproduction](reproduction.md#b4-2-e11) — 미실시
- B4-2-E12: 메모리 누수가 발생했을 때 애플리케이션의 메모리 보호 정책이 해당 프로세스를 강제 종료하는 이유를 설명할 수 있는가? — 추가: SIGKILL이라고 단정할 수 있나? — [reproduction](reproduction.md#b4-2-e12) — 미실시
- B4-2-E13: CPU 과점유 시 단일 프로세스를 종료하는 것이 시스템 보호에 왜 필요한지 근거를 제시할 수 있는가? — 추가: 항상 종료가 최선인가? — [reproduction](reproduction.md#b4-2-e13) — 미실시
- B4-2-E14: 교착 상태(Deadlock)가 발생하는 원리를 "상호 배제"와 "순환 대기" 개념으로 설명할 수 있는가? — 추가: 락 순서를 통일하면? — [reproduction](reproduction.md#b4-2-e14) — 미실시
- B4-2-E15: 로그에서 스레드 간 순환 의존 관계(A→B, B→A)를 어떻게 파악했는지 추적 과정을 설명할 수 있는가? — 추가: 로그만으로 확정? — [reproduction](reproduction.md#b4-2-e15) — 미실시
- B4-2-E16: 만약 이번 미션의 `agent-leak-app`이 실제 운영 서버에서 동작하고 있었다면, 메모리 누수를 장애 발생 전에 탐지하기 위해    현재의 `monitor.sh`를 어떻게 개선하겠는가? — 추가: 순간 급증은? — [reproduction](reproduction.md#b4-2-e16) — 미실시
- B4-2-E17: 이번 미션에서 겪은 3가지 장애(OOM, CPU Spike, Deadlock) 중 실제 서비스 환경에서 가장 치명적인 것은 무엇이라고 생각하는가?    그 이유와 함께, 해당 장애를 근본적으로 예방하는 방법을 제안할 수 있는가? — 추가: 무응답이 종료보다 위험한 경우? — [reproduction](reproduction.md#b4-2-e17) — 미실시
- B4-2-E18: 만약 동일한 서버에서 OOM과 Deadlock이 동시에 발생했다면, 어떤 순서로 트러블슈팅을 진행하겠는가? 우선순위 판단의 근거를 설명할 수 있는가? — 추가: 재시작부터 하면? — [reproduction](reproduction.md#b4-2-e18) — 미실시
- B4-2-E19: 이번 미션의 환경변수 조정은 임시 조치였다. 만약 소스 코드를 직접 수정할 수 있다면, 각 장애 유형별로 어떤 코드 레벨의 개선을 하겠는가? — 추가: 임계치 조정과 코드 개선의 차이? — [reproduction](reproduction.md#b4-2-e19) — 미실시
- B4-2-E20: 다시 이 미션을 처음부터 수행한다면, 트러블슈팅 과정에서 어떤 점을 다르게 접근하겠는가? — 추가: 변수 하나만 바꾸는 이유? — [reproduction](reproduction.md#b4-2-e20) — 미실시
