# [Bug] Deadlock — 두 워커가 서로 보유한 자원을 기다림

## 1. Description (현상 설명)

2026-12-12 UTC, 자원 제한 격리 환경에서 `MULTI_THREAD_ENABLE=true`로 앱을 실행했다. 두 워커가 작업을 시작한 뒤 `BLOCKED` 상태에 머물렀다. 마지막 로그가 기록된 뒤 약 50초 동안 리슨 PID 18은 살아 있었고 워커 작업 로그가 더 기록되지 않았다. [격리 검증 기록](../evidence/2026-12-12-b4-2.md#교착상태-관측)

## 2. Evidence & Logs (증거 자료)

- `deadlock-before-low/console.log`의 마지막 기록은 04:58:01.215 UTC였다. 워커 1은 `Shared_Memory_A`를 보유한 채 `Socket_Pool_B`를, 워커 2는 `Socket_Pool_B`를 보유한 채 `Shared_Memory_A`를 기다렸다.
- 04:58:02~04:58:51 UTC에 PID 18의 구간 CPU 표본 50개가 모두 0.00%였고 RSS는 18,148~18,320 KiB에 머물렀다. `ps -L`에서 LWP 330·331의 `futex_wait`가 첫 정체 표본과 마지막 표본에 모두 나타났다. [재현 절차](../labs/07-deadlock-and-thread-wait.md)

## 3. Root Cause Analysis (원인 분석)

앱 로그의 보유·요청 관계는 워커 1 → `Socket_Pool_B` → 워커 2 → `Shared_Memory_A` → 워커 1의 순환을 이룬다. 프로세스 생존과 반복된 커널 대기 관측은 로그의 양방향 대기와 같은 시간대에 나타났다. 두 워커가 상대 자원을 기다리면서 작업 진척이 멈춘 것으로 판단했다.

## 4. Workaround & Verification (조치 및 검증)

`MEMORY_LIMIT=512`, `CPU_MAX_OCCUPY=30`, 최대 60초와 동일 자원 상한을 적용하고 `MULTI_THREAD_ENABLE`만 바꿨다. 초기 `CPU_MAX_OCCUPY=100` 두 실행은 CPU 보호 종료가 먼저 발생해 비교 근거에서 제외했다.

| 비교 항목 | Before | After |
|---|---|---|
| 실행 설정 | `true` | `false` |
| PID 및 관측 시간 | PID 18, 60초 | PID 18, 60초 |
| 스레드 대기 관계 및 작업 진행 | 상호 `WAITING`/`BLOCKED`, 이후 워커 로그 정지 | 해당 락 경로가 실행되지 않았고 관측 종료까지 작업 부하 로그가 지속됨 |

멀티스레드 모드를 끈 실행에서는 관측 범위 내 순환 대기가 나타나지 않았다. 장기적인 코드 개선은 공유 자원 획득 순서를 통일하는 방향이다. [전후 증거](../evidence/2026-12-12-b4-2.md#교착상태-관측)
