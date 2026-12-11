# B4-2 제6장. CPU 과점유와 Watchdog 분석

> 공식 미션 기반 교안 V1.0. 실제 사용자 VM은 미검증.

[제5장](05-memory-leak-and-guard.md) · [공식 원문](../mission.md) · [실습](../labs/06-cpu-spike-and-watchdog.md)

## 학습 목표 및 준비

- 제5장까지의 안전 조건 및 공식 설정을 확인한다.
- 실제 프로세스·로그·포트/자원 관측을 설명하고 증거를 기록한다.
- 정상·실패·복구를 구분한다.

## 6.1 전체 CPU 부하와 특정 프로세스 사용률의 차이

CPU(중앙처리장치, Central Processing Unit) 전체 사용률과 대상 agent-leak-app의 %CPU는 서로 다른 지표다. ps의 %CPU는 프로세스 실행 기간 평균에 가까우며 top은 연속 관측 구간의 사용량을 보여 준다. 다중 코어에서 100%는 도구에 따라 코어 하나의 사용량을 의미할 수 있다. 앱 자체 CPU 기준이 ps/top과 같다고 가정하지 않는다. 실제 측정 기준·코어 수·샘플 간격을 기록한다.

## 6.2 CPU 급상승 구간과 보호 종료 로그 수집

공식 원문은 CPU 급증 구간을 대상 PID별로 식별하고 Watchdog(감시 보호 장치)에 따른 종료를 로그로 입증하도록 요구한다. CPU 수치 상승만으로 보호 종료를 단정하지 않는다. Watchdog 관련 실제 로그·임계치·종료 코드·관측 종료 시각을 연결한다. 메모리 보호 종료 및 timeout에 따른 강제 종료와 구분한다.

```mermaid
flowchart LR
 A[대상 PID 식별] --> B[반복 CPU 측정]
 B --> C[Watchdog 로그 대조]
 C --> D[종료 이유 판단]
 D --> E[한도 변경 전후 비교]
```

## 6.3 CPU_MAX_OCCUPY 변경 전후 종료 여부·생존 시간 비교

공식 허용 범위는 정수 10~100(%). 30과 80은 실습 후보이며 안전이나 특정 장애 발생을 보장하지 않는다. MEMORY_LIMIT, MULTI_THREAD_ENABLE, 바이너리, VM 자원 및 관측 간격은 고정한다. 첫 실행이 안전하게 종료되면 두 번째 실행을 수행한다. 실제 종료와 관측 시간 초과를 구분한다. MemoryGuard가 먼저 종료되거나 증거가 부족하면 CPU 시험 결과를 미확인으로 기록한다.

## 6.4 시스템 보호 원리와 재발 방지 제안

CPU 과점유가 지속되면 다른 작업이 실행 시간을 얻지 못해 서비스 지연이 증가할 수 있다. 앱 Watchdog은 보호 정책으로 종료를 선택할 수 있다. 운영 개선 후보는 작업량 제한, 큐 및 백프레셔(Backpressure), 자원 제한, 반복 루프 점검, 지연 및 CPU 증가율 경보다. 실제 소스가 없으므로 코드 개선은 가정에 대한 제안이며 제공 바이너리 역공학은 금지다. 임계값 상향 자체가 근본 해결은 아니다. 장애 우선순위는 서비스 영향도와 안전을 기준으로 판단한다.

## 평가 연결

[B4-2-E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [B4-2-E04](../evaluation/EVALUATION_GUIDE.md#b4-2-e04) · [B4-2-E10](../evaluation/EVALUATION_GUIDE.md#b4-2-e10) · [B4-2-E13](../evaluation/EVALUATION_GUIDE.md#b4-2-e13) · [B4-2-E17](../evaluation/EVALUATION_GUIDE.md#b4-2-e17) · [B4-2-E19](../evaluation/EVALUATION_GUIDE.md#b4-2-e19)

[추적표](../evaluation/traceability.md). 실제 근거 NOT_VERIFIED.

## 이해 확인

1. ps와 top의 차이는? — 측정 구간이 다르다.
2. CPU 상승만으로 Watchdog 종료인가? — 로그와 임계치가 필요하다.
3. 비교에서 변경하는 변수는? — CPU_MAX_OCCUPY.
4. 한도 상향이 근본 해결인가? — 아니다.

## 다음 장

제7장. 교착상태와 스레드 대기 분석.
