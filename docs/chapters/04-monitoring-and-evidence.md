# B4-2 제4장. 관제 도구 및 증거 수집

> 교안 V1.0 · 공식 원문 기준. 실제 사용자 환경 미검증.

[제3장](03-diagnostic-app-environment.md) · [원문](../mission.md) · [제4장 실습](../labs/04-monitoring-and-evidence.md)

## 학습 목표
- 시스템 전체 지표와 대상 PID 지표를 구분한다.
- ps/top/htop/pstree 및 스레드 관측 옵션을 설명한다.
- 시간·PID·원본 로그·비교 조건을 기록한다.
- 관측 사실과 가설을 구분한다.

준비: 제1~3장, 전용 격리 Linux, 일반 계정 및 복구 조건.

## 4.1 monitor.sh와 프로세스별 CPU·물리 메모리 측정

미션 4-1의 monitor.sh를 활용하되 기존 코드가 시스템 전체 CPU/MEM을 기록한다면 특정 agent-leak-app PID 측정을 추가한다. 상주 메모리 크기(Resident Set Size, RSS)는 프로세스가 물리 메모리에 상주하는 크기이며 ps의 rss는 일반적으로 KiB 단위다. 공유 메모리가 포함될 수 있으므로 실제 누수 크기와 동일하지 않다. ps의 %CPU는 실행 기간 평균에 가까운 지표이고 top의 반복 샘플은 관측 간격의 변화를 확인하는 데 적합하다. CPU 코어 기준과 도구 버전을 기록한다.

## 4.2 ps/top/htop/pstree 및 스레드 도구 옵션

| 도구 | 사용 예 | 의미 |
|---|---|---|
| ps | ps -p PID -o pid,ppid,stat,%cpu,rss,etime,comm | 대상 상태·사용률·시간 |
| top | top -b -d 1 -n 3 -p PID | 배치 모드 반복 측정 |
| htop | htop -p PID | 대화형 관측(설치된 경우) |
| pstree | pstree -p PID | 프로세스/스레드 관계 |
| ps | ps -L -p PID -o pid,lwp,stat,wchan,comm | 스레드 식별·상태·대기 위치 |

PID만으로 대상이 계속 동일하다고 가정하지 않는다. 실행 경로/시작 시각을 대조하고 종료·재사용 가능성을 기록한다. wchan은 커널 대기 위치의 단서이지 락 소유 관계를 직접 증명하지 않는다. 바이너리 디컴파일이나 역공학은 금지다.

## 4.3 PID·타임스탬프·로그·캡처 기록과 비교 조건 통제

```mermaid
flowchart LR
 A[대상 실행 ID와 PID] --> B[시간별 CPU RSS]
 A --> C[앱 로그 원본]
 A --> D[스레드 관측]
 B --> E[조치 전후 비교]
 C --> E
 D --> E
```

실행 ID, Git 커밋, 앱 파일 지문, OS/CPU, 환경 변수 이름과 허용 값, PID 및 시작 시각, 관측 간격과 종료 이유를 기록한다. 정상 기준선을 확보하고 변수 하나만 변경하며 나머지 조건을 고정한다. 캡처는 실제 원본 출력과 연계하고 민감정보는 제거한다. 과거 기록을 현재 실행인 것처럼 사용하지 않는다.

## 4.4 현상·관측 사실·원인 가설 구분

| 유형 | 관측 사실 | 원인 가설 및 추가 검증 |
|---|---|---|
| OOM | RSS 상승 및 프로세스 종료 | MemoryGuard 로그로 자체 종료 확인; 커널 OOM과 구분 |
| CPU | 대상 CPU 상승과 종료 | Watchdog 로그 및 임계치 대조 |
| Deadlock | PID 존재, 로그 정체, 스레드 대기 | 각 스레드가 상대 자원을 기다리는 로그 근거를 추가 확인 |

낮은 CPU나 로그 중단만으로 교착상태를 확정할 수 없다. 높은 RSS만으로 누수라고 확정할 수도 없다. 실제 보고서에는 현상→증거→원인 분석→조치 및 재검증을 기록한다. 이 장은 관측 방법의 준비이며 장애 3종의 원인 규명은 제5~7장이다.

## 평가 연결

[B4-2-E01](../evaluation/EVALUATION_GUIDE.md#b4-2-e01) · [B4-2-E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [B4-2-E05](../evaluation/EVALUATION_GUIDE.md#b4-2-e05) · [B4-2-E08](../evaluation/EVALUATION_GUIDE.md#b4-2-e08) · [B4-2-E09](../evaluation/EVALUATION_GUIDE.md#b4-2-e09) · [B4-2-E10](../evaluation/EVALUATION_GUIDE.md#b4-2-e10) · [B4-2-E11](../evaluation/EVALUATION_GUIDE.md#b4-2-e11) · [B4-2-E16](../evaluation/EVALUATION_GUIDE.md#b4-2-e16) · [B4-2-E20](../evaluation/EVALUATION_GUIDE.md#b4-2-e20)

[추적표](../evaluation/traceability.md). 실제 증거를 확보한 이후 갱신한다. 현재 NOT_VERIFIED.

## 이해 확인

1. RSS와 전체 MEM%는 동일한가? — 아니다. 대상 상주 메모리 크기와 시스템 전체 사용률이다.
2. ps CPU와 top CPU의 차이는? — 측정 기간과 표기 기준이 다르므로 동일한 수치로 해석하지 않는다.
3. 스레드 대기만으로 교착을 확정하는가? — 아니다. 순환 의존 관계 및 실제 로그가 필요하다.
4. 비교 시험에서 중요한 조건은? — 변수 하나만 변경하고 나머지 환경·측정 조건을 기록한다.

## 다음 장

제5장. 메모리 누수와 보호 종료 분석. 실제 사용자 환경의 선행 조건 확인 후 진행한다.
