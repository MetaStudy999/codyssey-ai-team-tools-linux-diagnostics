# 2026-12-16 KST B4-2 개선 검증 기록

기준 브랜치: `codex/b4-2-mission-dev-20261212-01`, 시작 SHA `b6a98d9b64c6ca1484eb35bbbf302a79f8edc907`.

작업: GitHub 연결로 텍스트 파일을 조회해 독립된 클라우드 작업 폴더에서 수정·시험했다. 로컬 사용자 WSL/iMac·서비스는 사용하지 않았다. Git HTTPS 직접 조회는 TLS 인증서 검사 실패로 중단했으며 인증 검사를 우회하지 않았다. 제공 ZIP을 내려받거나 실행하지 않았다. 단일 ChatGPT 작업자가 논리적 역할을 순차 수행했으며 독립 평가자 검증은 아니다.

환경: Debian GNU/Linux 13, Linux x86_64 6.18.64, Bash 5.2.37, Python 3.12.16, 일반 사용자. 새 분석기는 표준 라이브러리만 사용한다.

| ID | 명령 | 기대 / 실제 | 결과 |
|---|---|---|---|
| KP-T01 | bash -n scripts/diagnostics.sh 및 tests/diagnostics-safe.sh, tests/diagnostics-smoke.sh, tests/diagnostics-live.sh | 셸 문법 오류 없음 / 4개 종료 0 | PASS 4/4 |
| KP-T02 | python3 -m unittest discover -s tests/unit -v | 인공 로그 정상/NA/오류 검증 / Ran 9 tests, OK | PASS 9/9 |
| KP-T03 | bash tests/diagnostics-safe.sh | 일반 sleep PID 2개 표본, CSV·JSON 변환, 첫 구간 NA, 자동 진단하지 않음 / PASS | PASS |
| KP-T04 | 위 안전 시험의 invalid PID 검사 | 종료 코드 2, 결과 폴더 미생성 / PASS | PASS |
| KP-T05 | 위 안전 시험의 기존 폴더 검사 | 종료 코드 1·File exists·원래 conditions 무변경 대조 / PASS | PASS |
| KP-T06 | GitHub Actions safe-checks 실행 | 수동 실행용 정의만 추가, 새 실행 미요청 | NOT_VERIFIED |
| KP-T07 | 기존 제공 앱 smoke/live 및 ARM64 | 제공 ZIP 미다운로드, 실제 앱 시험 미실행; 이전 증거를 새 시험 결과로 표시하지 않음 | NOT_VERIFIED |
| KP-T08 | 실제 PID CPU 과점유 | 동일 제공 앱 공식 조건 미확보, 기존 FAIL 기록 유지 | BLOCKED |
| KP-T09 | 학습자 직접 설명·재현 및 공식 평가 | 사용자 리허설 미실시 | NOT_VERIFIED |

안전 시험 마지막 출력(일반 sleep 프로세스, 제공 앱 아님):

```text
PASS real benign PID capture, CSV and JSON summary
PASS invalid PID rejected
PASS existing evidence folder not overwritten
```

단위시험 9/9 + 안전 연동·경계 3/3 통과를 기존 장애 검증과 합산하지 않는다. 기존 필수 기술 검증 4/6, 평가 기술·형식 7/20, E03 BLOCKED(기존 재시험 FAIL), R01 NOT_VERIFIED를 그대로 유지한다. 셸 정적 검사 도구 ShellCheck는 이번 환경에 없었고 설치하지 않았다.

실제 원시 앱 로그의 수집·영구 보존은 과거 임시 폴더 접근이 없으므로 이번에는 수행하지 못했다. 공식 재현 정보가 확보되면 승인된 격리 환경에서만 추가 시험을 검토한다. 사용자 직접 평가 연습 및 공식 평가는 별도이다.

반영 전 정적 변경 확인: 조회한 기준 텍스트 12개 파일의 Git blob SHA가 원격 기준 트리와 일치했다. 임시 검토 저장소의 `git diff --cached --check`는 종료 0; README의 장·절 제목 및 기존 Bash 실행문 동일, 변경 문서의 상대 파일 경로 누락 0개(앵커 별도 미검증). 이 검증은 전체 Git 체크아웃이나 독립 평가가 아니다.

후속 원격 시험에서 KP-T06이 PASS로 갱신되었다. [GitHub Actions 증거](2026-12-16-b4-2-github-actions.md). 위 표는 최초 개선 시점의 기록이며 제공 앱의 신규 시험 및 평가 결과로 합산하지 않는다.
