# [Bug] OOM Crash — 메모리 증가로 MemoryGuard가 앱을 종료

## 1. Description (현상 설명)

2026-12-12 UTC, 자원 상한을 둔 전용 Linux 환경에서 `MEMORY_LIMIT=128`로 실행했다. 시작 후 약 17초에 앱이 자체 종료했다. 리슨 PID 18의 상주 메모리(RSS)는 18,088 KiB에서 마지막 수집값 146,108 KiB까지 증가했다. PID는 해당 격리 실행 내부의 값이다. [격리 검증 기록](../evidence/2026-12-12-b4-2.md#메모리-관측)

## 2. Evidence & Logs (증거 자료)

- `oom-before/pid-samples/samples.log`의 04:53:53~04:54:09 UTC 표본에서 PID 18의 RSS가 증가했다. 같은 실행의 4-1 `monitor/monitor.log`에는 04:53:54의 시스템 `MEM:46.04%`와 04:54:10의 `MEM:46.83%`가 기록됐다. 프로세스 RSS는 B4-2 PID 관측값을 사용했다.
- `oom-before/console.log`의 04:54:10.670 UTC에 `Memory limit exceeded (150MB >= 128MB)`와 `Self-terminating process 18`이 이어졌다. 실행 결과는 종료 코드 137이었다. [재현 절차](../labs/05-memory-leak-and-guard.md)

## 3. Root Cause Analysis (원인 분석)

`MemoryWorker`가 약 3초마다 힙 증가를 기록했고 PID의 RSS도 계단식으로 증가했다. 앱이 기록한 힙 추정치가 설정 한도를 넘자 MemoryGuard가 자체 종료를 기록했다. 두 실행에서 cgroup `oom`과 `oom_kill` 증가는 0이었고 종료 이유는 `app_exit`였다. 소스 수준의 할당·해제 위치는 미확인이다.

## 4. Workaround & Verification (조치 및 검증)

동일 바이너리, `CPU_MAX_OCCUPY=100`, `MULTI_THREAD_ENABLE=false`, 최대 관측 시간 60초를 유지하고 `MEMORY_LIMIT`만 변경했다.

| 비교 항목 | Before | After |
|---|---|---|
| `MEMORY_LIMIT` | 128 MB | 256 MB |
| 리슨 PID와 RSS 표본 | 18, 18,088 → 146,108 KiB | 18, 18,260 → 274,300 KiB |
| 보호 로그 시각 및 앱의 힙 보고값 | 04:54:10.670 UTC, 150 MB | 04:54:44.761 UTC, 275 MB |
| 종료 유형 및 생존 시간 | 자체 종료, 코드 137, 17초 | 자체 종료, 코드 137, 32초 |

한도 상향 후 생존 시간이 15초 늘었다. 두 실행 모두 RSS가 증가했고 결국 보호 종료했다. [전후 증거](../evidence/2026-12-12-b4-2.md#메모리-관측)
