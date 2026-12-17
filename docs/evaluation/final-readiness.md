# 최종 평가 준비 현황

2026-12-16 KST 판정 기준(아래에 2026-12-17 현장 결과 추가). [공식 미션](../mission.md), [공식 평가 원문](criteria.md), [기존 추적표](traceability.md)를 대조했다. 질문과 순서 및 판정을 변경하지 않는다. 아래 ID는 저장소 내부 추적용이다.

## 6개 요구사항 최종 점검

| ID | 확인할 핵심 | 실제 근거 | 판정 |
|---|---|---|---|
| R01 | 3개 Issue 형태 보고서, 필수 증거·전후 비교 | [보고서 3건](../reports/README.md), CPU 실측 미충족 | NOT_VERIFIED |
| R02 | 일반 계정, 필수 환경, 포트·키, 정상·오류 부트 | [10/10 부트 조건](../evidence/2026-12-12-b4-2.md#제한-및-부트-관측) | PASS (x86_64) |
| R03 | 대상 PID 메모리 증가·자체 보호 종료·한도 변화 | [128→256 MB, 17→32초](../reports/oom.md) | PASS |
| R04 | 대상 PID CPU 급등·Watchdog 종료·설정 전후 비교 | [재시험](../evidence/2026-12-12-b4-2-cpu-retest.md#관측-결과), [재개 조건](cpu-confirmation-request.md) | BLOCKED (기존 FAIL) |
| R05 | PID 생존·로그 정지·스레드 대기·모드 변화 | [True/False 비교](../reports/deadlock.md) | PASS |
| R06 | 제한된 격리·표준 도구·역공학 금지·정리 | [복구 기록](../evidence/2026-12-12-b4-2.md#결과-집계-및-복구) | PASS (x86_64) |

필수 4/6 PASS. R01의 보고서 형식 점검과 필수 증거 충족은 서로 다르다. E01의 관측은 계단식 상승이며 정확한 선형 회귀를 실시했다는 뜻은 아니다. E03의 앱 내부 지표나 별도 일반 PID 시험을 실제 CPU 과점유 증거로 바꾸지 않는다. ARM64 및 공식 평가는 미검증이다. 사용자 x86_64 현장 실습은 아래 별도 기록으로 갱신했다.

## 20문항 빠른 검토

답변 요령: 결론 한 문장, 실제 근거 한 개, 측정 한계 또는 다음 조치 한 문장. 원문 전문과 상세 설명은 링크된 기존 자료에서 확인한다.

| ID | 30초 핵심 답변 및 보여줄 근거 | 기술 또는 학습자 상태 |
|---|---|---|
| [E01](answers.md#b4-2-e01) | PID 18 RSS 18,088→146,108 KiB, MemoryGuard 로그와 코드 137; 계단식 증가를 확인 | PASS |
| [E02](answers.md#b4-2-e02) | 메모리 128→256 MB, 생존 17→32초; 누수 자체 해결은 아님 | PASS |
| [E03](answers.md#b4-2-e03) | Watchdog SIGTERM 확인, PID 1초 최고 4.95%; 내부 부하와 실제 CPU 급등 구분 | BLOCKED |
| [E04](answers.md#b4-2-e04) | 30%는 60초 관측 상한까지 생존, 80%는 21초에 앱 종료; 종료 이유 확인 | PASS |
| [E05](answers.md#b4-2-e05) | PID 18 생존, 0.00% CPU 50개 표본, RSS 18,148~18,320 KiB, 작업 로그 정지 | PASS |
| [E06](answers.md#b4-2-e06) | CPU 30%, 메모리 512 MB 고정 후 true/false 비교, false에서 작업 로그 지속 | PASS |
| [E07](answers.md#b4-2-e07) | 세 보고서의 현상·증거·원인·조치 및 Before/After 구조를 확인 | PASS (형식) |
| [E08](answers.md#b4-2-e08) | 사례마다 PID·UTC 시각·로그 메시지 연결; 서로 다른 실행의 PID 혼용 금지 | PASS (근거 형식) |
| [E09](answers.md#b4-2-e09) | 4-1은 시스템 MEM, 신규 B4-2 monitor.sh는 대상 PID의 RSS KiB·증가율 기록. [명령과 열 설명](2026-12-17-naeto-remediation.md#e09-monitorsh와-메모리-추적) | NOT_VERIFIED |
| [E10](answers.md#b4-2-e10) | ps는 생존 평균, /proc 차분은 PID 측정 구간, top -H는 스레드별 관측 | NOT_VERIFIED |
| [E11](answers.md#b4-2-e11) | PID 생존 확인, 자원 추이·로그 시각·스레드 대기 대조, 순환 의존 관계 연결 | NOT_VERIFIED |
| [E12](answers.md#b4-2-e12) | MemoryGuard 보호 종료와 커널 OOM 구분. cgroup oom/oom_kill 증가 0 | NOT_VERIFIED |
| [E13](answers.md#b4-2-e13) | 실제 과점유라면 격리·제한·종료로 영향 감소 가능. 이 시험은 실제 급등 미입증 | NOT_VERIFIED |
| [E14](answers.md#b4-2-e14) | 상호 배제, 점유 대기, 비선점, 순환 대기. 두 자원 보유·요청 관계를 그림으로 설명 | NOT_VERIFIED |
| [E15](answers.md#b4-2-e15) | 두 워커의 보유·대기 로그로 순환 관계 연결; 워커 이름과 LWP 일대일 매핑 미확인 | NOT_VERIFIED |
| [E16](answers.md#b4-2-e16) | 신규 monitor.sh로 같은 PID·시작 틱의 RSS 증가율·연속 경보 구현. [운영 연동 제안](2026-12-17-naeto-remediation.md#e16-운영-관제-개선), 제공 앱 오탐 검증 별도 | NOT_VERIFIED |
| [E17](answers.md#b4-2-e17) | 서비스 영향이 판단 기준. 교착상태는 PID 생존으로 장애가 숨을 수 있어 위험. 실제 운영 치명도 미측정 | NOT_VERIFIED |
| [E18](answers.md#b4-2-e18) | 메모리 압력·서비스 영향 우선 확인, 가능하면 PID·스레드 증거 보존, 격리 및 복구. 동시 실측 없음 | NOT_VERIFIED |
| [E19](answers.md#b4-2-e19) | 데이터 수명 관리, 작업량 제한, 공통 락 획득 순서. 제공 소스 미확인·개선 제안 | NOT_VERIFIED |
| [E20](answers.md#b4-2-e20) | 자원 상한·지표 정의·샘플링 간격부터 고정, 변수 하나씩 바꾸고 복구 확인 | NOT_VERIFIED |

7 PASS, 1 BLOCKED, 12 NOT_VERIFIED. 공식 답변/설명/증거/재현의 20개 ID는 [현장 안내](EVALUATION_GUIDE.md)에서 확인한다. 위 표는 학습자 답변을 대체하지 않으며 공식 배점이 아니다. 실제 학습자는 [모의 평가 기록지](rehearsal-record.md)에 직접 설명과 결과를 기록한다.

## 발표 직전 열어 둘 페이지

[보고서 3건](../reports/README.md) · [8분 발표 대본](../presentation/script.md) · [읽기 전용 시연](../presentation/demo.md) · [입문자 코드 해설](beginner-code-guide.md) · [제출 확인](../submission/final-checklist.md).

## 2026-12-17 사용자 현장 평가 근거

[현장 관측 출처와 한계](../evidence/2026-12-17-b4-2-user-field.md). 2026-12-16 표의 판정과 수치는 보존한다. 새 출력은 다음에 연결한다.

| ID | 사용자 현장 근거 | 판정 |
|---|---|---|
| R02/R06 | 정상 부트 6/6·격리 상한, 장애 시험 정리 및 B4-1 최종 조회. 부트 외부 삭제 오류 및 이전 실패 별도 | 기존 PASS 유지 |
| R03/E01/E02 | [메모리 18→33초](../reports/2026-12-17-user/oom.md), RSS 증가·보호 종료·커널 OOM 증가 0 | 기존 PASS 보강 |
| R04/E03 | [CPU](../reports/2026-12-17-user/cpu.md) 내부 51.95%, 실제 최고 4.95%, 새 실행 명시적 Watchdog 증거 없음 | BLOCKED |
| E04 | CPU 30→80%, 60→33초 | 기존 PASS 보강 |
| R05/E05/E06 | [교착](../reports/2026-12-17-user/deadlock.md) 보유·대기 로그, PID/RSS/CPU·스레드 및 true/false | 기존 PASS 보강 |
| R01/E07/E08 | 새 Issue 형태 보고서 3건, 원시 로그 전체 독립 검증 미완료, CPU 필수 증거 미충족 | R01 NOT_VERIFIED, E07/E08 기존 형식 PASS |
| E09~E20 | 직접 실습과 별개로 학습자 구두 설명 및 공식 평가 미확인 | NOT_VERIFIED |

**집계 유지: 필수 4/6, 평가 기술·형식 7/20.** 신규 현장 출력이 기존 판정 전체를 새로 독립 검증한 것은 아니다. 원본이 추가 확보될 경우 그 SHA-256 및 전체 로그 일치 여부를 별도 기록한다.
