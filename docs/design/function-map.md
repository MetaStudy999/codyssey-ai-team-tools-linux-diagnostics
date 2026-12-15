# 함수별 역할·입력·출력 지도

[구성도](architecture.md) · [데이터 흐름](data-flow.md)

## Bash 진단 도구

| 함수 | 입력 | 출력 / 책임 | 실패 |
|---|---|---|---|
| `usage` | 없음 | 사용법 | 2 |
| `fail` | 메시지 | 표준 오류 | 1 |
| `in_range` | 설정값·최솟값·최댓값 | 10진 정수 범위 검사 | 조건 불충족 |
| `preflight` | APP 경로·환경변수 | 일반 사용자·필수 경로·키·ELF·포트 읽기 점검 | 잘못된 환경이면 1; 앱 부트 자체는 별도 확인 |
| `read_process_stat` | PID | 같은 사용자 프로세스의 시작 틱·CPU 누적 틱 | 사라진 대상, 소유권, 좀비 등 거부 |
| `collect` | PID·새 폴더·표본 수·간격 | 원본 conditions/samples/threads/cpu 원본과 새 clock.log 생성 | PID 오류, 기존 폴더·입출력 오류; 대상 종료 시 상태 기록 |

[실제 코드](../../scripts/diagnostics.sh)는 앱을 시작·중단하지 않는다. 기존 실행 경로 및 격리 시험 호환을 위한 작은 단일 파일로 유지한다.

## Python 분석 도구

| 함수 | 입력 | 출력 / 책임 |
|---|---|---|
| `positive_int`, `percentage` | 문자열 | 정수/CPU 값 유효성 검사, 첫 표본 NA 표현 |
| `read_conditions` | conditions.txt | 완료 조건·PID·시작 틱·목표/실제 표본 수 |
| `read_process_samples` | samples.log | 상태·RSS·생존 기간 평균 CPU |
| `validate_clock` | clock.log·표본·조건 | 새 수집의 실제 경과 시각·PID·UTC·표본 수 검증 |
| `warn_utc_order` | 표본·clock 확인 여부 | 중복·역전 UTC 시 표준 오류 경고, 원래 순서 보존 |
| `read_capture` | 수집 디렉터리 | CPU 구간 로그와 같은 PID·UTC·표본 수를 대조한 행 |
| `summarize` | 검증된 조건과 행 | 최대 RSS·CPU, 처음/마지막 RSS·시각, 판정 보류 |
| `cpu_text` | 검증된 행 | 실제 PID 구간 CPU 값을 상대 막대로 출력, NA 보존 |
| `main` | 경로·출력 형식 | 기존 JSON/CSV 또는 cpu-text를 stdout으로 출력, 오류 시 1 |

[실제 코드](../../src/analysis/summarize.py)는 앱 제어·자동 판정·원본 수정 없이 후처리만 수행한다.

## 입문자 읽기 순서

1. README 빠른 시작에서 실행 인자 확인.
2. Bash의 preflight와 collect에서 어떤 로그를 남기는지 확인.
3. Python의 read_capture, summarize에서 수집 파일의 같은 PID 및 시간을 어떻게 대조하는지 확인.
4. [안전 통합 시험](../../tests/diagnostics-safe.sh)과 [단위시험](../../tests/unit/test_summarize.py)으로 정상·오류 사례를 확인.
5. [평가 연결](../evaluation/traceability.md)에서 기술 수치와 실제 장애 판정의 차이를 자신의 말로 설명한다.
