# B4-2 제3장 실습. 장애 재현 앱 실행 환경 구축

> 문서 작성 완료 · 실제 사용자 환경 실행 NOT_VERIFIED. 예상과 실제를 구분한다.

[교안](../chapters/03-diagnostic-app-environment.md) · [평가 안내](../evaluation/EVALUATION_GUIDE.md) · [추적표](../evaluation/traceability.md)

**목표:** 공식 환경 변수와 파일 경로를 정확히 설정한다. 실습용 키·로그 디렉터리 권한과 TCP 15034 바인딩 조건을 확인한다. 허용 범위의 자원 설정과 부트 성공/실패를 구분한다.

**준비:** 격리 Linux VM 및 제2장 복구 조건, 일반 계정. 예상 40~90분. 조건 미충족 시 설정·실행을 중단한다.

## 실습 3.1 — 전용 작업 경로 생성

**필수:** 제2장 안전 조건 충족, 격리 Linux 게스트, 일반 사용자, 호스트 자원 여유 및 VM 자원 상한 확인, 복구 콘솔, 외부 네트워크 차단/격리. 이 장은 최대 관측 시간을 정한 부트 시험이며 실제 자원 장애 실험은 뒤에서 수행한다.

실행 위치: 4-2 저장소 최상위 Bash. 아래는 같은 셸에서 순서대로 실행한다. 오류가 있으면 중단한다.

```bash
id -u
uname -m
git rev-parse HEAD
unzip -l agent-app-leak.zip
unzip -tq agent-app-leak.zip
ss -ltn 'sport = :15034'
```

id -u가 0이면 중단한다. ZIP에 절대경로, 상위 경로(..), 심볼릭 링크 등 의심스러운 항목이 없는지 목록과 zipinfo -l로 확인한다. 포트가 사용 중이면 별도 VM을 사용한다.

```bash
umask 077
archive="$PWD/agent-app-leak.zip"
export AGENT_HOME="$(mktemp -d)"
export AGENT_PORT=15034
export AGENT_UPLOAD_DIR="$AGENT_HOME/upload_files"
export AGENT_KEY_PATH="$AGENT_HOME/api_keys"
export AGENT_LOG_DIR="$AGENT_HOME/logs"
mkdir -p "$AGENT_UPLOAD_DIR" "$AGENT_KEY_PATH" "$AGENT_LOG_DIR" "$AGENT_HOME/bin"
unzip -q "$archive" -d "$AGENT_HOME/bin"
find "$AGENT_HOME/bin" -type f -print
```

umask 077은 새 파일/디렉터리의 기본 접근 권한을 제한한다. mktemp -d는 고유 작업 경로를 만든다. export는 자식 앱에 전달할 설정이다. 압축이 예상 목록과 일치할 때만 해제한다.

## 실습 3.2 — 키·권한·실행 파일 확인

```bash
printf '%s\n' 'agent_api_key_test' > "$AGENT_KEY_PATH/secret.key"
chmod 600 "$AGENT_KEY_PATH/secret.key"
stat -c '%a %U %n' "$AGENT_KEY_PATH/secret.key"
test -d "$AGENT_UPLOAD_DIR" && test -w "$AGENT_LOG_DIR" && echo 'paths ready'
find "$AGENT_HOME/bin" -type f -exec file {} \;
```

600은 소유자 읽기/쓰기만 허용한다. file은 형식을 확인할 뿐 바이너리를 디컴파일하지 않는다. 실제 목록에서 uname -m과 일치하는 실행 파일 하나를 선택하고 아래 경로를 입력한다.

```bash
read -r -p '실제 실행 파일 절대 경로: ' APP
test -f "$APP" && file "$APP"
```

APP이 본인이 만든 AGENT_HOME/bin 내부의 일반 파일인지 직접 확인하고 실행 권한을 부여한다. 다른 파일이나 링크를 선택하지 않는다.

```bash
chmod u+x "$APP"
```

## 실습 3.3 — 공식 설정값과 범위 확인

```bash
export MEMORY_LIMIT=256
export CPU_MAX_OCCUPY=80
export MULTI_THREAD_ENABLE=false
printf 'PORT=%s MEMORY_LIMIT=%s CPU_MAX_OCCUPY=%s MULTI_THREAD_ENABLE=%s\n' "$AGENT_PORT" "$MEMORY_LIMIT" "$CPU_MAX_OCCUPY" "$MULTI_THREAD_ENABLE"
test "$MEMORY_LIMIT" -ge 50 && test "$MEMORY_LIMIT" -le 512
test "$CPU_MAX_OCCUPY" -ge 10 && test "$CPU_MAX_OCCUPY" -le 100
```

위 값은 예시이며 실제 장애 유형을 보장하지 않는다. 범위 검사가 실패하거나 VM 자원 상한/관측 시간/안전 종료 방법을 확인하지 못하면 실행하지 않는다. 키 내용과 실제 민감정보는 로그에 출력하지 않는다.

## 실습 3.4 — 제한 시간 부트 관측 (조건부)

앱은 자원 장애를 유발할 수 있다. 전용 격리 VM에서만, 자원 제한과 콘솔 복구가 확인되었을 때 실행한다. 기본 관측 15초 예시는 학습용 상한이다. timeout은 보조 안전장치이며 VM 자원 제한을 대신하지 않는다.

```bash
timeout --signal=INT --kill-after=5s 15s "$APP" 2>&1 | tee "$AGENT_HOME/boot-normal.log"
rc=${PIPESTATUS[0]}
printf 'app_or_timeout_exit=%s\n' "$rc"
```

동시에 다른 VM 콘솔 터미널에서 ss -ltn 'sport = :15034'와 ps를 관측한다. tee는 화면과 파일에 출력을 기록하며 PIPESTATUS[0]은 timeout의 종료 상태를 읽는다. 124는 일반적으로 시간 제한 도달이며 앱 자체 장애 종료로 단정하지 않는다. 137 등은 강제 종료 가능성을 로그와 함께 해석한다. 관측 종료 후 소유한 앱의 프로세스가 남아 있지 않은지 확인한다. 남으면 미리 정한 안전 종료 절차를 수행하고 필요 시 전용 VM을 중지한다. 다음 시험은 정상 자원 상태 확인 후 진행한다.

실패 조건 시험: 공식 포트 조건을 위반한 별도 실행(환경 변수만 변경, 원래 셸 설정 유지)을 같은 격리 조건에서 짧게 확인한다.

```bash
timeout --signal=INT --kill-after=5s 10s env AGENT_PORT=15035 "$APP" 2>&1 | tee "$AGENT_HOME/boot-invalid-port.log"
rc=${PIPESTATUS[0]}
printf 'app_or_timeout_exit=%s\n' "$rc"
```

예상은 시작 점검 실패이며 실제 메시지와 상태는 관측 결과로 판단한다. 만약 잘못된 포트로 기동하면 FAIL로 기록하고 종료한다. 실패 실행을 실제 장애 3종 검증으로 계산하지 않는다.

| 자료 | 실제 상태 |
|---|---|
| 정상 환경 및 부트 로그 | 미실행 |
| 잘못된 포트 부트 로그 | 미실행 |
| 리슨 및 종료 관측 | 미확인 |
| 자원 복구 및 종료 확인 | 미확인 |

실습 후 증거를 필요한 범위에서 보존하고 임시 경로를 직접 확인하여 본인이 만든 실습 폴더만 정리한다. ZIP 원본·4-1 파일·운영 경로는 변경하지 않는다.

## 실습 완료 체크리스트

- [ ] 격리 및 복구 조건 확인
- [ ] 공식 설정과 실제 결과 대조
- [ ] 정상·실패 조건 및 로그 기록
- [ ] 관련 평가 질의를 사용자 직접 설명·재현

## 실제 수행 기록

| 항목 | 값 |
|---|---|
| 날짜·환경·Git 커밋 | 미기록 |
| 명령·실제 출력 | 미실행 |
| 예상 대비 및 실패/복구 | 미확인 |
| 사용자 직접 재현 | NOT_VERIFIED |

실제 증거 없이는 PASS로 표시하지 않는다.
