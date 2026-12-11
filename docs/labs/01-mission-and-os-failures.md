# B4-2 제1장 실습. 미션 이해와 운영체제 장애 원리

> 상태: 실습 문서 작성 완료 · 실제 실행 NOT_VERIFIED. 예시·예상 출력과 관측 결과를 구분한다.

[제1장 교안](../chapters/01-mission-and-os-failures.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**실습 목표:** 프로세스·스레드·PID·CPU·메모리를 구분한다. OOM·CPU 과점유·교착상태의 관측 특징을 비교한다. 장애 보고서의 현상·증거·원인·조치·전후 비교를 구성한다.

**준비:** 저장소, Linux Bash, Git. 예상 소요 20~35분(학습자에 따라 다름). 시스템 설정·운영 서비스 변경 금지.

## 실습 1.1 — 자료 및 현재 프로세스 식별

**실행 위치:** 미션 저장소 최상위의 Linux Bash. 기존 환경을 변경하지 않으며 현재 셸만 관찰한다. 자원 장애를 유발하지 않는다.

```bash
pwd
git rev-parse --short HEAD
test -f agent-app-leak.zip && echo "diagnostic archive: present"
ps -p "$$" -o pid,ppid,comm,%cpu,rss
ps -L -p "$$" -o pid,lwp,stat,comm
```

- $$는 현재 셸의 PID, -p는 해당 프로세스 선택, -o는 표시할 열을 정한다.
- ppid는 부모 PID, rss는 실제 메모리 상주 크기(일반적으로 KiB), %cpu는 ps의 CPU 사용률이다.
- -L은 스레드 정보를 표시한다. lwp는 스레드 식별 번호다.
- 예상: 실제 환경에 따라 PID·메모리 값이 다르다. 이는 현재 셸 관측이며 agent-leak-app의 장애 증거가 아니다.

## 실습 1.2 — 가상 로그 분류 및 원인 가설

다음 명령은 직접 만든 가상 문자열을 출력할 뿐 실제 프로그램을 실행하지 않는다.

```bash
printf '%s\n' 'SIMULATED PID=101 RSS_MB=50' 'SIMULATED PID=101 RSS_MB=90' 'SIMULATED MemoryGuard: limit exceeded' 'SIMULATED PID=202 CPU=95%' 'SIMULATED Watchdog: SIGTERM' 'SIMULATED PID=303 thread=A WAITING lock=Y' 'SIMULATED PID=303 thread=B WAITING lock=X'
```

각 줄을 OOM 후보, CPU 과점유 후보, 교착상태 후보로 구분한다. 마지막 두 로그는 대기 중이라는 증거만 있으므로 각 스레드가 보유한 자원과 반복 정체를 추가 확인해야 한다. 예시를 실제 보고서의 증거로 사용하지 않는다.

## 실습 1.3 — 보고서 초안 연습

종이에 또는 자신의 메모에 3건의 빈 구조를 만든다. 수치·실행 결과는 미확인으로 남긴다.

```markdown
# [Bug] 장애 유형 - 한 줄 요약
## 1. Description (현상 설명)
## 2. Evidence & Logs (증거 자료)
## 3. Root Cause Analysis (원인 분석)
## 4. Workaround & Verification (조치 및 검증)
```

| 분류 | 확보할 실제 자료 |
|---|---|
| OOM | 최소 2회 MEMORY_LIMIT 비교, 메모리 상승·종료 로그 |
| CPU | CPU_MAX_OCCUPY 비교, 프로세스 CPU 및 Watchdog 로그 |
| Deadlock | MULTI_THREAD_ENABLE 비교, PID·스레드 관측·마지막 로그 |

### 오류 대응 및 안전

- ps 옵션 오류: Linux 환경인지 확인한다. macOS의 ps 옵션을 혼용하지 않는다.
- 파일 미존재: 현재 커밋과 ZIP 경로를 확인한다.
- 이 장은 장애 재현이 아니다. 실제 앱 실행·과부하·교착 시험은 하지 않는다.

## 실습 완료 체크리스트

- [ ] 공식 미션과 필수 결과물을 읽고 설명했다.
- [ ] 예제 실행 또는 관측을 직접 수행했다.
- [ ] 예상 결과와 실제 결과를 구분하여 기록했다.
- [ ] 관련 평가 질의에 답변하고 부족한 개념을 표시했다.

## 실제 수행 기록 (사용자 작성)

| 항목 | 값 |
|---|---|
| 날짜·시간 / 환경 / Git 커밋 | 미기록 |
| 실제 명령과 출력 | 미실행 |
| 예상과 일치 여부 | NOT_VERIFIED |
| 개인 이해도·재현 여부 | 미확인 |

가상 예제는 SIMULATED 또는 REFERENCE로 표시하고, 실제 미션 증거는 후속 장에서 확보한다.
