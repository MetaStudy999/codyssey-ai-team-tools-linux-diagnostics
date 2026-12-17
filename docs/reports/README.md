# B4-2 장애 보고서 3건과 확인 결과

공식 미션의 제출 형태는 GitHub 저장소 링크 또는 PDF다. 세 문서는 GitHub Issue 형태 Markdown이며 각각 실제로 새 이슈를 열어 제출했다는 의미는 아니다. [공식 요구사항](../mission.md) · [최종 평가 점검](../evaluation/final-readiness.md)

| 보고서 | 조건·실측·조치 | 원인과 한계 | 증거 판정 |
|---|---|---|---|
| [메모리 부족 관련 종료(OOM)](oom.md) | 128 MB에서 PID 18 RSS 18,088→146,108 KiB, 17초에 보호 종료. 256 MB에서 32초 | MemoryGuard 보호 로그, 두 실행 oom/oom_kill 증가 0. 정확한 소스 누수 위치 미확인 | 기존 PASS |
| [CPU 과점유(CPU)](cpu.md) | 30%에서 60초 관측 상한 생존, 80%에서 21초 종료. 별도 80/100% 재시험 28/39초에 SIGTERM | 앱 지표와 PID 실제 CPU 다름. PID 1초 최고 4.95% 두 건. 지연도 미측정 | Watchdog 및 전후 비교 PASS, 실제 과점유 BLOCKED |
| [교착상태(Deadlock)](deadlock.md) | true에서 PID 생존과 50개 0.00% CPU 표본, 작업 로그 정지. false에서 60초 관측까지 작업 로그 지속 | 자원 A·B 상호 대기와 스레드 futex 관측. 워커 이름/LWP 대응 미확인 | 기존 PASS |

세 보고서의 제목과 4개 섹션(Description, Evidence & Logs, Root Cause Analysis, Workaround & Verification) 및 Before/After 표를 점검한다. 실측 숫자와 시간은 원본 보고서 기준이고, 원시 로그 전체를 새로 확보한다는 뜻은 아니다.

OOM과 Deadlock은 기존 격리 시험의 실제 근거가 있다. CPU 리포트 구조는 완성되었으나 실제 PID 과점유 증거는 미충족이다. 제출할 때 이 상태를 숨기지 않는다. 환경 설정 변경은 임시 조치이며 세 장애의 영구적 소스 수정은 수행하지 않았다.

## 2026-12-17 사용자 현장 실습 보고서

[현장 실습 증거 색인](../evidence/2026-12-17-b4-2-user-field.md). 위의 기존 3건은 보존 해시를 유지하며, 아래 3건은 사용자가 실제 수행 후 제공한 출력을 별도로 해석한 Issue 형태 보고서다.

| 보고서 | 새 현장 관측 | 기술 판정 |
|---|---|---|
| [메모리](2026-12-17-user/oom.md) | 128→256MB, 18→33초, MemoryGuard 종료, 커널 OOM 이벤트 0 | 기존 PASS 보강 |
| [CPU](2026-12-17-user/cpu.md) | 30→80%, 60→33초, 내부 임계치 위반 51.95%, 실제 PID 최고 4.95% | 실제 과점유 BLOCKED, 조건 비교 PASS |
| [교착상태](2026-12-17-user/deadlock.md) | 순환 대기·PID 유지·스레드 대기·false 후 작업 지속 | 기존 PASS 보강 |

원시 로그 전체의 해시 및 공식 평가 미검증. 제공 출력만으로 원래 누락된 필수 CPU 증거를 충족했다고 주장하지 않는다.
