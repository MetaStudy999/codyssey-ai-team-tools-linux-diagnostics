# 실습 환경 설정 기준

실제 실행 설정은 기존 [실습 3장](../docs/labs/03-diagnostic-app-environment.md)과 [격리 시험기](../tests/diagnostics-live.sh)를 기준으로 한다. 아래는 학습용 참조이며 자동으로 source/실행하지 않는다.

| 설정 | 허용 범위 또는 조건 |
|---|---|
| AGENT_PORT | 15034, 현재 네트워크 네임스페이스 내 충돌 없어야 함 |
| MEMORY_LIMIT | 50~512 정수 MB |
| CPU_MAX_OCCUPY | 10~100 정수 %; 내부 지표 정의는 공급자 확인 대기 |
| MULTI_THREAD_ENABLE | 공식 true/false 권장, 기존 점검기는 별칭도 지원 |
| AGENT_HOME / AGENT_UPLOAD_DIR / AGENT_KEY_PATH / AGENT_LOG_DIR | 일반 사용자 전용 경로, 실습 문서의 정확한 변수명을 사용하고 로그 권한 검증 |
| secret.key | 공식 교육용 테스트 키를 별도 실습 폴더에 두며 Git 및 출력에는 저장 금지 |

## 기존 실측 사례 (재현 실행 지시 아님)

| 구분 | 변경 전 | 변경 후 | 결과 |
|---|---|---|---|
| 메모리 한도 | 128 MB | 256 MB | 생존 17→32초, 앱 보호 종료 관측 |
| CPU 설정 | 30% | 80%, 이후 100% 재시험 | Watchdog 종료 비교 확인; 실제 CPU 과점유 미입증 |
| 스레드 모드 | true | false | CPU 30% 조건에서 순환 대기·작업 로그 비교 |

실제 장애 실험은 CPU 1개 이하, 768 MiB 이하, 최대 48 태스크, 스왑 0, 전용 네트워크, 종료 시 포트·PID 회수 조건을 지켜야 한다. 승인 조건과 공식 재현 절차가 없다면 저장된 증거를 이용한 설명으로 대체한다.

[이전 격리 시험 기록](../docs/evidence/2026-12-12-b4-2.md) · [CPU 미해결 기록](../docs/evidence/2026-12-12-b4-2-cpu-closeout.md)
