# B4-2 제10장 실습. 통합 검증과 실습 환경 복구

> 독립 증거 파일 구조 시험 4/4 PASS. 실제 제공 앱 장애 3종 및 사용자 환경 NOT_VERIFIED.

[교안](../chapters/10-integration-and-environment-recovery.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [제8장 보고서 초안](08-three-incident-reports.md)

## 실습 10.1 — 증거 파일 점검 도구

새 임시 폴더에서 일반 계정 Bash로 실행한다. 앞 장의 실행 결과 폴더 형식을 이용한다. 실제 앱을 실행하거나 원본 증거를 수정하지 않는다.

```bash
work=$(mktemp -d) && cd "$work"
cat > check_evidence.sh <<'SH'
#!/usr/bin/env bash
# Check the existence of chapter 5-7 evidence files, not their truth.
check_case() {
  local type=$1 dir=$2 f missing=0
  [[ -d "$dir" ]] || { echo 'MISSING directory'; return 1; }
  local -a required=(conditions.txt console.log)
  case "$type" in
    oom) required+=(samples.log);;
    cpu) required+=(cpu.log);;
    deadlock) required+=(samples.log threads.log);;
    *) echo 'INVALID case'; return 2;;
  esac
  for f in "${required[@]}"; do
    if [[ ! -L "$dir/$f" && -f "$dir/$f" && -s "$dir/$f" ]]; then
      printf 'PRESENT %s\n' "$f"
    else
      printf 'MISSING %s\n' "$f"; missing=1
    fi
  done
  return "$missing"
}
check_case "$@"
SH
cat > test_check_evidence.sh <<'SH'
#!/usr/bin/env bash
set -eu
work=$(mktemp -d); trap 'rm -rf -- "$work"' EXIT
for f in conditions.txt console.log samples.log cpu.log threads.log; do printf 'SIMULATED\n' > "$work/$f"; done
for kind in oom cpu deadlock; do bash check_evidence.sh "$kind" "$work"; echo "PASS $kind file structure"; done
: > "$work/threads.log"
if bash check_evidence.sh deadlock "$work"; then exit 1; fi
echo 'PASS empty evidence rejected'
SH
bash test_check_evidence.sh
sha256sum check_evidence.sh test_check_evidence.sh
```

-s는 비어 있지 않은 파일, -L은 심볼릭 링크 여부다. 실제 시험(2026-12-12, 격리 Bash 5.2.37): 4/4 PASS — OOM/CPU/Deadlock 파일 구조, 빈 threads.log 거부. 시험 자료는 SIMULATED 한 줄이며 실제 장애 증거가 아니다.
- check_evidence.sh SHA-256: 4b32eeeb314eced813dfe6965ad9cfecb69a0772eb8fd80eb7a381409a5a34c8
- test_check_evidence.sh SHA-256: 1b4d8854573eb0bc9a4a68d4bdca9dd406789731f5f8965d39cb954e0709dfae

실제 결과 폴더를 확보했다면 bash check_evidence.sh oom "실제경로"처럼 실행 종류와 경로를 정확히 입력한다. cpu/deadlock도 각각 Before 및 After 폴더를 확인한다. 이 도구는 파일의 존재·비어 있지 않음을 검사할 뿐 내용, 실행 횟수, PID·시각, 앱 로그 원본 및 원인 판단을 검증하지 않는다. 제5~8장 실제 근거를 수동으로 대조한다.

## 실습 10.2 — 안전 종료 및 복구

```bash
id -u
ss -ltn 'sport = :15034'
free -m
```

제5~7장의 본인 timeout 실행이 끝났는지 확인한다. 잔류 앱이 있다면 실제 PID와 시작 시각 및 소유 계정을 확인하고 사전에 정한 안전 종료 절차를 따른다. 다른 앱을 종료하지 않는다. 환경 변수는 변경 전 기록과 비교해 복구한다. 실제 값이 없으면 미기록으로 남긴다. 결과를 보존하고 본인이 만든 임시 폴더만 정리한다.

## 실습 10.3 — 제출 전 검사표

| 보고서 | 현상·증거·원인·조치 | 전후 비교 | 실제 원본·시각·PID | 상태 |
|---|---|---|---|---|
| OOM | 초안 있음 | 미확인 | 미확보 | NOT_VERIFIED |
| CPU | 초안 있음 | 미확인 | 미확보 | NOT_VERIFIED |
| Deadlock | 초안 있음 | 미확인 | 미확보 | NOT_VERIFIED |

제8장의 세 초안에 실제 로그를 첨부하고 원문 양식으로 PDF 또는 저장소 링크를 준비한다. 실제 제출 및 공개 Issue 작성은 이 실습에서 하지 않는다.

## 실습 10.4 — 최종 기록과 평가 대비

- [ ] 동일 바이너리·환경 및 실제 재현 조건 확인
- [ ] OOM 전후 최소 2회 실행 근거 확보
- [ ] CPU 전후 비교 및 Watchdog 로그 확인
- [ ] Deadlock 스레드 순환 대기 및 true/false 비교 근거 확인
- [ ] 본인 앱 종료·환경 변수·포트 및 자원 회복 확인
- [ ] 세 보고서 최종화 및 사용자 직접 설명
- [ ] E07/E18/E20 질문에 실제 근거로 응답

실제 환경·시각·커밋·증거 파일 경로·사용자 숙달: 미기록/NOT_VERIFIED. 이 장의 문서 작성 완료를 미션 전체 평가 완료와 혼동하지 않는다.
