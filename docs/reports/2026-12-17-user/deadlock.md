# [Bug] 교착상태(Deadlock) — 서로 상대 자원을 기다리는 두 작업

> 2026-12-17 KST · 사용자 현장 실습 보고서 (제공 출력 기반)
> 실행 환경: iMac OrbStack Ubuntu 24.04.5 LTS, x86_64. B4-2 main `1fb8378`; 제공 ZIP SHA-256 검증 OK(사용자 터미널 출력).
> 시험 조건: cgroup v2 CPU 1코어 상당, RAM 768MiB, 스왑 0, 태스크 48, 별도 Bubblewrap 네트워크·PID 공간. 각 콘솔 로그는 UTC이며 본문 표기 시 KST(UTC+9)를 적용했다.
> 근거는 사용자가 대화에 붙여넣은 터미널·수집 출력이다. 원시 파일 전체와 해시 목록은 이 보고서에서 독립 검증하지 않았다. 실제 증거 파일은 현지 실행 폴더에 보존되어 있다. 원시 로그 전체는 저장소에 공개하지 않는다.

[현장 관측 색인](../../evidence/2026-12-17-b4-2-user-field.md) · [공식 미션](../../mission.md) · [이전 보존 보고서](../deadlock.md)

## 1. Description (현상 설명)
멀티스레드를 활성화하자 두 워커가 상대가 보유한 자원을 기다리면서 작업 로그가 멈췄다. 프로세스는 60초 관측 종료까지 유지됐다. 비활성화 조건에서는 60초 동안 작업 로그가 지속됐다.

## 2. Evidence & Logs (증거 자료)
| 항목 | Before | After |
|---|---:|---:|
| MULTI_THREAD_ENABLE | true | false |
| 시작 시각(KST) | 14:05:01 | 14:06:04 |
| CPU_MAX_OCCUPY | 30% | 30% |
| MEMORY_LIMIT | 512MB | 512MB |
| 대상 PID (격리 공간) | 18 | 18 |
| 프로세스 시작 틱 | 2583210 | 2589425 |
| 표본 | 60 | 59 |
| 최초 RSS | 18,232KiB | 18,200KiB |
| 마지막 RSS | 18,156KiB | 504,808KiB |
| 최고 구간 CPU | 0.99% | 5.94% |
| 마지막 12개 구간 CPU | 전부 0.00% | 0~4.95% |
| 마지막 보조 스레드 커널 대기 위치 | futex_wait | do_select |
| 작업 로그 | 14:05:11 KST 이후 정체 | 14:07:03 KST까지 지속 |
| 관측 종료 | time_limit, 60초 | time_limit, 60초 |
| 앱 종료 코드 | 143 | 143 |
| 프로세스·포트 정리 | PASS | PASS |
| 전체 시험기 종료 | 0 | 0 |

핵심 앱 로그 (UTC):
```text
2026-12-17 05:05:09,213 [INFO] [AgentWorker][Worker-Thread-1] LOCK ACQUIRED: [Shared_Memory_A]. (Holding...)
2026-12-17 05:05:09,214 [INFO] [AgentWorker][Worker-Thread-2] LOCK ACQUIRED: [Socket_Pool_B]. (Holding...)
2026-12-17 05:05:11,215 [INFO] [AgentWorker][Worker-Thread-1] WAITING for [Socket_Pool_B]... (Status: BLOCKED)
2026-12-17 05:05:11,217 [INFO] [AgentWorker][Worker-Thread-2] WAITING for [Shared_Memory_A]... (Status: BLOCKED)
```
변경 전 마지막 12표본은 모두 RSS 18,156KiB, 구간 CPU 0.00%, PID 18 및 시작 틱 유지. 마지막 세 스레드 스냅샷에서 LWP 18, 330, 331의 WCHAN이 futex_wait였다. 워커 이름과 LWP ID의 일대일 매핑은 미확인이다. 단독 futex_wait는 교착의 충분조건이 아니며 앱의 순환 대기 로그와 결합한 증거다. 변경 후 주 스레드도 futex_wait를 보였으므로 이 점을 혼동하지 않는다.

실행 스크립트: [격리 시험기](../../../tests/diagnostics-live.sh). `systemd-run --user`의 자원 상한과 별도 네트워크 공간을 적용했다. `monitor/monitor.log`의 현장 원본 수치는 대화에 제공되지 않아 신규 관제 로그 자체는 미검증이다. 아래 PID 표본과 앱 로그는 사용자가 제공한 출력에서 인용했다.

증거 위치(현장 실행 폴더 기준): `deadlock-before-low/conditions.txt`, `deadlock-after-low/conditions.txt`, 각 `console.log`, `pid-samples/samples.log`, `threads.log`, `cpu.log`, 분석기 JSON. 현재 대화에는 원본 전체가 첨부되지 않았다.

## 3. Root Cause Analysis (원인 분석)
스레드 1은 공유 메모리 A를 보유한 채 소켓 B를 요청한다. 스레드 2는 소켓 B를 보유한 채 공유 메모리 A를 요청한다. 서로 반환을 기다리는 순환 대기가 발생했다. 앱 로그, PID 유지, CPU·RSS 정체, 스레드 대기 증거가 교착상태를 뒷받침한다.

## 4. Workaround & Verification (조치 및 검증)
다른 두 설정을 유지하면서 멀티스레드 설정을 true에서 false로 변경했다. 변경 후 작업 로그가 지속되어 관측 구간에서 교착상태를 회피했다. 이 변경은 임시 조치이며 메모리 누수는 여전히 나타날 수 있다. 근본 개선은 전역적으로 동일한 락 획득 순서, 자원 획득 시간 제한 및 안전한 실패 복구 등이다. 실제 제공 소스의 수정은 수행하지 않았다.

**기술 판정:** R05, E05/E06 PASS. 학습자 구두 설명 및 공식 채점은 별도. 미션 4-1은 최종 조회 시 PID 17259의 15034 포트 수신, cron active 및 14:09~14:11 KST 로그 누적이 확인됐다. Git 작업 트리 변경 없음. 단, 현장 정상 부트 시험의 임시 파일 삭제 오류(최종 서비스 코드 1)는 별도 정리되었으며 그 자체를 전체 시험 PASS로 기록하지 않는다.
