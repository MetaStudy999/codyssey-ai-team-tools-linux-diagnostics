# B4-2 제3장. 장애 재현 앱 실행 환경 구축

> 교안 V1.0 · 공식 요구사항과 실습 권장안을 구분한다. 실제 사용자 환경의 실행은 NOT_VERIFIED.

[제2장](./02-isolation-and-prerequisites.md) · [미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제3장 실습](../labs/03-diagnostic-app-environment.md) · [평가 원문](../evaluation/criteria.md)

## 학습 목표
- 공식 환경 변수와 파일 경로를 정확히 설정한다.
- 실습용 키·로그 디렉터리 권한과 TCP 15034 바인딩 조건을 확인한다.
- 허용 범위의 자원 설정과 부트 성공/실패를 구분한다.

준비: 제2장 격리 환경, 일반 계정, 안전한 복구 경로, 승인된 실습 권한.

## 3.1 일반 사용자와 AGENT_HOME/PORT/UPLOAD_DIR/KEY_PATH/LOG_DIR

공식 미션 4.1은 root가 아닌 일반 사용자 실행을 요구한다. 환경 변수(Environment Variable)는 실행 프로세스에 설정을 전달한다. 쉘의 export는 이후 시작되는 자식 프로세스에 변수를 전달한다.

| 변수 | 공식 조건 |
|---|---|
| AGENT_HOME | 필수 경로 설정 |
| AGENT_PORT | 15034 고정 |
| AGENT_UPLOAD_DIR | $AGENT_HOME/upload_files 존재 |
| AGENT_KEY_PATH | $AGENT_HOME/api_keys 디렉터리 존재 |
| AGENT_LOG_DIR | 디렉터리 존재 및 쓰기 가능 |

4-1의 AGENT_KEY_PATH는 파일 경로지만 4-2는 디렉터리 경로다. 4-1의 t_secret.key와 4-2의 secret.key를 혼용하지 않는다. 이 장은 별도 일반 사용자 전용 임시 작업 디렉터리를 사용한다. 실제 운영 경로 변경은 하지 않는다.

## 3.2 secret.key와 디렉터리 권한 및 15034 바인딩

공식 실습용 secret.key는 $AGENT_HOME/api_keys/secret.key에 한 줄 agent_api_key_test를 기록한다. 이는 공개된 과제 테스트 문자열이지 운영 API 키가 아니다. 운영 비밀은 사용하지 않는다. 실습 디렉터리는 일반 사용자 소유이며 로그 경로는 실제 쓰기 가능해야 한다. 제공 앱은 0.0.0.0:15034에 바인딩할 수 있어야 한다.

0.0.0.0은 모든 IPv4 인터페이스를 뜻하므로 인터넷에 노출되지 않는 격리 VM에서만 실행한다. 포트 점유를 확인하고 기존 서비스를 임의 종료하지 않는다. ZIP의 실제 파일명과 게스트 아키텍처를 대조한다. 원문 표기와 아카이브 파일명이 다르면 확인된 실제 파일을 선택한다. 역공학은 금지된다.

## 3.3 MEMORY_LIMIT 50~512·CPU_MAX_OCCUPY 10~100·MULTI_THREAD_ENABLE 설정

| 변수 | 허용 조건 | 본 장의 계획 예시 |
|---|---|---|
| MEMORY_LIMIT | 정수 50~512 MB | 256 |
| CPU_MAX_OCCUPY | 정수 10~100 % | 80 |
| MULTI_THREAD_ENABLE | true/false, 1/0, yes/no | false |

예시 값은 안전을 보장하는 값이 아니다. 앱 자체 보호 정책과 VM/컨테이너 자원 제한은 별개다. 앱 실행 순간부터 자원 장애가 발생할 수 있으므로 제2장의 격리·자원 상한·관측 시간·복구 조건을 먼저 충족해야 한다. 이후 장애 비교 장에서 변수 하나만 변경하고 나머지를 고정한다.

## 3.4 부트 시퀀스 정상·실패 확인

```mermaid
flowchart TD
 A[일반 계정 및 환경 변수] --> B[경로 키 권한 포트 조건]
 B --> C[제공 앱 시작 점검]
 C -->|조건 충족| D[부트 진행 및 리슨 확인]
 C -->|조건 미충족| E[실패 로그와 종료 기록]
 D --> F[제한 시간 내 관측 후 종료]
```

부트 시퀀스(Boot Sequence)는 시작 전 실행 조건을 점검하는 과정이다. 공식 4-2 원문은 조건 미충족 시 자동 실패를 명시한다. 4-1의 부트 5단계 문구를 4-2의 별도 공식 조건처럼 추가하지 않는다. 실제 4-2 메시지, 종료 코드, PID 및 리슨 상태를 수집한다. 정상 부트 이후 MemoryGuard/Watchdog 등으로 종료될 수 있으므로 시작 성공과 지속 운영 성공을 구분한다. 장애 원인 규명은 후속 장에서 수행한다.

## 평가 연결

[B4-2-E01](../evaluation/EVALUATION_GUIDE.md#b4-2-e01) · [B4-2-E02](../evaluation/EVALUATION_GUIDE.md#b4-2-e02) · [B4-2-E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [B4-2-E04](../evaluation/EVALUATION_GUIDE.md#b4-2-e04) · [B4-2-E05](../evaluation/EVALUATION_GUIDE.md#b4-2-e05) · [B4-2-E06](../evaluation/EVALUATION_GUIDE.md#b4-2-e06) · [B4-2-E08](../evaluation/EVALUATION_GUIDE.md#b4-2-e08) · [B4-2-E20](../evaluation/EVALUATION_GUIDE.md#b4-2-e20)

평가 원문·추적 ID는 유지한다. 관련 문항의 설명·근거·재현은 [추적표](../evaluation/traceability.md)와 연결하며 실제 실행 로그를 확보한 뒤 갱신한다. 현재 DRAFTED / NOT_VERIFIED.

## 이해 확인

### 문제 1. 4-2 AGENT_KEY_PATH는 파일인가?

<details><summary>정답 확인</summary>

아니다. api_keys 디렉터리 경로다.

</details>

### 문제 2. MEMORY_LIMIT의 허용 범위는?

<details><summary>정답 확인</summary>

50~512 MB 정수다.

</details>

### 문제 3. timeout 124는 앱의 보호 종료인가?

<details><summary>정답 확인</summary>

단정할 수 없다. 관측 시간 제한과 앱 로그를 구분한다.

</details>

### 문제 4. 부트 성공과 장애 분석 완료는 같은가?

<details><summary>정답 확인</summary>

아니다. 정상 시작, 이후 장애, 조치 전후 결과는 각각 검증한다.

</details>

## 다음 장

제4장. 관제 도구 및 증거 수집. 실습 성공 및 안전한 복구를 확인한 뒤 진행한다.
