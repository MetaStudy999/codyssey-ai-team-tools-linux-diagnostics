# [Bug] CPU Latency — Watchdog 보호 종료 관측 대기

## 1. Description (현상 설명)

**NOT_VERIFIED.** 제공 바이너리의 ZIP 무결성을 확인했다. 앱은 실행하지 않아 대상 PID의 CPU 급등, 지연 및 종료 여부는 미관측이다. 4-1 실제 관제 근거와 CPU·메모리 상한 및 복구 수단이 확인된 전용 실행 환경이 필요하다. [시험 기록](../progress.md#mission-dev-20261212-01)

## 2. Evidence & Logs (증거 자료)

- `cpu.log`에서 대상 PID의 UTC 시각별 구간 CPU 사용률을 비교한다. `samples.log`의 `%CPU`는 프로세스 생존 기간 평균이며 구간값의 계산 기준과 다르다. 4-1 관제의 호스트 CPU는 별도로 표시한다.
- `console.log`와 앱 로그에서 PID, 시각, Watchdog의 임계치 및 `SIGTERM` 등 종료 메시지를 찾아 종료 상태와 대조한다.
- 실제 CPU 구간 수치와 Watchdog 로그는 미확보다. [재현 절차](../labs/06-cpu-spike-and-watchdog.md)

## 3. Root Cause Analysis (원인 분석)

가설은 대상 프로세스의 CPU 부하가 한도를 넘어 Watchdog 보호 조치가 동작하는 것이다. 동일 실행의 구간 사용률과 앱 메시지 및 종료 상태가 확보되면 앱 보호 종료, 관측 시간 초과, 메모리 보호 종료 가능성을 판단한다.

## 4. Workaround & Verification (조치 및 검증)

`CPU_MAX_OCCUPY`만 변경하고 동일 바이너리, 메모리 설정, 스레드 설정 및 관측 시간을 유지한다.

| 비교 항목 | Before | After |
|---|---|---|
| CPU_MAX_OCCUPY 설정값 | 미기록 | 미기록 |
| PID, UTC 시각, 급등 구간 및 구간 CPU 사용률 | 미관측 | 미관측 |
| Watchdog 로그, 종료 여부 및 생존 시간 | 미관측 | 미관측 |

한도 변경 후 종료 여부 및 생존 시간은 미검증이다.
