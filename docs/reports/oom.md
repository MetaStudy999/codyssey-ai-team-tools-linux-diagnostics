# [Bug] OOM Crash — 메모리 보호 종료 관측 대기

## 1. Description (현상 설명)

**NOT_VERIFIED.** 제공 바이너리의 ZIP 무결성을 확인했다. 앱은 실행하지 않아 PID, 종료 시간, 상주 메모리(RSS) 증가 및 보호 종료 여부는 미관측이다. 4-1 실제 관제 근거와 자원 상한·복구 수단이 확인된 전용 실행 환경이 필요하다. [시험 기록](../progress.md#mission-dev-20261212-01)

## 2. Evidence & Logs (증거 자료)

- `samples.log`에서 같은 PID의 UTC 시각별 RSS(KiB)를 초기부터 종료 직전까지 비교한다. 4-1 `monitor.sh` 기록은 실제 측정 범위와 시각을 명시해 연결한다.
- `console.log`와 앱 로그에서 PID, 시각, MemoryGuard 한도 초과 및 자체 종료 메시지를 확인한다. 환경에서 읽을 수 있는 경우 같은 시각의 커널 또는 실험 cgroup OOM 기록도 확인한다.
- 실행 로그, 관제 로그, 종료 코드가 모두 미확보다. [재현 절차](../labs/05-memory-leak-and-guard.md)

## 3. Root Cause Analysis (원인 분석)

가설은 RSS 증가 후 앱의 MemoryGuard가 설정된 한도에 도달해 자체 종료하는 것이다. 증가 추이와 보호 로그를 연결하고 커널 OOM 또는 실습 제한 시간으로 인한 종료 가능성을 확인한다. 메모리 해제가 누락된 코드 위치는 미확인이다.

## 4. Workaround & Verification (조치 및 검증)

동일 바이너리, CPU 설정, 스레드 설정, 관측 시간으로 두 번 이상 실행한다. 확인할 변경 변수는 `MEMORY_LIMIT`이다.

| 비교 항목 | Before | After |
|---|---|---|
| MEMORY_LIMIT 설정값 | 미기록 | 미기록 |
| PID, UTC 시각, 초기 및 마지막 RSS | 미관측 | 미관측 |
| 핵심 로그, 종료 유형 및 생존 시간 | 미관측 | 미관측 |

더 높은 한도에서 생존 시간이 늘어났는지 검증할 근거가 없다.
