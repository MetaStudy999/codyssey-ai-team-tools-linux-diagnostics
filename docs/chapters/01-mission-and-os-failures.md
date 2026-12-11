# B4-2 제1장. 미션 이해와 운영체제 장애 원리

> 교안 V1.0 · 현행 목차 기준 · 보충 기술 설명은 학습용이며 공식 원문을 변경하지 않는다. 실제 앱/시스템 시험은 미실시.

[미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제1장 실습](../labs/01-mission-and-os-failures.md) · [평가 원문](../evaluation/criteria.md)

**학습 목표**
- 프로세스·스레드·PID·CPU·메모리를 구분한다.
- OOM·CPU 과점유·교착상태의 관측 특징을 비교한다.
- 장애 보고서의 현상·증거·원인·조치·전후 비교를 구성한다.

준비: 미션 원문, 평가 안내, 저장소 및 기본 터미널 개념. 별도 설치·관리자 권한은 이 장에서 요구하지 않는다.

## 1.1 프로세스·스레드·PID와 운영체제 자원

프로그램은 디스크에 있는 실행 파일이고, 프로세스(Process)는 이를 실행한 상태다. PID(Process ID)는 운영체제가 실행 중인 프로세스를 식별하는 번호다. 스레드(Thread)는 프로세스 안에서 작업을 수행하는 실행 흐름이며 같은 프로세스의 메모리 등을 공유할 수 있다.

| 개념 | 쉬운 비유 | 실제 의미 |
|---|---|---|
| 프로세스 | 작업장 | 실행 중인 프로그램과 자원 |
| 스레드 | 작업장 안의 작업자 | 실행 흐름, 공유 자원 접근 가능 |
| CPU | 작업을 처리하는 시간 | 연산 및 실행 시간 |
| 메모리 | 작업물을 올려놓는 공간 | 프로세스 데이터 저장 공간 |
| 락(Lock) | 한 사람만 쓸 수 있는 열쇠 | 공유 자원 동시 접근 제어 |
| PID | 작업장 번호 | 프로세스 식별값 |

비유는 개념 이해용이다. 실제 CPU 사용률은 도구의 측정 구간과 코어 기준에 따라 달라지며, 메모리 값은 프로세스별 RSS와 시스템 전체 사용률을 구분한다.

## 1.2 메모리 누수/OOM·CPU 과점유·교착상태 비교

| 장애 | 원리 | 관찰 증거 | 조정 변수 |
|---|---|---|---|
| 메모리 누수(Memory Leak) / OOM | 메모리 해제가 부족해 사용량 증가; 앱 보호 한도 초과 종료 가능 | PID별 RSS 추이, MemoryGuard 및 SELF-TERMINATED 로그 | MEMORY_LIMIT (50~512MB) |
| CPU 급증(CPU Spike) | 특정 프로세스의 CPU 과점유로 지연 발생 가능 | 대상 CPU 사용률, Watchdog/SIGTERM 로그 | CPU_MAX_OCCUPY (10~100%) |
| 교착상태(Deadlock) | 스레드들이 상대가 보유한 자원을 기다리며 진행 불가 | PID 존재, 반복 자원 관측, WAITING/BLOCKED 로그, 대기 관계 | MULTI_THREAD_ENABLE (true/false 등) |

메모리 누수와 메모리 부족(Out of Memory, OOM)은 같은 말이 아니다. 제공 앱 MemoryGuard의 자체 보호 종료와 리눅스 커널 OOM Killer의 동작도 구분한다. CPU 100%나 CPU가 낮은 상태만으로 원인을 확정하지 않는다.

교착상태의 네 조건은 상호 배제, 점유 대기, 비선점, 순환 대기다. 예를 들어 A가 자원 X를 쥔 채 Y를 기다리고, B가 Y를 쥔 채 X를 기다린다. 일관된 락 순서 같은 대안은 순환 대기를 예방할 수 있다. 이는 원리 설명이며 제공 바이너리 내부 구현을 확인했다는 뜻이 아니다.

## 1.3 증거 기반 진단 흐름과 리포트 3건의 목표

```mermaid
flowchart LR
 A[현상 관찰] --> B[PID와 시간 기록]
 B --> C[자원과 로그 수집]
 C --> D[원인 후보와 근거 비교]
 D --> E[환경 변수 하나 변경]
 E --> F[같은 조건 재실행]
 F --> G[Before After 리포트]
```

PDF 또는 GitHub 저장소 링크로 제출할 장애 분석 보고서는 OOM Crash, CPU Latency, Deadlock 총 3건이다. 각 문서는 공식 템플릿인 Description → Evidence & Logs → Root Cause Analysis → Workaround & Verification 순서를 따른다. 객관적 증거와 해석을 분리하고, 임시 조치와 근본 개선을 구분한다.

예를 들어 한도를 높인 후 프로세스가 오래 생존하더라도 메모리 누수가 해결됐다고 단정할 수 없다. 설정값 외의 조건을 고정하고 최소 두 번 비교한다. 로그 없는 재부팅은 증거를 잃을 수 있으므로 원인을 먼저 관찰한다. 실제 장애 재현은 제5~7장에서 자원 상한과 안전 종료 시간을 정한 격리 환경에서만 실시한다. 제공 바이너리 디컴파일 및 리버스 엔지니어링은 금지된다.

## 평가와 연결

[B4-2-E01](../evaluation/EVALUATION_GUIDE.md#b4-2-e01) · [B4-2-E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [B4-2-E05](../evaluation/EVALUATION_GUIDE.md#b4-2-e05) · [B4-2-E07](../evaluation/EVALUATION_GUIDE.md#b4-2-e07) · [B4-2-E08](../evaluation/EVALUATION_GUIDE.md#b4-2-e08) · [B4-2-E11](../evaluation/EVALUATION_GUIDE.md#b4-2-e11) · [B4-2-E12](../evaluation/EVALUATION_GUIDE.md#b4-2-e12) · [B4-2-E13](../evaluation/EVALUATION_GUIDE.md#b4-2-e13) · [B4-2-E14](../evaluation/EVALUATION_GUIDE.md#b4-2-e14) · [B4-2-E15](../evaluation/EVALUATION_GUIDE.md#b4-2-e15) · [B4-2-E17](../evaluation/EVALUATION_GUIDE.md#b4-2-e17) · [B4-2-E18](../evaluation/EVALUATION_GUIDE.md#b4-2-e18)

위 ID는 본 장에서 기초 개념을 준비할 관련 평가 문항이며 기존 추적표의 실제 구현/검증 장은 유지한다. [공식 추적표](../evaluation/traceability.md)에서 나머지 시험 조건을 확인한다. 답변은 아직 DRAFTED이고 실제 증거는 NOT_VERIFIED이다.

## 이해 확인 및 핵심 요약

### 문제 1. PID가 있으면 정상인가?

<details><summary>정답 확인</summary>

아니다. 서비스가 응답하지 않는 상태일 수 있다.

</details>

### 문제 2. MemoryGuard는 커널 OOM Killer인가?

<details><summary>정답 확인</summary>

동일한 것으로 단정하지 않는다. 앱 자체 보호 종료와 커널 동작을 구분한다.

</details>

### 문제 3. 교착상태의 네 조건은?

<details><summary>정답 확인</summary>

상호 배제, 점유 대기, 비선점, 순환 대기.

</details>

### 문제 4. 환경 변수를 바꿀 때 무엇을 비교하는가?

<details><summary>정답 확인</summary>

동일 조건에서 설정 전후 실제 자원·생존 시간·로그·응답 여부를 비교한다.

</details>

## 다음 장

제2장. 격리 환경과 선행 미션 준비. 먼저 [실습](../labs/01-mission-and-os-failures.md)을 직접 실행하고 이해 확인 문제를 자신의 말로 답한다. 이 장의 완료는 본 미션의 구현 완료가 아니다.
