# B4-2 핵심 시연

발표용 기본 시연은 보존한 실측 기록을 읽는다. 저장소 최상위에서 아래 순서로 실행한다. 출력은 기존 시험 기록이므로 발표 시간의 신규 관측으로 보고하지 않는다. [슬라이드](slides.md) · [실행과 복구 기록](../evidence/2026-12-12-b4-2.md)

## 시연 순서

1. 메모리 보고서에서 동일 조건의 17→32초와 MemoryGuard 로그를 짚는다. cgroup OOM 카운터도 함께 읽는다.

   ```bash
   sed -n '/^## 메모리 관측$/,/^## CPU 관측$/p' docs/evidence/2026-12-12-b4-2.md
   ```

2. CPU 보고서와 재시험 기록에서 앱 `Current Load`, PID의 1초 구간 CPU, `top -H`의 0.1초 스레드 관측, cgroup 통계를 각각 가리킨다. SIGTERM에서 앱 종료는 확인했으며 실제 PID 과점유는 미관측임을 말한다.

   ```bash
   sed -n '/^## 관측 결과$/,/^## 공급자 확인 항목$/p' docs/evidence/2026-12-12-b4-2-cpu-retest.md
   ```

3. 두 스레드가 보유한 자원과 추가로 요청한 자원을 연결한다. 모드를 끈 대조 실행의 작업 진행과 시험 후 정리를 확인한다.

   ```bash
   sed -n '/^## 교착상태 관측$/,/^## 결과 집계 및 복구$/p' docs/evidence/2026-12-12-b4-2.md
   ```

4. 요구사항 추적표를 열어 `R04`와 `R01`이 남은 이유를 확인한다.

   ```bash
   grep -E '^\| B4-2-(R01|R04|E03|E04) ' docs/evaluation/traceability.md
   ```

## 직접 재현을 요청받았을 때

독립된 전용 네트워크와 승인된 cgroup 상한을 확인한다. [기존 사례별 실행 명령](../evidence/2026-12-12-b4-2.md#실행-명령)이나 [CPU 실행 명령](../evidence/2026-12-12-b4-2-cpu-retest.md#실행-명령)에서 해당 사례 하나와 신규 출력 경로를 사용한다. 끝나면 `conditions.txt`의 `cleanup=PASS`, 비어 있는 `listener.after`, 기록된 종료 이유를 확인한다. 환경이나 시간이 확보되지 않으면 위 기록을 보여준다.

## 안전 도구 시연 (선택, 제공 앱 미실행)

시간이 남으면 일반 Linux 계정에서 `bash tests/diagnostics-safe.sh`를 실행하여 수집기와 CSV/JSON 분석의 연동을 볼 수 있다. [안전 CI 결과](../evidence/2026-12-16-b4-2-github-actions.md)의 일반 프로세스 시험과 같은 목적이며 제공 앱 장애 재현으로 발표하지 않는다. CPU 공식 조건이 미확보되어 해당 앱을 다시 시작하지 않는다. 터미널이 없으면 [발표용 비교표](visual-evidence.md)로 대체한다.

마지막 30초에는 [6요구·20문항 현황](../evaluation/final-readiness.md)을 열어 CPU 및 직접 수행 미충족을 명확히 설명한다.
