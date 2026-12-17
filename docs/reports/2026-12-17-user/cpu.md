# [Bug] CPU — 내부 부하 임계치 위반 및 앱 종료, 실제 과점유 미입증

> 2026-12-17 KST · 사용자 현장 실습 보고서 (제공 출력 기반)
> 실행 환경: iMac OrbStack Ubuntu 24.04.5 LTS, x86_64. B4-2 main `1fb8378`; 제공 ZIP SHA-256 검증 OK(사용자 터미널 출력).
> 시험 조건: cgroup v2 CPU 1코어 상당, RAM 768MiB, 스왑 0, 태스크 48, 별도 Bubblewrap 네트워크·PID 공간. 각 콘솔 로그는 UTC이며 본문 표기 시 KST(UTC+9)를 적용했다.
> 근거는 사용자가 대화에 붙여넣은 터미널·수집 출력이다. 원시 파일 전체와 해시 목록은 이 보고서에서 독립 검증하지 않았다. 실제 증거 파일은 현지 실행 폴더에 보존되어 있다. 원시 로그 전체는 저장소에 공개하지 않는다.

[현장 관측 색인](../../evidence/2026-12-17-b4-2-user-field.md) · [공식 미션](../../mission.md) · [이전 보존 보고서](../cpu.md)

## 1. Description (현상 설명)
CPU 설정 한도를 30%와 80%로 변경해 비교했다. 30% 설정은 냉각(Cooldown) 후 작업을 계속했다. 80% 설정은 앱 내부 부하 51.95%에서 임계치 위반을 기록하고 종료했다. 실제 OS 프로세스 CPU는 두 조건 모두 최대 약 5%였으므로 CPU 급증은 입증되지 않았다.

## 2. Evidence & Logs (증거 자료)
| 항목 | Before | After |
|---|---:|---:|
| CPU_MAX_OCCUPY | 30% | 80% |
| 시작 시각(KST) | 12:44:43 | 12:45:44 |
| MEMORY_LIMIT | 512MB | 512MB |
| MULTI_THREAD_ENABLE | false | false |
| 대상 PID (격리 공간) | 18 | 18 |
| 표본 | 59 | 33 |
| 실제 최대 구간 CPU (1코어=100%) | 4.90% | 4.95% |
| 앱 내부 부하 최고 관측 | 30.00% | 51.95% |
| 관측 시간 | 60초 | 33초 |
| 종료 사유 | time_limit (시험기 종료) | app_exit |
| 종료 코드 | 143 | 143 |
| 메모리 이벤트 변화 | diff 없음 | diff 없음 |
| 정리 | PASS | PASS |
| 시험기 종료 | 0 | 0 |

핵심 로그 (UTC):
```text
2026-12-17 03:45:07,223 [INFO] [CpuWorker] Peak reached (30.00%). Starting cooldown...
2026-12-17 03:45:25,914 [INFO] [CpuWorker] Cooldown complete (5.00%). Resuming load increase...
2026-12-17 03:46:17,560 [INFO] [CpuWorker] Current Load: 51.95%
2026-12-17 03:46:17,661 [CRITICAL] [CpuWorker] CPU Threshold Violated! (51.95%).
```
콘솔과 앱 로그 두 곳에서 마지막 위반 메시지를 확인했다. 검색에서 WATCHDOG, SIGTERM, EMERGENCY ABORT 명시 문구는 출력되지 않았다. 종료 코드 143은 일반적으로 SIGTERM과 대응하지만 그것만으로 Watchdog가 원인이었음을 확정하지 않는다.

실행 스크립트: [격리 시험기](../../../tests/diagnostics-live.sh). `systemd-run --user`의 자원 상한과 별도 네트워크 공간을 적용했다. `monitor/monitor.log`의 현장 원본 수치는 대화에 제공되지 않아 신규 관제 로그 자체는 미검증이다. 아래 PID 표본과 앱 로그는 사용자가 제공한 출력에서 인용했다.

증거 위치(현장 실행 폴더 기준): `cpu-before/conditions.txt`, `cpu-after/conditions.txt`, 각 `console.log`, `app-logs/agent_app.log`, `pid-samples/cpu.log`, 분석기 JSON, `memory.before/after`. 현재 대화에는 원본 전체가 첨부되지 않았다.

## 3. Root Cause Analysis (원인 분석)
앱 내부의 Current Load와 OS가 실제 측정한 PID의 구간 CPU 사용률은 동일 지표가 아니다. 80% 설정인데 51.95%에서 종료한 사실은 별도 보호 기준의 가능성을 보여 주지만, 내부 정의와 구현은 미확인이다. 30% 시험은 60초 동안 생존한 뒤 시험기가 종료했다. 제공 측 공식 재현 조건 확인이 필요하다.

### 평가 #13: 과점유 방지 및 시스템 보호 근거

CPU 시간을 한 작업이 과도하게 점유하면 다른 요청의 실행 대기와 응답 지연이 커진다. 감시기(Watchdog)는 보호 한도 위반 시 문제가 있는 작업을 중단해 CPU를 반환하고 전체 시스템 가용성을 보호한다. 운영에서는 먼저 CPU 할당량 제한·작업 중단·정상 종료를 고려하며, 종료의 부작용을 고려해야 한다.

| 실행 | 위반/종료 근거 | 보호 정책 연결 |
|---|---|---|
| 12/12 별도 시험, 80% 설정 | 50.56% `CPU Threshold Violated!` → `WATCHDOG: INITIATING EMERGENCY ABORT (SIGTERM)` → 143 (28초) | 명시적 감시기 보호 종료 확인. [기존 실측 로그](../../evidence/2026-12-12-b4-2-cpu-retest.md) |
| 12/17 현장, 80% 설정 | 51.95% `CPU Threshold Violated!` → `app_exit` 143 (33초), 실제 PID 최대 구간 CPU 4.95% | 보호 동작과 정합적이나 이 실행에서 Watchdog 문구를 확보하지 못했다. 종료 주체·실제 과점유 확정 불가 |
| 12/17 현장, 30% 설정 | 냉각 후 작업 계속 → `time_limit` 143 (60초) | 시험기의 관측 시간 종료이며 앱 자체 보호 종료로 분류하지 않는다 |

코드 143만으로 종료 주체를 단정하지 않고, 앱 부하·대상 PID 구간 CPU·종료 로그와 시험기 종료 사유를 함께 대조한다. [평가 #10·13 보완](../../evaluation/2026-12-17-naeto-remediation.md#e13-cpu-과점유와-시스템-보호).

## 4. Workaround & Verification (조치 및 검증)
CPU 설정 30%와 80%를 비교했고, 30%에서 관측 상한까지 생존한 반면 80%에서는 33초에 종료했다. OS 수준 과점유 증거를 만들기 위해 별개 부하 프로세스를 실행하거나 로그를 대체하지 않는다. 추가 반복 시험은 하지 않고 [GitHub 이슈 #1](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics/issues/1)에 기록된 재현 조건 확인 과제를 유지한다.

평가 #19: 소스가 제공되면 바쁜 대기 대신 이벤트 대기로 전환하고, 작업량·동시 처리 개수·실행 시간에 상한을 둔다. 취소·예외 시 큐와 파일/소켓 등 획득 자원을 정리하고 공유 상태를 롤백한다. 조치 후 구간 CPU와 서비스 응답 지연을 동일 조건에서 측정한다. 이는 개선 제안이며 제공 바이너리 수정이 아니다.

**기술 판정:** E04 설정 전후 비교 PASS. E03 및 R04 실제 과점유 BLOCKED/기존 미충족 유지. R01 세 보고서의 필수 CPU 증거 미충족. 공식 평가 결과 아님.
