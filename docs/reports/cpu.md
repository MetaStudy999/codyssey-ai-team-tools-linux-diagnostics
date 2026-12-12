# [Bug] CPU Latency — 앱의 CPU 보호 종료와 PID 실측값 차이

## 1. Description (현상 설명)

2026-12-12 UTC, 자원 제한 격리 환경에서 `CPU_MAX_OCCUPY=80`으로 실행한 앱은 시작 21초 뒤 CPU 임계 위반 메시지를 남기고 종료했다. `CPU_MAX_OCCUPY=30`에서는 앱이 관측 상한인 60초까지 생존했다. 서비스 요청 지연은 측정하지 않았다. [격리 검증 기록](../evidence/2026-12-12-b4-2.md#cpu-관측)

## 2. Evidence & Logs (증거 자료)

- 고한도 실행의 `console.log`와 `app-logs/agent_app.log`에는 04:56:08.128 UTC의 `Current Load: 56.27%`와 04:56:08.229 UTC의 `CPU Threshold Violated!`가 기록됐다. 리슨 PID는 18이었고 종료 코드는 143이었다.
- 같은 PID의 `pid-samples/cpu.log`에서 1초 구간 실제 CPU 최고값은 3.96%였다. 저한도 실행의 최고값은 4.95%였다. `samples.log`의 `ps` CPU 값은 프로세스 생존 기간 평균이다. [재현 절차](../labs/06-cpu-spike-and-watchdog.md)
- 80% 설정의 가상 터미널 재시험에서 리슨 PID 19가 `CPU Threshold Violated! (52.93%)` 뒤 `WATCHDOG: INITIATING EMERGENCY ABORT (SIGTERM)`을 출력하고 30초에 종료했다. 이때도 실제 PID의 구간 CPU 최고값은 3.96%였다.
- 후속 80%·100% 시험에서는 1초 PID CPU 최고값이 모두 4.95%였다. 0.1초 `top -H` 최고값은 30.0%·50.0%였다. 100% 실행의 389개 완전 표본 중 50.0%인 두 표본을 확인했다. 두 실행에서 앱이 각각 28초와 39초에 SIGTERM으로 종료했다. [후속 재시험](../evidence/2026-12-12-b4-2-cpu-retest.md#관측-결과)

## 3. Root Cause Analysis (원인 분석)

앱의 내부 `Current Load`가 높아지는 동안 CPU 임계 위반 메시지와 관측 상한 이전 종료가 연이어 관측됐다. 100% 설정에서 짧은 PID 버스트가 보였으나, 실제 점유의 보호 임계치 초과는 확인하지 못했다. `cpu.stat`의 제한 작동은 80% 실행 1회(561 µs), 100% 실행 0회였다. 이 기록은 cgroup 전체 값이고 애플리케이션의 내부 지표 계산식은 확인되지 않았다.

## 4. Workaround & Verification (조치 및 검증)

`CPU_MAX_OCCUPY`만 변경하고 동일 바이너리, `MEMORY_LIMIT=512`, `MULTI_THREAD_ENABLE=false` 및 최대 60초를 유지했다.

| 비교 항목 | Before | After |
|---|---|---|
| `CPU_MAX_OCCUPY` | 30% | 80% |
| 앱 보고 최고 부하 | 30.00%, 이후 냉각 시작 로그 | 56.27%, 뒤이어 임계 위반 로그 |
| 실제 PID 18의 1초 구간 CPU 최고값 | 4.95% | 3.96% |
| 관측 결과 | 60초 이상 생존. 시험기 종료 요청 후 코드 143 | 21초에 앱 종료, 코드 143 |

종료 여부와 생존 시간 변화는 확인했다. 실제 PID의 CPU 과점유와 그에 따른 지연은 평가 미충족으로 남는다. 80%·100% 시험의 과점유 기준 판정은 `FAIL`이다. 이 빌드의 공식 재현 절차와 내부 지표·임계치 정의를 확인할 때까지 추가 시험은 `BLOCKED`다. [전후 증거](../evidence/2026-12-12-b4-2.md#cpu-관측) · [공급자 확인 문서](../evidence/2026-12-12-b4-2-cpu-closeout.md)
