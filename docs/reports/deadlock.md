# [Bug] Deadlock — 스레드 순환 대기 관측 대기

## 1. Description (현상 설명)

**NOT_VERIFIED.** 제공 바이너리의 ZIP 무결성을 확인했다. 앱은 실행하지 않아 PID 유지 상태의 응답 정지와 작업 진척 여부는 미관측이다. 4-1 실제 관제 근거와 자원 상한·복구 수단이 확인된 전용 실행 환경이 필요하다. [시험 기록](../progress.md#mission-dev-20261212-01)

## 2. Evidence & Logs (증거 자료)

- `samples.log`에서 같은 PID의 연속 생존과 RSS 추이를 확인한다. `cpu.log`에서 구간 CPU를, `threads.log`의 `ps -L` 스냅샷에서 스레드 ID, 상태 및 커널 대기 지점을 확인한다.
- `console.log`와 앱 로그에 실제로 기록된 마지막 시각, `WAITING`/`BLOCKED` 메시지, 스레드별 보유 자원과 요청 자원을 수집한다. 정체 구간에 진행 로그 또는 작업 응답이 있었는지 대조한다.
- 실제 PID, 스레드 대기, 마지막 앱 로그는 미확보다. [재현 절차](../labs/07-deadlock-and-thread-wait.md)

## 3. Root Cause Analysis (원인 분석)

가설은 각 스레드가 서로 배타적인 자원을 잡은 채 상대의 자원을 기다리는 순환 대기다. 실제 로그에서 보유자와 요청자를 연결해 순환을 확인해야 한다. PID 생존, CPU 정체, 대기 지점만으로는 정상 유휴 상태나 입출력 대기 가능성도 남는다.

## 4. Workaround & Verification (조치 및 검증)

동일 바이너리·자원 제한·작업 조건으로 `MULTI_THREAD_ENABLE`만 바꿔 비교한다.

| 비교 항목 | Before | After |
|---|---|---|
| 예정 설정 | `true` | `false` |
| PID, CPU/RSS 및 마지막 로그 | 미관측 | 미관측 |
| 스레드 대기 관계 및 후속 작업 진행 | 미관측 | 미관측 |

재현 및 회피 효과는 미검증이다.
