# B4-2 리눅스 장애 진단

[발표 대본](script.md) · [핵심 시연](demo.md) · [포트폴리오](portfolio.md)

---

## 1. 미션 목표

- 종료한 프로세스와 살아 있지만 작업이 멈춘 프로세스를 구분한다.
- PID·시각·자원 표본과 앱 로그를 연결해 원인을 추적한다.
- OOM·CPU·교착상태를 각각 현상, 증거, 원인, 조치로 기록한다. [공식 미션](../mission.md)

---

## 2. 기술 선택

- Bash와 Linux 표준 도구로 기존 실행 파일을 관측한다. `ps`는 RSS와 스레드 상태를, `/proc`은 PID별 구간 CPU를, `top -H`는 짧은 구간의 스레드별 CPU를 제공한다.
- `systemd-run`으로 자원 제어 그룹(cgroup)의 상한을 적용하고 Bubblewrap으로 파일시스템, PID 공간, 네트워크를 격리한다.
- 4-1 `monitor.sh`의 시스템 지표는 동일 실행의 보조 자료로 연결한다. [B4-2 수집기](../../scripts/diagnostics.sh) · [격리 시험기](../../tests/diagnostics-live.sh)

---

## 3. 아키텍처

```mermaid
flowchart LR
  subgraph Lab[자원 상한이 있는 전용 실행 단위]
    subgraph NS[별도 PID·네트워크·파일시스템]
      A[제공 앱] -->|앱 로그| B[증거 폴더]
      A -->|TCP 15034 리슨 PID| C[ps · proc · top]
      C -->|PID 자원 표본| B
      D[4-1 monitor.sh] -->|시스템 지표| B
    end
  end
  B --> E[장애 보고서 3건과 평가 추적]
```

1 CPU·768 MiB·48 태스크·스왑 0의 상한 안에서 실행했다. [격리 증거](../evidence/2026-12-12-b4-2.md#제한-및-부트-관측)

---

## 4. 핵심 기능

| 경로 | 실제 확인 |
|---|---|
| 시작 점검 | 일반 계정, 필수 설정, TCP 리슨, 오류 입력 종료 |
| 메모리 | 128→256 MB, 생존 17→32초. 두 실행 모두 보호 종료 |
| CPU | 30%는 60초까지 생존, 80%는 21초 종료. 실제 PID 급등 미입증 |
| 교착상태 | PID 생존과 0.00% CPU 표본 50개, true에서 정체, false에서 작업 로그 지속 |

[발표용 조치 전후 비교](visual-evidence.md) · [실측 결과](../evidence/2026-12-12-b4-2.md) · [CPU 재시험](../evidence/2026-12-12-b4-2-cpu-retest.md)

---

## 5. 실행 시연

저장소의 실제 터미널 발췌를 연다. 메모리의 RSS·종료 로그, CPU의 내부 부하·PID별 표본·SIGTERM, 교착상태의 `WAITING`/`BLOCKED` 순으로 읽는다. 발표에서는 앱을 새로 시작하지 않아도 동일한 근거를 확인할 수 있다. [시연 명령](demo.md)

---

## 6. 시험·평가 근거

- 기존 격리 기능 판정은 14 PASS / 1 FAIL이었다. 복구 19/19는 별도 확인했다.
- CPU 재시험에서도 `T04/R04/E03`의 실제 과점유 증거를 확보하지 못했다. 기술 검증 기준은 필수 4/6, 평가 7/20이다.
- 별도 GitHub Actions 안전 검증 16/16 PASS. 제공 앱 장애 실측이나 공식 평가 점수로 합산하지 않는다. [원격 시험](../evidence/2026-12-16-b4-2-github-actions.md)
- 학습자 직접 설명·시연과 공식 평가는 미실시다. [추적표](../evaluation/traceability.md) · [재시험 결과](../evidence/2026-12-12-b4-2-cpu-retest.md#관측-결과)

---

## 7. 문제 해결

- 교착상태 시험에서 CPU 보호가 먼저 발생하자 CPU 설정을 30%로 낮춰 두 스레드 모드를 비교했다.
- 앱의 부하 보고와 PID CPU 수치가 달라, 1초 프로세스 표본에 0.1초 스레드 표본과 cgroup `cpu.stat`을 추가했다. [교착상태 근거](../evidence/2026-12-12-b4-2.md#교착상태-관측) · [CPU 재시험 방법](../evidence/2026-12-12-b4-2-cpu-retest.md#측정-기준)

---

## 8. 한계

80%·100% 재시험의 PID 1초 최고 CPU는 모두 4.95%였다. 앱 내부 `Current Load`의 계산식과 실제 급등을 유도하는 공식 절차는 확인되지 않았다. 표본 간격보다 짧은 버스트와 운영 환경의 서비스 지연은 별도 검증 대상이다. `R01`의 CPU 과점유 핵심 증거도 미충족으로 남아 있다. [CPU 보고서](../reports/cpu.md)

---

## 9. 실행 방법

저장소에서 [시연 명령](demo.md)으로 기록을 먼저 확인한다. 제공 앱 재현은 승인된 별도 네트워크와 cgroup 상한을 확인한 뒤 사례별 새 증거 폴더로 실행한다. [기존 격리 시험 명령](../evidence/2026-12-12-b4-2.md#실행-명령) · [CPU 재시험 명령](../evidence/2026-12-12-b4-2-cpu-retest.md#실행-명령)

---

## 10. 질의응답

- `Current Load`와 `top`은 어떤 범위와 시간 단위로 비교하는가? [E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [E10](../evaluation/EVALUATION_GUIDE.md#b4-2-e10)
- 메모리 종료를 커널 OOM과 어떻게 구분했는가? [E12](../evaluation/EVALUATION_GUIDE.md#b4-2-e12)
- 스레드 두 개가 서로 기다린다는 점을 어떤 로그로 설명하는가? [E15](../evaluation/EVALUATION_GUIDE.md#b4-2-e15)
