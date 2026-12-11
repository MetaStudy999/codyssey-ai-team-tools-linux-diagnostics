# B4-2 제2장. 격리 환경과 선행 미션 준비

> 교안 V1.0 · 공식 미션 기준과 안전한 환경 준비 권장안을 구분한다. 실제 게스트 설정 및 앱 시험은 미검증이다.

[제1장](./01-mission-and-os-failures.md) · [미션 원문](../mission.md) · [학습 목차](../../README.md#13-장별-따라하기) · [제2장 실습](../labs/02-isolation-and-prerequisites.md) · [평가 원문](../evaluation/criteria.md)

## 학습 목표
- Linux 게스트와 진단 바이너리의 아키텍처를 확인한다.
- 4-1 관제 코드의 측정 범위와 4-2 준비 조건의 차이를 설명한다.
- 장애 재현 전 자원 상한, 관측 종료 및 복구 기준을 정한다.

준비: 제1장 개념, 저장소, 격리 Linux 게스트와 일반 계정. 시스템 변경 전 승인 및 복구 가능 여부 확인.

## 2.1 Linux 환경·CPU 아키텍처·제공 ZIP 확인

공식 원문은 제공 Python 기반 바이너리를 실행할 수 있는 Linux 환경을 요구한다. 로컬 또는 격리 환경(Docker 등)을 권장한다. 이 장에서는 앱을 실행하지 않는다. uname -m으로 게스트 아키텍처를 확인하고 ZIP 목록으로 실행 파일을 확인한다.

원문 표기: agent-app-leak-x86, agent-app-leak-arm64. 현재 파일은 저장소 최상위의 agent-app-leak.zip이다. 원문에 남은 과거 미등록 문구는 보존하고 현재 저장소의 파일 존재와 실제 실행 가능 여부를 별도로 확인한다. 파일명은 압축 목록과 대조하며, 바이너리 형식 확인 외에 내부 분석은 수행하지 않는다.

## 2.2 4-1의 관제 스크립트 및 계정/포트 정책 확인

[선행 4-1 저장소](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor)의 관제 스크립트를 활용한다. 보관본은 backup/scripts/monitor.sh이고 현행 구현은 아직 검증되지 않았다. 보관 코드가 정상 동작한다고 가정하지 않고 정적 검토를 먼저 수행한다.

| 구분 | 미션 4-1 | 미션 4-2 |
|---|---|---|
| 대상 | agent-app | agent-leak-app |
| 실행 계정 | 일반 계정 | root 아닌 일반 계정 |
| 앱 포트 | TCP 15034 | TCP 15034 (고정) |
| 키 경로 변수 | AGENT_KEY_PATH는 키 파일 경로 | AGENT_KEY_PATH는 api_keys 디렉터리 경로 |
| 키 파일 | t_secret.key | secret.key |
| 측정 | 시스템 자원 및 프로세스/포트 | 특정 PID의 CPU·메모리·스레드·로그 변화 |

두 앱이 같은 주소/포트에 동시에 바인딩할 수 없는 경우가 있으므로 별도 VM을 사용하거나 기존 앱이 승인된 절차로 종료되었는지 확인한다. 다른 프로세스를 임의 종료하지 않는다.

RSS(Resident Set Size, 실제 물리 메모리에 상주하는 크기), 프로세스 CPU 및 스레드별 상태를 관측해야 한다. 4-1 monitor.sh의 시스템 전체 자원 사용률만으로 4-2의 프로세스별 증거를 대체할 수 없다. ps/top 등으로 보완할 계획을 세운다.

### 4-2 준비 조건

AGENT_HOME 필수, AGENT_PORT=15034, AGENT_UPLOAD_DIR=$AGENT_HOME/upload_files, AGENT_KEY_PATH=$AGENT_HOME/api_keys, AGENT_LOG_DIR는 존재하고 쓰기 가능해야 한다. secret.key는 공식 실습용 값과 경로를 적용하되 운영 키를 사용하지 않는다. 구체적 구성은 제3장에서 수행한다.

## 2.3 실습 자원 한도·종료·복구 기준 설정

앱 자체 임계치와 VM/컨테이너 자원 제한을 구분한다.

| 변수 | 공식 허용 조건 |
|---|---|
| MEMORY_LIMIT | 정수 50~512 MB |
| CPU_MAX_OCCUPY | 정수 10~100 % |
| MULTI_THREAD_ENABLE | true/false, 1/0, yes/no 허용 |

앱의 MemoryGuard/Watchdog은 자체 보호 정책이다. VM 또는 컨테이너 메모리/CPU 제한은 호스트 보호 목적의 별도 장치다. 컨테이너 상한이 너무 낮으면 커널/런타임이 먼저 종료하여 공식 앱 보호 로그를 얻지 못할 수 있다. 상한 선택은 게스트의 기본 점유량과 호스트 여유를 확인하고 문서화한다.

```mermaid
flowchart TD
 A[격리 환경 확인] --> B[정상 기준선 기록]
 B --> C[관측 시간과 중지 기준 설정]
 C --> D[후속 장에서 앱 실행]
 D --> E[로그 및 PID 자원 관측]
 E --> F[안전 종료 및 복구 확인]
```

운영 호스트의 여유 메모리 급감, 다른 서비스 영향, 관측 시간 초과, 격리 한도 접근, 로그 기록 불능이면 실습을 중단한다. 실제 앱 실행 시에만 소유한 대상 PID를 확인하고 정상 종료를 우선하며 필요한 경우 별도 승인된 절차로 신호를 사용한다. 조치 전후 비교는 한 번에 변수 하나를 바꾸고 나머지 조건을 고정한다. 관측 제한 시간에 도달했으면 종료 사건과 관측 중단을 구분한다.

## 2.4 바이너리 디컴파일·역공학 금지

공식 제약: 제공 바이너리 디컴파일 및 리버스 엔지니어링을 시도하지 않는다. 허용 범위는 표준 Linux 도구를 이용한 외부 상태와 실행 로그 관찰이다. file로 형식과 아키텍처를 확인하고 ZIP 무결성을 검사하는 것은 환경 준비에 해당한다. 내부 코드를 해석하거나 추출하는 도구는 사용하지 않는다.

실제 소스 변경은 가정상의 개선 제안으로만 다룬다. 보고서에서 확인한 사실과 원인 가설을 구분한다.

## 평가 연결

[B4-2-E01](../evaluation/EVALUATION_GUIDE.md#b4-2-e01) · [B4-2-E02](../evaluation/EVALUATION_GUIDE.md#b4-2-e02) · [B4-2-E03](../evaluation/EVALUATION_GUIDE.md#b4-2-e03) · [B4-2-E04](../evaluation/EVALUATION_GUIDE.md#b4-2-e04) · [B4-2-E05](../evaluation/EVALUATION_GUIDE.md#b4-2-e05) · [B4-2-E06](../evaluation/EVALUATION_GUIDE.md#b4-2-e06) · [B4-2-E08](../evaluation/EVALUATION_GUIDE.md#b4-2-e08) · [B4-2-E09](../evaluation/EVALUATION_GUIDE.md#b4-2-e09) · [B4-2-E10](../evaluation/EVALUATION_GUIDE.md#b4-2-e10) · [B4-2-E11](../evaluation/EVALUATION_GUIDE.md#b4-2-e11) · [B4-2-E18](../evaluation/EVALUATION_GUIDE.md#b4-2-e18) · [B4-2-E20](../evaluation/EVALUATION_GUIDE.md#b4-2-e20)

기초·준비 연결이며 원래 문항별 구현/검증 장은 유지한다. 필요한 근거: 실제 환경, 커밋, 도구 목록, ZIP 확인, 안전/복구 계획. [추적표](../evaluation/traceability.md). 답변은 DRAFTED이며 실행 근거는 NOT_VERIFIED이다.

## 이해 확인

### 문제 1. 왜 4-1과 같은 포트를 확인하는가?

<details><summary>정답 확인</summary>

두 앱이 동일 주소/포트에서 동시에 리슨하려 하면 충돌할 수 있기 때문이다.

</details>

### 문제 2. RSS와 시스템 전체 메모리 사용률의 차이는?

<details><summary>정답 확인</summary>

RSS는 대상 프로세스 상주 메모리 크기, 전체 사용률은 시스템 전체 지표다.

</details>

### 문제 3. 앱 한도와 VM 한도는 같은가?

<details><summary>정답 확인</summary>

아니다. 앱 보호 정책과 호스트 보호 자원 제한을 구분한다.

</details>

### 문제 4. 제공 바이너리의 원인은 어떻게 조사하는가?

<details><summary>정답 확인</summary>

외부 관측과 로그를 근거로 추론하고 디컴파일·역공학은 하지 않는다.

</details>

## 다음 장

제3장. 장애 재현 앱 실행 환경 구축. 실제 환경 점검 및 복구 조건을 확인한 후 진행한다.
