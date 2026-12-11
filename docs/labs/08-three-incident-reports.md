# B4-2 제8장 실습. 장애 분석 리포트 3건 작성

> 보고서 초안 3건 작성 · 실제 증거 미검증. 실제 사용자 환경과 평가 재현 NOT_VERIFIED.

[교안](../chapters/08-three-incident-reports.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 8.1 — 증거 목록 및 상태 확인

제5~7장에서 생성한 실제 실행 결과 폴더가 있을 때만 읽는다. 아래 OUT은 본인이 실제 확보한 폴더로 교체한다. 아직 실행하지 않았으면 미확인으로 기록한다.

```bash
read -r -p '실제 증거 폴더: ' OUT
test -d "$OUT" && find "$OUT" -maxdepth 2 -type f
```

find는 파일을 조회한다. 실제 로그 경로와 시간대, PID를 확인하고 증거를 변경하지 않는다. 원본 및 개인정보 제거한 발췌를 구분한다.

## 실습 8.2 — OOM 보고서 초안

### [Bug] OOM / MemoryGuard — 실제 검증 대기

**1. Description (현상 설명)**  
대상 agent-leak-app의 RSS 증가 및 종료 여부: 미확인. 실행 환경, PID, 시작/종료 시각: 미기록.

**2. Evidence & Logs (증거 자료)**  
제5장 결과의 samples.log, console.log, 앱 로그, 커널 OOM 관련 기록: 미확보. 실제 MemoryGuard/SELF-TERMINATED 메시지와 측정 단위를 확인한다.

**3. Root Cause Analysis (원인 분석)**  
가설: 지속적인 메모리 점유 증가로 앱 한도 도달. 실제 보호 정책 및 OS OOM 여부 미확인. 내부 코드 결함 위치는 확인되지 않았다.

**4. Workaround & Verification (조치 및 검증)**

| 항목 | Before | After |
|---|---|---|
| MEMORY_LIMIT / 고정 조건 | 미기록 | 미기록 |
| RSS 변화 / 실제 로그 | 미확인 | 미확인 |
| 종료 원인 / 생존 시간 | 미확인 | 미확인 |

임시 조치 후보: 승인된 범위의 한도 변경. 근본 개선 후보: 참조 수명·자원 해제 및 메모리 안정성 시험. 실제 효과 미검증.

## 실습 8.3 — CPU 보고서 초안

### [Bug] CPU 과점유 / Watchdog — 실제 검증 대기

**1. Description (현상 설명)**  
대상 PID의 CPU 급상승 및 종료 여부: 미확인. 전체 시스템 부하와 구분할 것.

**2. Evidence & Logs (증거 자료)**  
제6장 cpu.log, console.log, 앱 로그 및 top 반복 샘플: 미확보. Watchdog 핵심 메시지와 종료 이유를 실제 확인한다.

**3. Root Cause Analysis (원인 분석)**  
가설: 대상의 과점유로 앱의 CPU 보호 정책 동작. MemoryGuard, 관측 종료 등 대안 원인을 배제하지 않았다.

**4. Workaround & Verification (조치 및 검증)**

| 항목 | Before | After |
|---|---|---|
| CPU_MAX_OCCUPY / 고정 조건 | 미기록 | 미기록 |
| 대상 CPU 추이 / 로그 | 미확인 | 미확인 |
| 종료 여부 / 시간 | 미확인 | 미확인 |

임시 조치 후보: 안전 범위에서 한도 변경. 근본 개선 후보: 작업량 제한·큐·반복 루프 점검. 실제 효과 미검증.

## 실습 8.4 — Deadlock 보고서 초안

### [Bug] 교착상태 / 순환 대기 — 실제 검증 대기

**1. Description (현상 설명)**  
PID 유지, CPU/RSS 정체, 로그 및 작업 진행 중단 여부: 미확인.

**2. Evidence & Logs (증거 자료)**  
제7장 samples.log, threads.log, console.log, 실제 스레드별 보유/대기 자원 로그: 미확보. A→B→A는 원리 예시일 뿐 실제 확인 필요.

**3. Root Cause Analysis (원인 분석)**  
가설: 상호 배제 및 순환 대기. I/O 대기 또는 정상 유휴 상태 가능성도 비교한다.

**4. Workaround & Verification (조치 및 검증)**

| 항목 | Before | After |
|---|---|---|
| MULTI_THREAD_ENABLE | 미기록 | 미기록 |
| PID / CPU/RSS / 마지막 로그 | 미확인 | 미확인 |
| 대기 관계 / 정상 진행 | 미확인 | 미확인 |

임시 조치 후보: true/false 비교. 근본 개선 후보: 락 획득 순서 통일, 제한 대기, 자원 해제. 실제 효과 미검증.

## 실습 8.5 — 검토 및 제출

세 초안을 개인 작업 문서에 복사하여 실제 증거를 채운다. 공식 4개 제목과 전후 조건이 있는지 확인한다. 증거가 없으면 NOT_VERIFIED, 환경 때문에 수행 불가면 BLOCKED 및 사유를 명시한다. Issue 등록과 PDF 제출은 실제 로그를 확보한 후 수행한다. 이번에는 공개 Issue 생성이나 가상의 로그·시간·수치를 작성하지 않았다.

## 사용자 수행 기록

- [ ] 환경·날짜·Git 커밋 및 실제 증거 기록
- [ ] 예상/실제 차이와 오류·조치 기록
- [ ] 평가 질의 설명 및 직접 재현

실제 수행 및 사용자 숙달: NOT_VERIFIED.
