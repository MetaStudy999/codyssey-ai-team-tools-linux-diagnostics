# B4-2 제9장 실습. 선택 과제: 스케줄링 알고리즘 추론

> 모의 로그 분석 3/3 PASS. 실제 앱 및 사용자 수행 NOT_VERIFIED.

[교안](../chapters/09-scheduling-inference.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md)

## 실습 9.1 — 실제 증거 준비

확보한 원본 로그에서 상대 밀리초, 스레드 ID, 진행률을 추출한다. 동일 PID/실행 및 시간대를 대조한다. 원본 로그를 덮어쓰지 않는다. 없는 자료는 미확보로 기록한다.

## 실습 9.2 — 모의 입력 분석

```bash
work=$(mktemp -d) && cd "$work"
cat > schedule_summary.sh <<'SH'
#!/usr/bin/env bash
# Input: integer milliseconds, thread ID, progress percent (space-separated).
LC_ALL=C awk '
NF != 3 || $1 !~ /^[0-9]+$/ || $2 !~ /^[A-Za-z0-9_-]+$/ || $3 !~ /^[0-9]+$/ || $3>100 {bad=1; next}
{
  if (n && $1<prev_time) bad=1
  if (n && $2!=prev_thread) {print prev_thread "->" $2, "event_gap_ms=" $1-prev_time; switches++}
  prev_time=$1; prev_thread=$2; n++
}
END {if(bad || !n) exit 1; print "events=" n, "switches=" switches+0}
' "$1"
SH
cat > test_schedule.sh <<'SH'
#!/usr/bin/env bash
set -eu
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
printf '%s\n' '100 A 10' '150 A 20' '200 B 10' '250 B 20' '300 C 10' '350 A 30' > "$work/rr"
result=$(bash schedule_summary.sh "$work/rr")
[[ "$result" == *'A->B event_gap_ms=50'* && "$result" == *'events=6 switches=3'* ]]
echo 'PASS interleaved example'
printf '%s\n' '100 A 50' '200 A 100' '300 B 100' > "$work/fcfs"
[[ $(bash schedule_summary.sh "$work/fcfs") == *'events=3 switches=1'* ]]
echo 'PASS sequential example'
printf '%s\n' '200 A 10' '100 B 20' > "$work/bad"
if bash schedule_summary.sh "$work/bad" >/dev/null; then exit 1; fi
echo 'PASS invalid time order'
SH
bash test_schedule.sh
sha256sum schedule_summary.sh test_schedule.sh
```

awk는 입력 필드를 비교하여 스레드 전환과 이벤트 간격을 출력한다. 각 행은 정수 밀리초, ID, 0~100 진행률이다. 오류 반환 시 부분 출력을 증거로 쓰지 않는다. 입력값은 모의 자료이며 공식 앱 로그가 아니다.

2026-12-12 격리 Bash 5.2.37, 실제 3/3 PASS: 교차 예제, 순차 예제, 역순 오류. trap은 해당 시험의 임시 폴더만 정리한다.
- schedule_summary.sh SHA-256: f48ee720a211530db1f7a66b501536d598ee74ea5da35e60c109126bdb851d37
- test_schedule.sh SHA-256: b6772c36bbbcf4bd0431f920c9675b3cf20a4231356e933f1bf784e27c8122d3

## 실습 9.3 — 선택 리포트 초안

| 항목 | 실제 기록 |
|---|---|
| 관찰 개요·PID·환경·시간대 | 미확인 |
| 원본 로그 및 발췌 | 미확보 |
| RR/FCFS/Priority 후보·반례 | 실제 관측 후 작성 |
| 서비스별 장단점 및 한계 | 원리 설명 준비 |
| 결론 | NOT_VERIFIED |

## 실습 9.4 — 실제 관측과 한계

본인 앱의 실제 PID가 확보된 경우 ps -L -p PID -o pid,lwp,cls,rtprio,pri,stat,comm을 읽기 전용으로 실행한다. PID는 실제 값으로 교체한다. OS 정책과 앱 내부 작업 배정은 다르다. 우선순위 변경이나 강제 부하, 역공학을 하지 않는다. 실제 제공 앱의 로그가 없으면 선택 과제는 미검증으로 유지한다.

## 사용자 수행 기록

- [ ] 모의 시험과 실제 로그 구분
- [ ] 환경·날짜·커밋·근거 기록
- [ ] 실제 앱 관측 및 사용자 숙달: NOT_VERIFIED
