# 2026-12-17 간편 실행기 run-app.sh 검증

기준: main `e70114ee85c110411247411806c76472a68ebfe9`. 기존 제공 앱 직접 실행 시 `Critical Env 'AGENT_HOME' is missing`이라는 사용자 출력에서 시작했다. 제공 앱 자체나 환경변수 규칙 변경이 아닌 기존 격리 시험기를 안전하게 호출하는 실행 편의 기능이다.

[실행기](../../scripts/run-app.sh) · [간편 실행 안내](../labs/03-diagnostic-app-environment.md#간편-실행-run-appsh) · [기존 격리 시험기](../../tests/diagnostics-live.sh) · [신규 시험](../../tests/unit/test_run_app.py).

## 실제 검증 결과

환경: Linux x86_64, 일반 사용자. GitHub main의 텍스트 파일 92개를 Git blob 해시와 대조하여 기존 내용 일치를 확인했다. 제공 ZIP 바이너리는 이번 검증 환경에 내려받지 못했으나 원격 Git 트리에 존재한다. 임시 파일은 문서 링크 검사에만 사용하고 실제 바이너리·실행 증거로 취급하지 않는다.

| 검증 | 실제 결과 | 범위 |
|---|---|---|
| Bash 문법 | 6/6 PASS | 기존 5개 및 run-app.sh |
| 단위시험 | 53/53 PASS | 기존 41개 + 신규 12개 |
| 정상 PID 연동·경계 | 6/6 PASS | 기존 실제 sleep PID 및 관제 기능 유지 |
| 기존 증거 SHA-256 | 9/9 PASS | 기존 고정 증거 변경 없음 |
| 문서 링크·앵커·Mermaid | 오류 0 | 72개 문서, 1205개 상대 링크, 625개 앵커, 20개 Mermaid 구조 검사 |
| 실제 run-app.sh 도움말 | 종료 0 | 실행 옵션 출력, 앱 미실행 |
| 실제 run-app.sh boot | 종료 1, ZIP 없음 | 실행 차단 정상. 현재 환경은 cgroup v2 경로도 없으며 사용자 systemd 세션 조회도 종료 1 |
| 실제 제공 앱 부트·장애 재현 | BLOCKED | 안전한 실행 전제 미충족; 앱 실행 0회 |

신규 단위시험은 실제 Bash 실행기를 실행하되 systemd-run 및 시스템 조건에 모의 도구를 사용한다. 실제 제공 바이너리 또는 호스트 서비스는 실행하지 않는다. 다음을 확인했다: 도움말, 잘못된 인자, 사전 점검 무실행, CPU/메모리/스왑/태스크/시간/정리 상한 전달, 경로에 공백이 있는 경우, 반복 실행 증거 분리, 장애 수집과 부트 성공 구분, 실패 코드 전파·로그 보존, 부트 증거 누락·정리 실패·리스너 잔존 거부, monitor/ZIP 누락, 사용자 systemd/cgroup 제한 미충족, 손상 ZIP 및 저장소 원시 로그 보호.

## 현장 부트 검증 방법

안전한 격리 조건과 기존 B4-1 monitor.sh가 있는 Linux 일반 사용자 환경에서 `bash scripts/run-app.sh check` 후 `bash scripts/run-app.sh boot`를 수행한다. `BOOT_OBSERVED`는 기존 시험기의 `boot_observed`, 동일 실행 PID와 수집·관제 로그, 종료 및 리스너 정리, 성공 코드가 확인된 경우에만 출력한다. `CAPTURE_COMPLETE`는 장애 원인 확정이 아닌 수집·정리 성공이다. 사용자 현장에서 실제 제공 앱을 실행한 결과는 신규 증거 폴더에서 확인하며, 이번 모의 시험을 대체 증거로 사용하지 않는다.
