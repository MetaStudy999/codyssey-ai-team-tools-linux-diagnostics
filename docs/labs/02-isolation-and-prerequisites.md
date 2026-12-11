# B4-2 제2장 실습. 격리 환경과 선행 미션 준비

> 문서 작성 완료 · 실제 사용자 환경 실행 NOT_VERIFIED. 예상 결과와 실제 결과를 구분한다.

[교안](../chapters/02-isolation-and-prerequisites.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**목표:** Linux 게스트와 진단 바이너리의 아키텍처를 확인한다. 4-1 관제 코드의 측정 범위와 4-2 준비 조건의 차이를 설명한다. 장애 재현 전 자원 상한, 관측 종료 및 복구 기준을 정한다.

**준비:** 격리 Linux, 일반 계정, Git 저장소. 예상 30~60분(환경별 차이). 패키지 설치/설정 변경은 명시된 조건에서만 수행한다.

## 실습 2.1 — 환경과 ZIP 점검

실행 위치: 격리 Linux 게스트의 4-2 저장소 최상위. 일반 계정에서 실행한다.

```bash
cat /etc/os-release
uname -m
id
git rev-parse HEAD
test -f agent-app-leak.zip && echo 'ZIP present'
unzip -l agent-app-leak.zip
unzip -tq agent-app-leak.zip
sha256sum agent-app-leak.zip
```

unzip -l은 목록, -tq는 압축 검사, sha256sum은 기록용 파일 지문이다. 실제 파일명은 원문과 대조한다. 아키텍처가 맞지 않으면 실행을 중지한다. 이 장에서는 압축을 풀거나 실행하지 않는다.

## 실습 2.2 — 선행 관제 점검과 리슨 확인

```bash
for tool in bash ps top pstree ss free df unzip file; do
  command -v "$tool" || printf 'MISSING %s\n' "$tool"
done
ss -ltn 'sport = :15034'
ps -p "$$" -o pid,%cpu,rss,etime,comm
```

ss 필터는 로컬 TCP 15034 리슨 상태를 확인한다. 결과가 있으면 기존 서비스를 임의 종료하지 않는다. ps는 현재 셸의 PID 및 자원을 표시한다. rss는 일반적으로 KiB이며 이 결과는 앱 장애 증거가 아니다.

4-1 저장소가 별도 경로에 있다면 그 저장소 폴더로 이동한 뒤 아래 읽기 전용 점검을 수행한다.

```bash
git rev-parse HEAD
if test -f backup/scripts/monitor.sh; then
  bash -n backup/scripts/monitor.sh
  grep -nE 'pgrep|ps |free|top|ss |netstat|CPU|MEM|DISK' backup/scripts/monitor.sh
else
  echo 'archived monitor.sh not found'
fi
```

bash -n은 문법만 검사하고 스크립트를 실행하지 않는다. grep은 관련 줄을 찾는다. 현재 활성 관제 코드가 있으면 해당 경로를 확인 후 비교한다. 보관본을 운영 경로로 복사하거나 실행하지 않는다. 실제 코드를 읽고 전체 자원인지 PID별 자원인지 분류한다.

## 실습 2.3 — 자원 기준선 및 중지 계획

```bash
free -m
df -h /
nproc
ps -p "$$" -o pid,rss,%cpu,etime
```

free -m은 메모리, df -h /는 루트 파티션, nproc은 사용 가능한 처리 장치 수를 표시한다. 호스트와 게스트 여유량을 따로 확인한다.

다음은 기록 양식이며 수치는 사용자 환경 확인 후 정한다. 예를 들어 관측 시간 60초는 계획 후보이지 공식 요구나 실행 결과가 아니다.

| 계획 항목 | 작성값 |
|---|---|
| 게스트 CPU/RAM 및 호스트 여유량 | 미기록 |
| VM/컨테이너 제한 및 확인 방법 | 미기록 |
| 기준 MEMORY_LIMIT/CPU_MAX_OCCUPY/MULTI_THREAD_ENABLE | 공식 범위 내 결정 |
| 관측 시간·중지 조건 | 미결정 |
| 안전 종료·복구 콘솔/스냅샷 | 미확인 |
| 정상 기준선·측정 간격 | 미기록 |

실제 비교는 후속 장애 장에서 실행한다. 이 장에서는 메모리 누수나 CPU 과점유를 유발하지 않는다.

## 실습 2.4 — 제약 확인

[공식 원문](../mission.md)의 개발 환경·제약 사항을 읽고 허용 도구와 금지 행위를 말로 구분한다. 원본 ZIP이 누락되거나 아키텍처가 다르면 BLOCKED로 기록한다. 포트 점유 및 관제 미검증은 다음 장 실행 전 해결 조건이다.

## 실습 완료 체크리스트

- [ ] 게스트와 운영 호스트 구분 및 아키텍처 확인
- [ ] 도구·자료 확인, 누락 또는 차단 사유 기록
- [ ] 안전한 복구 접근 및 다음 장 준비 조건 확인
- [ ] 관련 평가 질문을 직접 설명

## 실제 수행 기록

| 항목 | 기록 |
|---|---|
| 실행 날짜·환경·Git 커밋 | 미기록 |
| 실행 명령/출력 및 예상 비교 | 미실행 |
| 차단/오류 및 조치 | 미확인 |
| 환경 구축 및 재현 | NOT_VERIFIED |

실제 로그와 설정 증거를 확보하기 전 PASS로 표시하지 않는다.
