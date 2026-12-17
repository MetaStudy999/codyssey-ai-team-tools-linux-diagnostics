# [Bug] 메모리 누수(OOM) — 앱 내부 MemoryGuard 보호 종료

> 2026-12-17 KST · 사용자 현장 실습 보고서 (제공 출력 기반)
> 실행 환경: iMac OrbStack Ubuntu 24.04.5 LTS, x86_64. B4-2 main `1fb8378`; 제공 ZIP SHA-256 검증 OK(사용자 터미널 출력).
> 시험 조건: cgroup v2 CPU 1코어 상당, RAM 768MiB, 스왑 0, 태스크 48, 별도 Bubblewrap 네트워크·PID 공간. 각 콘솔 로그는 UTC이며 본문 표기 시 KST(UTC+9)를 적용했다.
> 근거는 사용자가 대화에 붙여넣은 터미널·수집 출력이다. 원시 파일 전체와 해시 목록은 이 보고서에서 독립 검증하지 않았다. 실제 증거 파일은 현지 실행 폴더에 보존되어 있다. 원시 로그 전체는 저장소에 공개하지 않는다.

[현장 관측 색인](../../evidence/2026-12-17-b4-2-user-field.md) · [공식 미션](../../mission.md) · [이전 보존 보고서](../oom.md)

## 1. Description (현상 설명)
128MB와 256MB 설정으로 동일 앱을 실행했다. 약 3초마다 앱 내부 힙(Heap) 표시가 25MB씩 증가했다. 각각 150MB와 275MB에서 MemoryGuard가 보호 종료를 기록했다.

## 2. Evidence & Logs (증거 자료)
| 항목 | Before | After |
|---|---:|---:|
| MEMORY_LIMIT | 128MB | 256MB |
| 시작 시각(KST) | 12:41:27 | 12:42:55 |
| CPU_MAX_OCCUPY | 100% | 100% |
| MULTI_THREAD_ENABLE | false | false |
| 대상 PID (격리 공간) | 18 | 18 |
| 생존 시간(시험기 기록) | 18초 | 33초 |
| 최초 RSS | 18,260KiB | 18,108KiB |
| 마지막 관측 RSS | 146,280KiB | 296,132KiB |
| 앱 내부 마지막 힙 | 150MB | 275MB |
| 종료 코드 | 137 | 137 |
| cgroup oom / oom_kill 증가 | 0 / 0 | 0 / 0 |
| 프로세스/리스너 정리 | PASS | PASS |
| 시험기 종료 | 0 | 0 |

핵심 로그 발췌 (UTC):
```text
2026-12-17 03:41:45,379 [CRITICAL] [MemoryGuard] Memory limit exceeded (150MB >= 128MB)
2026-12-17 03:41:45,379 [CRITICAL] [MemoryGuard] Self-terminating process 18 to prevent system instability.
2026-12-17 03:43:27,928 [CRITICAL] [MemoryGuard] Memory limit exceeded (275MB >= 256MB)
2026-12-17 03:43:27,928 [CRITICAL] [MemoryGuard] Self-terminating process 18 to prevent system instability.
```
발췌는 사용자가 제시한 원문 로그의 핵심 구간이며 부가 권고 문구는 생략했다. PID 18은 각각 독립 실행에서 재사용된 격리 PID로 동일한 프로세스 인스턴스가 아니다. 앱 내부 힙 값과 OS가 관측한 실제 물리 메모리(RSS)는 서로 다른 지표다. RSS는 마지막 관측값이지 종료 순간의 정확한 최고값이라는 뜻은 아니다.

실행 스크립트: [격리 시험기](../../../tests/diagnostics-live.sh). `systemd-run --user`의 자원 상한과 별도 네트워크 공간을 적용했다. `monitor/monitor.log`의 현장 원본 수치는 대화에 제공되지 않아 신규 관제 로그 자체는 미검증이다. 아래 PID 표본과 앱 로그는 사용자가 제공한 출력에서 인용했다.

증거 위치(현장 실행 폴더 기준): `oom-before/conditions.txt`, `oom-after/conditions.txt`, 각 `console.log`, `pid-samples/samples.log`, `memory.before`, `memory.after`. 원본 전체는 미첨부.

## 3. Root Cause Analysis (원인 분석)
앱이 힙에 데이터를 누적하면서 실제 RSS도 계단식으로 증가했다. 앱의 보호 로그와 137 종료 코드가 일치했고, 자원 그룹의 OOM 및 OOM Kill 카운터는 증가하지 않았다. 이 증거는 OS 커널의 OOM Killer가 아닌 앱 자체 MemoryGuard에 의한 종료를 뒷받침한다. 제공 바이너리 내부 소스는 확인하지 않았으며 구체적인 코드 결함은 가설이다.

## 4. Workaround & Verification (조치 및 검증)
메모리 한도만 128MB에서 256MB로 변경했다. 생존 시간은 18초에서 33초로 15초(83.3%) 늘어났다. 이는 임시 완화 조치이며 누수 해결은 아니다. 근본 개선안은 객체 수명 관리, 불필요한 데이터 제거 및 메모리 증가율 감시다.

### 평가 #9·16·19: PID 관제 및 자원 해제 책임

신규 B4-2 [scripts/monitor.sh](../../../scripts/monitor.sh)는 기존 `diagnostics.sh collect`에서 `ps -p PID -o ...rss...`로 RSS KiB를 추출하고 `/proc/uptime`의 경과 초로 증가율을 계산한다. 예: `bash scripts/monitor.sh "$PID" "$RUN_DIR/pid-monitor" 10 1 1024 3` (10개, 1초 간격, 1024 KiB/s 이상 3회 연속). 관측 창 종료 시 `monitor.log`에 PID·RSS·증가율·경보 상태를 남기고 경고를 출력한다. 기존 4-1 관제는 전체 시스템 지표이며 이 신규 도구와 별개다. 이 현장 과거 로그를 신규 monitor.sh 출력으로 대체하지 않는다.

소스 개선 제안: 데이터를 생성한 함수·객체가 수명이 끝날 때 참조를 반환하고, 파일·소켓 등 시스템 자원은 `with` 또는 `try/finally`로 예외에도 해제한다. 캐시 크기와 만료 정책을 정해 객체를 계속 보관하지 않게 한다. 다수의 스레드가 동일 캐시를 갱신한다면 짧은 락으로 추가·삭제를 동기화해 자료구조 불변식을 보존한다. 데이터 정리·예외·동시 접근·장시간 RSS 변화 시험으로 확인한다. 제공 소스 미공개로 실제 코드 수정은 하지 않았다. [보완 근거](../../evaluation/2026-12-17-naeto-remediation.md#e19-리소스-해제와-스레드-안전).

**기술 판정:** R03 및 E01/E02 충족. RSS가 계단식으로 증가했으며 엄밀한 선형 회귀는 수행하지 않았다. E01은 지속적 증가와 보호 종료 관측에 근거한 기술 판정이며 공식 채점은 아님.
