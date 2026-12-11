# 제2장. 개발환경 준비 및 미션 4-1 연계

> 미션 B4-2 — 컴퓨터가 갑자기 느려지거나 멈췄을 때 원인 찾아 고치기  
> 대상: 리눅스 입문자 | 권장 학습 시간: 60~90분(다운로드 시간 제외)

[전체 목차](../MISSION-TOC.md) · [이전 장: 제1장 미션 이해](chapter-01.md)

이 장에서는 장애를 안전하게 재현할 별도의 Ubuntu 환경을 준비합니다. 미션 4-1에서 만든 관제 시스템의 구조와 스크립트는 활용하되, 기존 시스템은 그대로 보존합니다. 장애 재현용 앱 설치와 실제 실행은 제3장부터 진행합니다.

**시작하기 전에 꼭 읽으세요.**

- Mac 터미널과 Ubuntu 터미널을 구분합니다. 코드 블록 위에 지정한 실행 위치를 확인하고 복사·붙여넣기 합니다.
- 기존 MCP, 터널, Codex 및 미션 4-1 운영 머신에서는 설치·삭제·서비스 중지·방화벽 변경을 하지 않습니다.
- 패키지 설치에 관리자 권한이 필요하면 비대화형 sudo 옵션(-n)을 사용합니다. 권한이 없으면 중단하고 관리자에게 요청합니다. 암호 입력을 강제하거나 권한 정책을 변경하지 않습니다.
- 새 실습 머신의 이름은 이 교재에서 `codyssey-linux-b42`로 통일합니다. 이미 같은 이름의 머신이 있으면 재생성하지 말고 실습 전용인지 먼저 확인합니다.
- 명령어는 Bash 기준입니다. 출력 예시는 이해를 위한 예이며 실제 컴퓨터의 출력과 다를 수 있습니다.

## 2.1 iMac 및 OrbStack Ubuntu 환경 확인

### 개념 이해

iMac은 실제 컴퓨터(호스트, Host)이고, OrbStack은 그 안에서 Linux 실행 환경을 제공하는 도구입니다. Ubuntu는 그 환경에서 사용하는 Linux 운영체제(OS)입니다.

| 구성 | 역할 |
| --- | --- |
| iMac / macOS | 사용자 화면, 터미널, 물리적인 CPU·메모리 제공 |
| OrbStack | 여러 Linux 머신을 관리하고 실행 |
| 미션 4-1 Ubuntu | 기존 관제 실습 및 기록 보존 |
| 미션 4-2 Ubuntu | 별도로 장애를 재현하고 분석하는 실습 환경 |
| GitHub | 소스코드 및 실습 문서의 버전 관리 |

### 실습 1. Mac 상태 확인

**실행 위치: macOS 터미널.** Spotlight에서 터미널(Terminal)을 검색해 실행합니다.

```bash
sw_vers
uname -s
uname -m
sysctl -n hw.memsize
df -h "$HOME"
```

| 명령어 | 상세 설명 |
| --- | --- |
| `sw_vers` | macOS 이름 및 버전을 표시합니다. |
| `uname -s` | 커널 이름을 표시합니다. Mac에서는 Darwin이 나옵니다. |
| `uname -m` | CPU 아키텍처를 표시합니다. Intel Mac은 x86_64, Apple Silicon은 보통 arm64입니다. |
| `sysctl -n hw.memsize` | Mac의 물리 메모리를 바이트 단위로 표시합니다. |
| `df -h "$HOME"` | 홈 폴더가 있는 파일시스템의 전체·사용·남은 용량을 읽기 쉬운 단위로 표시합니다. |

예를 들어 x86_64가 출력되면 Intel용 바이너리를 사용할 가능성이 높습니다. 다만 제3장에서 실제로 선택할 파일은 Ubuntu 내부의 uname -m 결과를 기준으로 결정합니다.

### 실습 2. OrbStack 확인

**실행 위치: macOS 터미널.**

```bash
command -v orb
orb version
orb list
```

- command -v는 명령어 실행 위치를 찾습니다.
- orb version은 설치된 OrbStack의 버전을 표시합니다.
- orb list는 생성된 Linux 머신 목록을 표시합니다.

OrbStack이 없다면 [공식 설치 페이지](https://orbstack.dev/download)에서 지원되는 macOS용 설치 파일을 받아 앱을 실행합니다. 현재 운영 중인 OrbStack이 있다면 재설치·업데이트·재시작하지 않습니다. orb 명령어만 없으면 앱의 명령줄 도구 등록 상태를 확인하고 새 터미널에서 재확인합니다.

## 2.2 격리된 실습 환경 준비

### 왜 별도 머신을 사용하나요?

메모리 누수와 CPU 급증을 실험하면 다른 서비스의 성능에도 영향을 줄 수 있습니다. 미션 4-2용 머신을 분리하면 파일과 프로세스의 충돌을 줄일 수 있습니다. 다만 OrbStack 머신은 호스트 자원을 공유하며 강한 보안 격리를 보장하는 별도 물리 서버가 아닙니다. 호스트의 공유 폴더를 변경하지 말고 자원 한도를 지정하며, 실제 운영 서버에서 실험하지 마세요.

```mermaid
flowchart TD
    H["iMac / macOS"] --> O["OrbStack"]
    O --> A["기존 B4-1: codyssey-linux-lab"]
    O --> B["신규 B4-2: codyssey-linux-b42"]
    O --> C["기존 운영 머신: 변경 금지"]
    A --> D["관제 코드 및 설정 참고"]
    D --> B
    B --> E["장애 재현용 별도 앱과 로그"]
```

### 실습 3. 전용 Ubuntu 생성

**실행 위치: macOS 터미널.**

```bash
orb list
orb create --help
```

먼저 목록에 codyssey-linux-b42가 없는지 확인합니다. 이미 있다면 아래 생성 명령을 건너뜁니다. 사용 가능한 디스크와 메모리가 충분한 경우에만 다음 명령을 실행합니다.

```bash
orb create --memory 4G --cpus 2 --disk 20G ubuntu:noble codyssey-linux-b42
```

| 옵션 | 상세 설명 |
| --- | --- |
| `orb create` | 새 Linux 머신을 생성합니다. |
| `--memory 4G` | 머신의 메모리 상한을 4GiB 수준으로 설정합니다. |
| `--cpus 2` | CPU 자원 한도를 2개로 지정합니다. |
| `--disk 20G` | 머신에 사용할 디스크 한도를 지정합니다. |
| `ubuntu:noble` | Ubuntu 24.04 LTS(Noble Numbat)를 선택합니다. |
| `codyssey-linux-b42` | 새 실습 머신을 구분하기 위한 이름입니다. |

4GiB, CPU 2개, 디스크 20GiB는 이 교재의 권장 초기값이며 공식 미션의 필수 수치는 아닙니다. 호스트에 여유가 없으면 먼저 다른 작업과 자원 계획을 확인합니다. 생성 중 오류가 나면 기존 머신을 삭제하지 말고 orb create --help와 공식 문서를 확인합니다.

공식 문서: [OrbStack Linux 머신 및 자원 한도](https://docs.orbstack.dev/machines/) · [Ubuntu 버전 선택](https://docs.orbstack.dev/machines/distros)

### 실습 4. 새 Ubuntu 접속 및 작업 폴더 생성

**실행 위치: macOS 터미널.**

```bash
orb list
orb -m codyssey-linux-b42
```

-m은 접속할 머신을 명시합니다. 이후 명령은 새 Ubuntu 터미널에서 실행합니다. 원래 Mac 터미널로 돌아갈 때는 exit를 입력합니다.

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
hostname
whoami
id -u
uname -s
uname -m
cat /etc/os-release
free -h
df -h "$HOME"
```

정상 확인 기준: hostname은 codyssey-linux-b42, uname -s는 Linux, OS 정보는 Ubuntu 24.04 계열, id -u는 0이 아닌 일반 사용자 번호입니다.

다음 블록은 이름과 운영체제를 검사한 후 실습 폴더만 생성합니다.

```bash
if [ "$(uname -s)" = Linux ] &&
   [ "$(hostname)" = codyssey-linux-b42 ] &&
   [ "$(id -u)" -ne 0 ]; then
  mkdir -p "$HOME/workspaces" "$HOME/mission-inputs/b4-2" \
    "$HOME/b4-2-lab/evidence" "$HOME/b4-2-lab/tools" \
    "$HOME/b4-2-lab/reference" "$HOME/b4-2-lab/backups"
  ls -ld "$HOME/b4-2-lab" "$HOME/mission-inputs/b4-2"
else
  printf '중단: B4-2 전용 Ubuntu 일반 사용자 터미널인지 확인하세요.\n'
fi
```

| 문법 | 설명 |
| --- | --- |
| `$(...)` | 명령어 실행 결과를 문자열로 가져옵니다. |
| `[ ... ]` | 조건을 비교합니다. |
| `&&` | 앞뒤 조건이 모두 참이어야 다음 조건을 검사합니다. |
| `-ne 0` | 숫자가 0이 아님을 확인합니다. |
| `mkdir -p` | 필요한 상위 폴더까지 생성합니다. 이미 있는 폴더는 삭제하지 않습니다. |
| 줄 끝의 역슬래시 | 긴 명령을 여러 줄로 나누어 입력할 때 다음 줄로 이어 줍니다. |
| `ls -ld` | 폴더 자체의 권한과 소유자를 확인합니다. |

목표 폴더 구성:

```text
~/
├── workspaces/                 GitHub 저장소
├── mission-inputs/b4-2/        교육기관 제공 압축 파일(제3장)
└── b4-2-lab/
    ├── tools/                  B4-2용 진단 스크립트
    ├── reference/              B4-1 참고 자료
    ├── evidence/               실습 증거 기록
    └── backups/                실습 설정 백업
```

## 2.3 미션 4-1 사용자·권한·방화벽 설정 확인

### 기존 설정의 의미

미션 4-1에서 사용한 계정과 그룹은 역할에 따라 접근을 제어하기 위한 설계입니다.

| 항목 | 기존 B4-1 기준 |
| --- | --- |
| agent-admin | 운영 및 앱 실행 계정 |
| agent-dev | 개발자 계정 |
| agent-test | 테스트 계정 |
| agent-common | 세 계정의 공통 그룹 |
| agent-core | 관리자·개발자 핵심 그룹 |
| /home/agent-admin/agent-app | B4-1 앱 기준 경로 |
| /var/log/agent-app | B4-1 실행 로그 경로 |
| SSH 20022 | 원격 접속 포트 |
| TCP 15034 | 앱 수신 포트 |

이 목록은 기존 B4-1 설계입니다. B4-2 원본 미션은 root가 아닌 일반 사용자, 필수 환경변수, 적절한 파일 권한 등을 요구하지만 동일한 사용자 이름이나 SSH 포트의 재구축을 요구하지는 않습니다. 새 머신에서는 현재 일반 사용자를 활용하고 B4-1의 계정·방화벽을 복제하거나 완화하지 않습니다.

### 실습 5. 기존 B4-1 상태 조회(기존 환경이 있는 경우만)

**실행 위치: macOS 터미널.** orb list에서 기존 미션 4-1 머신 이름을 확인하세요. 아래는 미션 4-1 교재의 codyssey-linux-lab을 사용한 예입니다. 목록에 없으면 건너뜁니다.

```bash
orb -m codyssey-linux-lab hostname
orb -m codyssey-linux-lab getent passwd agent-admin agent-dev agent-test
orb -m codyssey-linux-lab getent group agent-common agent-core
orb -m codyssey-linux-lab ls -ld /home/agent-admin/agent-app /var/log/agent-app
orb -m codyssey-linux-lab ss -ltn
```

조회 권한이 없어 일부 경로가 표시되지 않아도 기존 권한을 변경하지 않습니다. 필요하면 승인받은 계정으로 읽기만 수행합니다.

방화벽은 다음 명령으로 현재 상태만 확인합니다. 암호 요청 없이 조회가 허용된 경우에만 실행됩니다.

```bash
orb -m codyssey-linux-lab sudo -n ufw status
```

| 명령어 | 설명 |
| --- | --- |
| `getent passwd` | 사용자 계정 정보 조회 |
| `getent group` | 그룹과 가입자 정보 조회 |
| `ls -ld` | 경로의 접근 권한과 소유자 조회 |
| `ss -ltn` | TCP 수신 대기 포트 조회 |
| `sudo -n ufw status` | 기존 권한으로 방화벽 상태만 조회. 권한이 없으면 실패하며 암호를 묻지 않음 |

B4-1 환경이 없거나 조회할 수 없으면 [B4-1 저장소](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor)의 제3~7장 문서를 참고합니다. B4-1 운영을 새로 시작하는 것은 이 장의 필수 조건이 아닙니다.

### 실습 6. B4-2의 일반 사용자 및 권한 확인

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
hostname
id
ls -ld "$HOME" "$HOME/b4-2-lab" "$HOME/b4-2-lab/evidence"
if [ -w "$HOME/b4-2-lab/evidence" ]; then
  printf '증거 저장 폴더 쓰기 가능\n'
else
  printf '증거 저장 폴더 쓰기 불가: 소유자와 권한 확인 필요\n'
fi
```

id는 사용자 번호(uid), 기본 그룹 번호(gid), 소속 그룹을 표시합니다. -w는 현재 사용자가 해당 경로에 쓸 수 있는지 검사합니다. root로 접속했거나 쓰기 권한이 없다면 무조건 chmod 777 또는 sudo를 사용하지 말고 현재 사용자와 폴더 소유자를 확인합니다.

네트워크 보안은 OrbStack의 호스트 접근 및 공유 설정까지 포함하여 확인해야 합니다. 새 앱을 실행하기 전에는 공개 포트 전달이나 외부 접속 허용을 추가하지 않습니다.

## 2.4 기존 `monitor.sh` 및 관제 로그 활용

### B4-1 스크립트를 그대로 실행하면 안 되는 이유

실제 B4-1 저장소의 [scripts/monitor.sh](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor/blob/main/scripts/monitor.sh)를 기준으로 확인한 차이는 다음과 같습니다.

| 항목 | B4-1 기존 스크립트 | B4-2에 필요한 방식 |
| --- | --- | --- |
| 머신 | codyssey-linux-lab 고정 | codyssey-linux-b42 |
| 사용자 | agent-admin 고정 | 실습용 일반 사용자 |
| 실행 파일 | agent-app-linux-x86 또는 agent-app-linux-arm64 | 제공된 agent-leak-app 계열 |
| 프로세스 선택 | 기존 앱 실행 경로와 포트 소유 PID 검증 | 새 장애 재현 앱의 실제 PID 확인 |
| CPU·메모리 | /proc/stat, /proc/meminfo 기반 시스템 전체 지표 | 대상 PID별 CPU와 RSS 추가 관찰 |
| 출력 | 제7장 구현 기준 콘솔 출력, 파일 누적은 제8장 범위 | 새로운 증거 파일에 수집 |

즉, 기존 스크립트는 좋은 참고 자료이지만 B4-2 머신에서는 실행 조건이 다릅니다. 기존 파일을 덮어쓰거나 실행 제한을 제거하지 않습니다. 제2.6절에서 B4-1 참고 저장소를 내려받고 코드를 읽습니다.

### 실습 7. 대상 PID 관제용 스크립트 준비

B4-1의 관제 원리를 활용하여 B4-2용 간단한 관찰 스크립트를 별도로 만듭니다. 이 스크립트는 지정한 PID 한 개의 상태를 한 번 출력합니다. 앱을 시작·종료하거나 시스템 설정을 변경하지 않습니다.

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
(
  [ "$(uname -s)" = Linux ] &&
  [ "$(hostname)" = codyssey-linux-b42 ] &&
  [ "$(id -u)" -ne 0 ] || {
    printf '중단: B4-2 전용 Ubuntu 일반 사용자만 실행하세요.\n'
    exit 1
  }

  cd "$HOME/b4-2-lab/tools" || exit 1
  if [ -e monitor.sh ] || [ -L monitor.sh ]; then
    printf '기존 monitor.sh 보존: 새로 작성하지 않습니다.\n'
    exit 1
  fi

  umask 077
  set -o noclobber
  cat > monitor.sh <<'MONITOR'
#!/usr/bin/env bash
set -u

if [[ $# -ne 1 || ! "$1" =~ ^[1-9][0-9]*$ ]]; then
  printf '사용법: bash monitor.sh PID\n' >&2
  exit 2
fi

pid=$1
sample=$(LC_ALL=C ps -p "$pid" -o pid=,stat=,pcpu=,pmem=,rss=,comm=) || {
  printf '[ERROR] PID %s를 조회할 수 없습니다. 종료 여부를 확인하세요.\n' "$pid" >&2
  exit 1
}
if [[ -z "$sample" ]]; then
  printf '[ERROR] PID %s 없음\n' "$pid" >&2
  exit 1
fi

printf 'TIME | PID STAT CPU_LIFETIME_PCT MEM_PCT RSS_KiB COMMAND\n'
printf '%s | %s\n' "$(date -Is)" "$sample"
MONITOR

  bash -n monitor.sh && chmod 700 monitor.sh
)
```

| 문법 및 명령 | 상세 설명 |
| --- | --- |
| `( ... )` | 별도 하위 셸에서 실행하여 cd, umask 등의 설정이 현재 셸에 남지 않게 합니다. |
| `cd ... \|\| exit 1` | 폴더 이동에 실패하면 해당 작업을 중단합니다. |
| `-e`, `-L` | 기존 파일 또는 심볼릭 링크가 있는지 확인합니다. |
| `umask 077` | 새로 만드는 파일의 다른 사용자 접근 권한을 제한합니다. |
| `set -o noclobber` | 일반 출력 리디렉션으로 기존 파일을 덮어쓰는 것을 방지합니다. |
| `cat > monitor.sh <<'MONITOR'` | MONITOR라는 종료 표시까지의 여러 줄을 파일에 기록합니다. 작은따옴표는 작성 중 변수의 값을 미리 바꾸지 않게 합니다. |
| `#!/usr/bin/env bash` | 이 파일은 Bash 스크립트임을 표시합니다. |
| `set -u` | 정의되지 않은 변수를 사용하면 오류를 발생시킵니다. |
| `$#`, `$1` | 전달된 인수의 개수와 첫 번째 인수입니다. |
| `=~ ^[1-9][0-9]*$` | 입력 PID가 양의 정수인지 검사하는 정규식입니다. |
| `LC_ALL=C` | 명령 출력의 지역화 차이를 줄이기 위한 환경 설정입니다. |
| `ps -p ... -o ...` | 지정한 PID의 상태, CPU 비율, 메모리 비율, RSS, 명령 이름을 읽습니다. 각 열의 =는 기본 열 제목을 숨깁니다. |
| `bash -n monitor.sh` | 스크립트를 실행하지 않고 Bash 문법만 검사합니다. |
| `chmod 700 monitor.sh` | 파일 소유자에게만 읽기·쓰기·실행 권한을 줍니다. |

이미 파일이 존재하면 위 생성 블록이 중단됩니다. 기존 파일을 먼저 읽어 확인하세요. 미션 4-1 저장소의 monitor.sh를 수정하는 명령은 아닙니다.

### 실습 8. 정상 대기 프로세스로 관제 시험

아래는 실제 장애가 아닌 짧은 sleep 프로세스를 측정하는 연습입니다. 위에서 만든 스크립트 내용을 확인한 후 실행합니다.

```bash
(
  [ "$(hostname)" = codyssey-linux-b42 ] || exit 1
  [ "$(id -u)" -ne 0 ] || exit 1
  bash -n "$HOME/b4-2-lab/tools/monitor.sh" || exit 1

  sleep 12 &
  demo_pid=$!
  for sample_no in 1 2 3; do
    bash "$HOME/b4-2-lab/tools/monitor.sh" "$demo_pid" || break
    sleep 1
  done
  wait "$demo_pid"
)
```

출력 예시:

```text
TIME | PID STAT CPU_LIFETIME_PCT MEM_PCT RSS_KiB COMMAND
2026-12-12T10:00:00+09:00 | 3456 S 0.0 0.0 1536 sleep
```

sleep 12 &는 12초 동안 실행되는 대기 프로세스를 시작합니다. $!는 그 PID를 가져오며, for 반복문으로 3회 관찰합니다. wait는 해당 프로세스가 자연 종료될 때까지 기다립니다.

**주의:** CPU_LIFETIME_PCT는 ps가 제공하는 프로세스 수명 기준 CPU 비율입니다. 순간 CPU 사용률이 아니므로 CPU 급증을 분석할 때는 제4·6장에서 top의 반복 측정 등을 함께 활용합니다. RSS_KiB는 물리 메모리에 상주하는 크기입니다. PID는 재사용될 수 있으므로 실제 장애 측정 시에는 앱 실행 직후 확보한 PID와 명령 이름, 시작 시각을 함께 확인해야 합니다.

### 기존 관제 로그 확인

B4-1 로그는 기존 환경에서 권한이 허용되는 경우에만 조회합니다. Mac 터미널에서 실행합니다.

```bash
orb -m codyssey-linux-lab ls -ld /var/log/agent-app
orb -m codyssey-linux-lab find /var/log/agent-app -maxdepth 1 -type f -name 'monitor*.log' -print
```

find는 조건에 맞는 파일을 찾습니다. -maxdepth 1은 바로 아래까지만, -type f는 일반 파일만, -name은 이름 조건을 지정합니다. B4-1 로그 누적 단계가 아직 완료되지 않았거나 다른 위치를 사용하면 결과가 없을 수 있습니다. 기존 로그를 삭제하거나 가상의 장애 데이터를 기록하지 않습니다. 실제 앱을 실행한 뒤 B4-2 측정 자료를 별도 evidence 폴더에 저장합니다.

## 2.5 필수 리눅스 진단 도구 준비

### 실습 9. 필요한 패키지 확인 및 누락분만 설치

**실행 위치: B4-2 Ubuntu 터미널.** 패키지(Package)는 프로그램과 관련 파일을 설치하기 쉽게 묶은 것입니다. APT(Advanced Package Tool)는 Ubuntu의 패키지 관리 도구입니다.

| 패키지 | 포함하는 주요 도구와 용도 |
| --- | --- |
| procps | ps, top, free, uptime: 프로세스·메모리·CPU |
| psmisc | pstree, fuser: 프로세스 관계와 자원 사용 |
| htop | 대화형 프로세스 관찰 |
| iproute2 | ss, ip: 포트·네트워크 조회 |
| git | 소스코드 버전 관리 |
| unzip, file | 제공 ZIP 확인 및 파일 형식 확인 |
| acl | getfacl: 접근 제어 목록 확인 |
| ca-certificates | HTTPS 인증서 검증 |
| python3 | 제공 Python 기반 실행 환경 참고 |
| coreutils | date, df, stat, sha256sum 등 기본 명령 |

다음 블록은 설치할 머신과 일반 사용자를 검사합니다. 이미 설치된 패키지는 제외하고, 관리자 권한을 암호 없이 사용할 수 있을 때만 누락된 패키지를 설치합니다. 전체 시스템 업그레이드는 실행하지 않습니다.

```bash
(
  [ "$(uname -s)" = Linux ] &&
  [ "$(hostname)" = codyssey-linux-b42 ] &&
  [ "$(id -u)" -ne 0 ] || {
    printf '중단: 전용 실습 머신을 확인하세요.\n'
    exit 1
  }
  . /etc/os-release
  [ "$ID" = ubuntu ] || {
    printf '중단: Ubuntu가 아닙니다.\n'
    exit 1
  }

  missing=()
  for pkg in procps psmisc htop iproute2 git unzip file acl ca-certificates python3 coreutils; do
    status=$(dpkg-query -W -f='${Status}' "$pkg" 2>/dev/null || true)
    if [ "$status" = 'install ok installed' ]; then
      printf '[설치됨] %s\n' "$pkg"
    else
      printf '[미설치] %s\n' "$pkg"
      missing+=("$pkg")
    fi
  done

  if [ "${#missing[@]}" -eq 0 ]; then
    printf '필수 패키지가 모두 설치되어 있습니다.\n'
    exit 0
  fi

  sudo -n true 2>/dev/null || {
    printf '중단: 비대화형 관리자 권한이 없습니다. 관리자에게 설치를 요청하세요.\n'
    exit 1
  }

  sudo -n apt-get update &&
    sudo -n env DEBIAN_FRONTEND=noninteractive apt-get install -y "${missing[@]}"
)
```

| 명령어 및 옵션 | 상세 설명 |
| --- | --- |
| `. /etc/os-release` | Ubuntu가 제공한 운영체제 정보 파일을 현재 하위 셸에서 읽어 ID 변수를 확인합니다. |
| `missing=()` | 누락 패키지 이름을 보관할 빈 Bash 배열을 만듭니다. |
| `dpkg-query -W -f='${Status}'` | 패키지 설치 상태만 지정한 형식으로 조회합니다. |
| `2>/dev/null` | 패키지가 없을 때 나오는 오류 출력을 숨깁니다. |
| `missing+=("$pkg")` | 미설치 패키지 이름을 배열에 추가합니다. |
| `${#missing[@]}` | 배열에 들어 있는 이름의 개수입니다. |
| `sudo -n true` | 암호 입력 없이 관리자 명령이 허용되는지 확인합니다. |
| `apt-get update` | 설치 가능한 패키지 목록을 갱신합니다. 전체 패키지를 업그레이드하는 명령이 아닙니다. |
| `DEBIAN_FRONTEND=noninteractive` | 패키지 설정 시 대화형 질문을 줄입니다. |
| `apt-get install -y "${missing[@]}"` | 누락된 패키지와 필요한 의존 패키지를 설치합니다. -y는 일반 설치 확인에 자동 응답합니다. |

설치는 새 전용 머신에서만 실행합니다. apt가 다른 프로세스에서 사용 중이라는 잠금 오류가 나면 해당 프로세스를 강제 종료하거나 잠금 파일을 삭제하지 않습니다. 권한·네트워크·패키지 설치 상태를 확인한 뒤 다시 시도합니다.

### 실습 10. 설치 결과 확인

```bash
for tool in ps top htop pstree free uptime ss ip git unzip file getfacl python3 sha256sum; do
  if command -v "$tool" >/dev/null 2>&1; then
    printf '[OK] %s\n' "$tool"
  else
    printf '[확인 필요] %s\n' "$tool"
  fi
done
git --version
python3 --version
```

모든 도구가 OK인지 확인합니다. Python 기반 제공 바이너리가 실제로 실행되는지는 제3장에서 파일 형식과 실행 로그를 통해 별도 확인합니다.

## 2.6 GitHub 저장소 연결

### 실습 11. B4-2 저장소 복제

Git은 파일의 변경 이력을 관리하는 프로그램입니다. GitHub는 Git 저장소를 온라인에 보관하는 서비스입니다. clone(복제)은 원격 저장소를 내 컴퓨터에 내려받는 명령입니다.

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
(
  [ "$(hostname)" = codyssey-linux-b42 ] &&
  [ "$(id -u)" -ne 0 ] || exit 1
  cd "$HOME/workspaces" || exit 1
  repo=codyssey-ai-team-tools-linux-diagnostics
  url=https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics.git

  if [ -d "$repo/.git" ]; then
    printf '기존 저장소 보존: 복제하지 않습니다.\n'
  elif [ -e "$repo" ] || [ -L "$repo" ]; then
    printf '중단: 같은 이름의 폴더가 이미 존재합니다.\n'
    exit 1
  else
    GIT_TERMINAL_PROMPT=0 git clone "$url" "$repo" || exit 1
  fi

  cd "$repo" || exit 1
  git remote -v
  git status --short --branch
  git log -1 --oneline
  ls -l MISSION-TOC.md docs/chapter-01.md
)
```

| 명령어 | 설명 |
| --- | --- |
| `git clone URL 폴더명` | 원격 저장소를 지정한 폴더로 복제합니다. |
| `GIT_TERMINAL_PROMPT=0` | 터미널에서 Git이 사용자 이름이나 암호를 요청하지 않게 합니다. |
| `git remote -v` | 연결된 원격 저장소 주소를 확인합니다. |
| `git status --short --branch` | 현재 브랜치와 변경된 파일을 간략히 보여 줍니다. |
| `git log -1 --oneline` | 최근 커밋 1개의 ID와 메시지를 표시합니다. |

origin의 주소가 정확한 B4-2 저장소인지 확인합니다. 기존 저장소에 변경 사항이 있거나 원격 주소가 다르면 자동 pull, reset, force push를 하지 않습니다. 기존 복제본이 이전 커밋이라면 git status로 변경 사항을 먼저 확인하고 별도로 동기화합니다.

비공개 저장소라서 인증 오류가 발생하면 사용자에게 허용된 GitHub 인증 방식으로 접근 권한을 준비해야 합니다. 이미 gh(GitHub CLI)가 설치되어 있다면 gh auth status로 상태를 확인합니다. 로그인 자체는 사용자 승인 및 GitHub 공식 인증 화면을 이용하고 토큰을 문서·명령 기록·URL에 넣지 않습니다.

### 실습 12. B4-1 관제 소스 가져오기

B4-1의 코드와 교재는 참고용으로 새 머신의 reference 폴더에 복제합니다. 기존 운영 머신을 수정하지 않습니다.

```bash
(
  [ "$(hostname)" = codyssey-linux-b42 ] &&
  [ "$(id -u)" -ne 0 ] || exit 1
  cd "$HOME/b4-2-lab/reference" || exit 1
  ref=codyssey-ai-team-tools-linux-monitor
  url=https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-monitor.git
  if [ -d "$ref/.git" ]; then
    printf '기존 참고 저장소를 유지합니다.\n'
  elif [ -e "$ref" ] || [ -L "$ref" ]; then
    printf '중단: 같은 이름의 참고 경로가 있습니다.\n'
    exit 1
  else
    GIT_TERMINAL_PROMPT=0 git clone "$url" "$ref" || exit 1
  fi
  cd "$ref" || exit 1
  git remote -v
  git log -1 --oneline
  if [ -f scripts/monitor.sh ]; then
    bash -n scripts/monitor.sh &&
      grep -nE 'AGENT_HOME=|AGENT_PORT=|hostname|agent-admin|cpu_percent|mem_percent' scripts/monitor.sh
  else
    printf '관제 스크립트가 없습니다. B4-1 제7장 진행 여부를 확인하세요.\n'
  fi
)
```

grep -nE는 지정한 여러 문자열을 확장 정규식으로 찾아 줄 번호와 함께 표시합니다. 이 실습은 원본 스크립트를 실행하지 않고 내용을 확인합니다. 향후 B4-1 코드가 변경되면 실제 내려받은 버전의 조건을 우선 확인하세요.

## 2.7 기존 설정 백업 및 포트 충돌 확인

### 실습 13. B4-2 준비 상태 백업

백업(Backup)은 문제가 생겼을 때 원래 자료를 확인하거나 복구하기 위해 복사본을 보관하는 작업입니다. 기존 운영 머신 전체를 복제하지 않고 현재 B4-2 준비 상태 및 직접 만든 스크립트만 보관합니다.

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
(
  [ "$(hostname)" = codyssey-linux-b42 ] &&
  [ "$(id -u)" -ne 0 ] || exit 1
  umask 077
  backup=$(mktemp -d "$HOME/b4-2-lab/backups/ch02.XXXXXX") || exit 1

  {
    printf '=== 시각 및 머신 ===\n'
    date -Is
    hostname
    uname -m
    cat /etc/os-release
    printf '\n=== 사용자 및 폴더 권한 ===\n'
    id
    ls -ld "$HOME/b4-2-lab" "$HOME/b4-2-lab/tools" "$HOME/b4-2-lab/evidence"
    printf '\n=== 패키지 상태 ===\n'
    dpkg-query -W procps psmisc htop iproute2 git unzip file acl ca-certificates python3 coreutils
    printf '\n=== TCP 수신 상태 ===\n'
    ss -ltn
  } > "$backup/environment.txt" 2>&1

  if [ -f "$HOME/b4-2-lab/tools/monitor.sh" ]; then
    cp -p "$HOME/b4-2-lab/tools/monitor.sh" "$backup/monitor.sh" || exit 1
    (cd "$backup" && sha256sum environment.txt monitor.sh > SHA256SUMS) || exit 1
  else
    (cd "$backup" && sha256sum environment.txt > SHA256SUMS) || exit 1
  fi

  (cd "$backup" && sha256sum -c SHA256SUMS) || exit 1
  printf '백업 저장 위치: %s\n' "$backup"
)
```

| 명령어 | 설명 |
| --- | --- |
| `mktemp -d ...XXXXXX` | 새 백업 폴더를 고유한 이름으로 생성합니다. |
| `> "$backup/environment.txt" 2>&1` | 상태 조회 결과와 오류 메시지를 기록합니다. |
| `cp -p` | 파일 내용을 복사하고 가능한 범위에서 권한·시간 정보를 보존합니다. |
| `sha256sum` | 파일의 SHA-256(내용을 구별하는 해시값)을 계산합니다. |
| `sha256sum -c SHA256SUMS` | 백업 파일이 기록된 해시값과 같은지 검사합니다. |

출력 예시:

```text
environment.txt: OK
monitor.sh: OK
백업 저장 위치: /home/사용자/b4-2-lab/backups/ch02.a1B2c3
```

이 백업은 파일 무결성을 확인하는 것입니다. 환경 설정이 모두 정상이라는 뜻은 아니므로 environment.txt를 열어 오류도 확인합니다. 실제 사용자 암호, secret.key, 토큰, 전체 환경변수, 비공개 설정은 백업 대상으로 포함하지 않습니다. 로그를 GitHub에 올리기 전에는 민감한 값과 내부 주소를 확인합니다.

### 실습 14. 포트 충돌 검사

포트(Port)는 컴퓨터에서 네트워크 프로그램을 구분하는 번호입니다. 두 프로그램이 동일한 네트워크 영역에서 같은 주소와 포트를 동시에 독점하여 수신 대기하면 충돌할 수 있습니다.

**실행 위치: B4-2 Ubuntu 터미널.**

```bash
(
  [ "$(hostname)" = codyssey-linux-b42 ] || exit 1
  command -v ss >/dev/null || {
    printf 'ss 명령어가 없습니다. 제2.5절을 확인하세요.\n'
    exit 1
  }

  listeners=$(ss -H -ltn 'sport = :15034') || exit 1
  if [ -n "$listeners" ]; then
    printf '중단: TCP 15034 수신 대기 소켓이 있습니다.\n%s\n' "$listeners"
    ss -ltnp 'sport = :15034'
    exit 1
  fi
  printf '현재 머신의 TCP 15034 수신 대기 소켓이 발견되지 않았습니다.\n'
)
```

| 옵션 | 상세 설명 |
| --- | --- |
| `ss -H` | 열 제목을 제외합니다. |
| `-ltn` | TCP 수신 대기 소켓을 숫자 주소 및 포트로 표시합니다. |
| `'sport = :15034'` | 로컬 포트 15034만 선택합니다. |
| `-n "$listeners"` | 조회 결과에 문자가 있는지 검사합니다. |
| `-p` | 권한이 허용되는 경우 소켓을 사용하는 프로세스 정보를 표시합니다. |

결과가 비어 있어도 앱이 실제로 바인딩에 성공할 것이라고 확정할 수 없습니다. 앱 실행 직전에 다시 확인합니다. 충돌이 발생하면 다른 프로그램을 강제 종료하거나 원본 미션의 고정 포트 번호를 임의 변경하지 않습니다.

**추가 확인: macOS 터미널.**

```bash
lsof -nP -iTCP:15034 -sTCP:LISTEN
```

lsof는 열린 파일 및 소켓을 조회합니다. -nP는 이름 변환 없이 주소·포트 숫자를 표시하고 -iTCP:15034는 TCP 포트 15034를 대상으로 하며 -sTCP:LISTEN은 수신 대기만 표시합니다. 아무 행이 없어도 권한이나 OrbStack 포트 전달 구조 때문에 모든 충돌을 배제할 수는 없습니다. OrbStack의 포트 전달 및 네트워크 설정도 확인합니다. 충돌한 호스트 포트를 강제로 해제하지 않습니다.

### 제2장 문제 해결

| 상황 | 대응 방법 |
| --- | --- |
| orb 명령어가 없음 | Mac 터미널인지 확인하고 공식 앱 및 CLI 등록 상태 점검 |
| 머신 이름이 다름 | orb list로 확인 후 지정한 전용 머신으로 접속 |
| 머신 이름이 이미 존재함 | 기존 머신을 확인하고 재생성·삭제하지 않음 |
| 디스크 또는 메모리 부족 | 호스트 여유 자원 확인, 승인된 범위에서 전용 머신 자원 설정 조정 |
| sudo: a password is required | 설치를 중단하고 관리자에게 요청. 암호 우회 또는 sudoers 변경 금지 |
| 패키지 목록 갱신 실패 | 네트워크·저장소 오류를 확인하고 기존 운영 환경은 변경하지 않음 |
| Git 인증 실패 | 올바른 저장소와 접근 권한 확인, 승인된 공식 인증 사용 |
| B4-1 스크립트가 B4-2에서 실패 | 정상적인 환경 제한일 수 있음. B4-2 전용 관제 스크립트를 사용 |
| 기존 monitor.log가 없음 | B4-1 로그 기록 단계 또는 실제 저장 경로 확인 |
| TCP 15034 충돌 | 소유 프로세스 및 네트워크 환경 조사, 임의 종료 금지 |
| 제공 앱 ZIP 파일이 없음 | 교육기관의 공식 미션 자료를 준비하고 제3장에서 진행 |

### 제2장 실습 마무리

- [ ] Mac과 Ubuntu 터미널을 구분하고 CPU 아키텍처를 확인했다.
- [ ] 전용 머신 codyssey-linux-b42를 확인하고 일반 사용자로 접속했다.
- [ ] 기존 B4-1의 사용자·권한·방화벽 설계를 이해했다.
- [ ] 기존 monitor.sh의 제한을 확인하고 B4-2용 관찰 스크립트를 준비했다.
- [ ] 필수 패키지를 확인하고 누락분을 전용 머신에 설치했다.
- [ ] B4-2 저장소 연결 및 B4-1 참고 소스 확인을 마쳤다.
- [ ] 준비 상태 백업 및 해시 확인을 완료했다.
- [ ] 포트 15034 충돌 여부를 확인했다.

위 목록은 따라하기 실습을 확인하는 용도이며 공식 평가항목이 아닙니다. B4-1 운영 환경을 조회할 수 없었다면 미확인으로 기록하고 기존 서비스에 영향을 주지 않습니다.

**다음 장:** 제3장. 장애 재현 애플리케이션 준비 — 교육기관 제공 agent-app-leak.zip 파일, CPU 구조에 맞는 실행 파일, 일반 사용자 실행 권한, 환경변수, 테스트 키 및 로그 폴더를 준비합니다.

[이전 장](chapter-01.md) · [전체 목차](../MISSION-TOC.md)

---

작성 기준: 미션 B4-2 확정 목차, 원본 요구사항, B4-1 저장소의 실제 관제 스크립트 및 OrbStack 공식 문서. 실습 머신 이름, 권장 자원 한도, PID 관찰 스크립트는 입문자용 보완 절차이며 공식 미션의 별도 평가 요건이 아닙니다.
