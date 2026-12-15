# 진단 데이터 계약과 증거 흐름

기존 `collect`의 필드와 출력 형식을 보존하며 완료된 수집 결과를 구조화한다. IP 개선은 새 수집에 별도 clock.log와 선택적 조건 필드를 추가한다. 파일 원본은 증거이며 분석 결과는 파생 자료다.

| 항목 | 원본 / 단위 | 해석 |
|---|---|---|
| time_utc | UTC ISO 8601 | 두 로그의 동일 관측 시각 |
| pid | 프로세스 식별 번호 | conditions의 PID와 일치해야 함 |
| process_start_ticks | /proc의 시작 틱 | 같은 PID 재사용을 구별하는 보조 정보 |
| process_state | ps STAT | 프로세스 상태·보조 표시; 단독 교착 판정 금지 |
| rss_kib | ps RSS, KiB | 현재 물리 메모리 점유 |
| cpu_lifetime_percent | ps %CPU, % | 프로세스 생존 기간 평균 |
| cpu_interval_percent | cpu.log, % | 한 코어를 100%로 계산한 구간 사용률. 첫 행의 NA는 미측정 |
| collector_status | conditions.txt | sample_limit 또는 target_unavailable_or_changed |
| sample_count | conditions 대조 | 실제 행 수. sample_limit이 있으면 완료/중도 종료 상태와 대조. 일부 실패·불완전 파일은 오류 |
| uptime_seconds | clock.log, 초 | 새 수집의 단조 증가 경과 시각. UTC 보정과 무관; CSV/JSON 기존 열에는 추가하지 않음 |
| diagnosis | 파생 JSON | NOT_DETERMINED, 원인 판단은 보고서에서 별도로 수행 |

`threads.log`, 앱 로그, 4-1 호스트 지표, 설정·종료 코드와 커널 자원 제어 카운터는 원본 증거로 유지하고 자동 변환 대상에 포함하지 않는다. 실행별 새 폴더를 사용하며 PID·시각·시작 틱은 다른 머신에 걸친 세계 유일 ID가 아니므로 시험 ID와 환경 및 바이너리 식별 정보를 함께 기록한다.

## 사용 예

이미 종료된 정상 수집 폴더를 대상으로 한다. 실제 앱을 시작하지 않는다. 터미널에서 저장소 루트를 열어 실행한다.

```bash
python3 src/analysis/summarize.py "$CAPTURE_DIR"
python3 src/analysis/summarize.py "$CAPTURE_DIR" --format csv
python3 src/analysis/summarize.py "$CAPTURE_DIR" --format cpu-text
```

`CAPTURE_DIR`은 `conditions.txt`, `samples.log`, `cpu.log`가 있는 개별 수집 폴더다. stdout을 새 파일로 저장할 때 원본 경로에 덮어쓰지 않는다. CSV로 데이터를 가져와 RSS·시간 또는 구간 CPU·시간 차트를 그린다. CPU 평균과 앱의 Current Load를 한 곡선으로 합치지 않는다. 원본이 누락되거나 행 수·PID·시각이 로그 간 다르면 실패하며 임의로 채우지 않는다. 새 수집은 clock_log_version=1과 clock.log가 있어야 하고, PID·UTC·행 수와 실제 경과 시간의 증가를 검증한다. UTC 중복·역전은 시계 보정 가능성이 있어 경고를 표준 오류로 보내고 수집 순서를 유지한다. 과거 수집은 clock.log 및 sample_limit이 없더라도 기존 정상 형식을 읽으며 해당 값이 확인되지 않았음을 유의한다. cpu-text의 막대는 관측 최고값에 맞춘 상대 길이이며 실제 앱 내부 Load와 구분한다. JSON/CSV 필드와 종료 코드는 유지한다.

## 원시 증거 보존

[기존 공개 증거 9건의 무결성 확인](../evidence/integrity.md).

- 기존 보고서와 실측 발췌는 Git에 유지한다. 이번 작업은 과거 /tmp 원시 로그를 재확보하지 못했다.
- 후속 승인 실습에서 수집 폴더의 날짜·커밋·실행 사례·환경·해시(보안 정보 제외) 및 보관 위치를 기록한다.
- 비밀 키, 개인정보, 임의 호스트 경로, 제공 바이너리 사본을 새 증거로 공개하지 않는다. 원본 공개가 불가능하면 검토된 발췌와 제한 사유를 보존한다.
