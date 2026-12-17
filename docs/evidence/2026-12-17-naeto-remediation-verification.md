# 2026-12-17 네이토 지적 보완 안전 검증

기준: GitHub main `1d7ace84d66d808dfa8bae0bfd45be70a2efa415`에서 읽은 텍스트 파일을 별도 Linux x86_64 6.18.64 환경(일반 계정)에 복원하여 검증했다. 제공 앱 및 B4-1 운영 서비스는 실행·중지·변경하지 않았다. [11문항 보완 및 근거](../evaluation/2026-12-17-naeto-remediation.md).

| 검증 | 명령/대상 | 실제 결과 |
|---|---|---|
| Bash 구문 | `bash -n` scripts/diagnostics.sh, scripts/monitor.sh, tests/diagnostics-safe.sh, tests/diagnostics-smoke.sh, tests/diagnostics-live.sh | 5/5 PASS |
| 단위 시험 | `python3 -m unittest discover -s tests/unit -v` | 기존 28 + 신규 13 = 41/41 PASS |
| 일반 PID 안전 연동 | `bash tests/diagnostics-safe.sh` | 기존 3 + 신규 3 = 6/6 PASS (일반 sleep 프로세스, 경보 로그 생성, 잘못된 증가율 거부, 기존 로그 보존) |
| 경보 실제 경계 | 인공 RSS/clock 표본, 기준값 일치, 연속 상승, 2초 경과, 정체/하락, 부족·조기 종료, 기존 로그, 누락 시계, 잘못된 값 | 단위 시험 13개에 포함. 제공 앱의 실제 누수 경보 아님 |
| 보존 증거 해시 | `sha256sum -c docs/evidence/SHA256SUMS` | 기존 기록 9/9 PASS |
| 문서 링크·앵커·Mermaid | `python3 scripts/check_docs.py` | 오류 0, 20개 Mermaid 구조 검사 PASS. 제공 ZIP 경로는 실제 Git 트리의 존재를 확인해 임시 파일 표시로 링크만 검증했다(바이너리 자체 미수신). |
| 제공 ZIP 스모크 및 실제 앱 | `tests/diagnostics-smoke.sh`, `tests/diagnostics-live.sh` | 미실행. 바이너리 원격 다운로드 제한 / 기존 보호 정책·증거 보존 |

검증 범위: 새 monitor.sh의 제한된 관측 창 이후 경고, 원본 수집 형식 유지, 공식 평가 원문 및 과거 고정 해시 자료 보존. 학습자 직접 설명·공식 재채점과 운영 상시 연동은 미실시. E03 실제 CPU 급등 및 해당 12/17 Watchdog 명시 로그는 계속 BLOCKED, E15 제공 앱의 실제 호출 스택 및 워커-LWP 매핑은 NOT_VERIFIED. 이 상태를 공식 PASS로 바꾸지 않는다.
