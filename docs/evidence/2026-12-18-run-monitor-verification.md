# 2026-12-18 관제 간편 실행기 검증

기준: main `de4df583edbb80a1385c6d952ffe8ba3f25f4677`. 사용자 요청은 PID와 결과 경로를 매번 입력하는 부담을 줄이는 것이다. 기존 [monitor.sh](../../scripts/monitor.sh), [diagnostics.sh](../../scripts/diagnostics.sh), [run-app.sh](../../scripts/run-app.sh) 및 제공 앱은 변경하지 않았다.

- [간편 실행기](../../scripts/run-monitor.sh) · [따라하기](../labs/04-monitoring-and-evidence.md#관제-간편-실행) · [추가 시험](../../tests/unit/test_run_monitor.py).
- 실제 앱을 관제하는 기본 모드는 동일 Linux 환경에서 현재 사용자가 소유한 실행 파일 이름을 확인한다. 여러 대상은 선택을 요구한다. 연습 모드는 실제 장애 없는 sleep 표본을 별도 표기한다.
- 명시적인 `--case`는 기존 자원 제한/격리 실행기를 호출하고 그 PID 표본을 종료 후 분석한다. 실패 시 직접 실행, 재시도, 서비스 종료를 하지 않는다.

## 검증

환경: 클라우드 Linux, 일반 계정. 원격 Git 트리의 텍스트 파일 95개를 내려받아 blob SHA를 대조했다. 제공 ZIP은 다운로드·실행하지 않았고 원격 트리 존재만 확인했으며, 문서 경로 검사에만 빈 표식을 사용했다.

| 시험 | 실제 결과 | 비고 |
|---|---|---|
| Bash 문법 검사 | 7/7 PASS | 새 실행기 포함 |
| Python 단위시험 | 61/61 PASS | 기존 53개 및 신규 8개 |
| 안전 연동/경계 | 6/6 PASS | 일반 sleep 및 기존 로그 보호 |
| 기존 고정 증거 해시 | 9/9 PASS | 기존 원본 변경 없음 |
| Markdown/Mermaid 구조 | 오류 0 | 경로 검사에 원격 ZIP 경로 표식 사용 |

신규 시험: 도움말·잘못된 옵션, 앱 없음, 잘못된 실행 파일, 복수 앱, 자동 선택(일반 sleep 복사본), 실제 연습 로그, 기존 격리 실행기 호출(모의 실행기에서 안전한 sleep 표본), 실패 전파. 실제 장애 앱 실행, 사용자의 iMac OrbStack 실환경 및 공식 평가 결과는 NOT_VERIFIED이다.
