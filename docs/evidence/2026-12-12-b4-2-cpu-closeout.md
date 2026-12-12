# B4-2 실제 PID CPU 과점유 확인 요청

`MISSION-CLOSEOUT-20261212-04`, 2026-12-12 KST. **T04/R04/E03 검증 재개 상태는 `BLOCKED`**다. 앞선 80%·100% 시험의 과점유 판정은 각각 `FAIL`이다. 이번 종료 점검에서 새로 실행한 앱 시험은 0건이다. `R01`의 CPU 실측 요건은 `NOT_VERIFIED`이며 기존 Watchdog 종료와 설정 전후 비교 `E04` 증거는 유효하다. [80%·100% 실측 원문](2026-12-12-b4-2-cpu-retest.md)

## 제공 문서와 빌드

- 공식 미션 §4.1은 `CPU_MAX_OCCUPY`를 10~100% 정수로 정한다. §4.3은 대상 프로세스의 **실제 CPU 급등**, Watchdog 종료, 설정 전후 비교를 요구한다. §8.2는 보고서 예시다. 실제 부하를 유발하는 입력, 지표 산식 또는 Watchdog 내부 임계값은 해당 절에서 확인되지 않았다. §9에서 언급한 단위문제 PDF는 확보되지 않았다. [미션 원문](../mission.md#43-cpu-과점유-분석-및-리포팅) · [평가 원문](../evaluation/criteria.md)
- 연결된 Notion의 따라하기 제6장과 평가 자료 CPU 항목에는 초기값 설정, `top`·`ps` 관측, Watchdog·SIGTERM 및 변경 전후 비교가 적혀 있다. 두 자료에서 이 빌드에 적용할 입력이나 별도 실행 옵션, 버전별 재현 절차, 내부 부하와 PID CPU의 환산 방식은 확인되지 않았다. [따라하기 원자료](https://app.notion.com/p/4339bf5712b680c79000d8030832ddf1) · [평가 참고 자료](https://app.notion.com/p/4339bf5712b680bd8fd1eb476f8732f2)
- `agent-app-leak.zip` CRC 검사에서 오류 0건, Git blob `f358efd928d694b80f1260e971179f90c2d88f93`, SHA-256 `249c9c2841718cb29ef2ed680668f328f5ee253354090225347e130a2e456641`을 확인했다. x86 항목 `agent-leak-app-x86`의 SHA-256은 `7e0a19cfa80ece6b547a5008273661f0d4d71e526e96b51e0d0f341dd1bb3e40`, ELF GNU Build ID는 `d3d060968c2b8c41aa17bbc6e127f0d462c98025`다. 이전 시험이 기록한 SHA-256과 일치한다. 저장소 태그·제공 문서·보존 부트 로그에서 앱의 릴리스 버전은 확인되지 않았다. `file`의 ELF 헤더 버전은 앱 버전으로 사용하지 않았다.

## 기존 CPU 표본 재검산

리슨 PID 19에 대해 `/proc/<PID>/stat`의 `utime`과 `stime` 차이를 클럭 틱 주파수와 `/proc/uptime`의 경과 시간으로 나눈 뒤 100을 곱했다. 한 코어 분량을 100%로 표기하는 약 1초 구간값이다. 이 표본은 개별 자식 프로세스의 CPU를 합산하지 않는다. `top -H`는 대상의 스레드별 화면 갱신 간격을 측정한다. 여기서는 0.1초로 설정했고 최초 화면과 불완전한 화면을 제외했다. `Current Load`는 앱의 출력 값이므로 알고리즘이 확인되기 전에는 두 OS 구간값과 수치상 같다고 볼 수 없다. [PID CPU 필드](https://man7.org/linux/man-pages/man5/proc_pid_stat.5.html) · [top의 %CPU와 스레드 보기](https://man7.org/linux/man-pages/man1/top.1.html)

| 앱 설정 | Watchdog 직전 `Current Load` | PID 1초 최고 | 스레드 최고 | 해당 시험 cgroup의 제한 작동 증가 | 종료 |
|---|---:|---|---|---|---|
| 80% | 50.56% | 4.95%, 26개 표본 | 30.0%, 265개 중 2개 | 261주기 중 1회, 561 µs | 28초, SIGTERM, 코드 143 |
| 100% | 54.27% | 4.95%, 38개 표본 | 50.0%, 389개 중 2개 | 378주기 중 0회, 0 µs | 39초, SIGTERM, 코드 143 |

두 시험의 `cpu.max=100000 100000`은 앱과 관측 도구를 합한 시험 그룹에 CPU 1개 분량을 주는 상한이다. 100% 실행에서 해당 그룹의 제한 작동 카운터가 증가하지 않아 자체 할당량에 지속적으로 막혔다는 근거는 없다. 상위 그룹 제한이나 스케줄러 경합은 당시 별도로 계측하지 않았으므로 낮은 PID 수치에 영향을 주었는지는 미확인이다. 50.0% 표본 두 개는 짧은 점유를 보여 주지만, 초 단위 화면 시각만으로 앱의 내부 판정 구간과 일치하는지 확인할 수 없다. [Linux cgroup v2 CPU 제어 문서](https://docs.kernel.org/admin-guide/cgroup-v2.html#cpu-interface-files)

### 읽기 전용 확인 명령과 결과

| 확인 | 실행한 명령 | 결과 |
|---|---|---|
| ZIP과 실행 파일 식별 | `git hash-object agent-app-leak.zip`, `sha256sum agent-app-leak.zip`, `unzip -Z -1 agent-app-leak.zip`, `unzip -tq agent-app-leak.zip` | PASS. 기존 ZIP과 동일, 별도 버전·재현 문서 항목 없음 |
| x86 페이로드 식별 | `unzip -p agent-app-leak.zip agent-leak-app-x86 \| sha256sum`, `unzip -p agent-app-leak.zip agent-leak-app-x86 \| file -` | PASS. SHA-256 및 ELF Build ID 확인 |
| 이전 원시 로그 대조 | `python3 - /tmp/b4-2-final-prep-20261212.Zux6FM7J`에 보존 로그 검산 코드 전달 | PASS. 두 폴더의 `conditions.txt`, `console.log`, `pid-samples/cpu.log`, `top-threads.log`, `cpu.before`/`cpu.after`에서 위 표를 재산출 |
| 제공 앱 과점유 재시험 | 새 실행 명령 없음 | `BLOCKED`. 기존 두 시험과 구별되며 승인 상한 내에서 판정할 수 있는 공급자 조건 미확보 |

## 공급자에게 확인할 질문

외부 미전송 초안. 위 SHA-256과 ELF Build ID의 Linux x86_64 빌드를 기준으로 답변을 요청한다.

1. 이 빌드의 릴리스 버전은 무엇이며, **앱 자체가 실제 CPU를 점유하도록** 만드는 공식 실행 명령·입력·설정값·실행 순서·기대 소요 시간은 무엇인가? 동일한 CPU 1개·768 MiB·48 태스크·스왑 0 및 전용 네트워크 제한에서 재현 가능한가?
2. `CpuWorker Current Load`는 어디에서 얻고 어떻게 계산하는가? `CPU_MAX_OCCUPY`와 Watchdog 임계값의 관계, 비교 연산, 연속 초과 조건·관측 구간, 값의 분모와 단위가 무엇인가? 실제 PID CPU가 평가 대상이면 포트 리슨 PID와 부하를 소비하는 PID 또는 스레드 중 어느 쪽을 측정해야 하는가?
3. 이 빌드는 교육용 내부 부하 지표로만 Watchdog 동작을 보여 주는가, 실제 OS CPU 점유도 별도로 검증해야 하는가? 실제 점유 시험이 요구된다면 위 상한 아래에서 E03을 통과하는 측정 도구·간격·판정 수치와 종료 로그의 대응 기준을 알려 달라.

### 회신에 필요한 자료

- 빌드 버전과 동일 SHA-256에 대응하는 공식 단위문제 PDF 또는 실행 절차, 필요한 공급자 입력 및 명령과 설정의 정확한 값.
- `Current Load`·Watchdog의 측정 정의와 기대 CPU 기준. 예시는 리슨 PID/부하 담당 PID 또는 스레드, 시각이 맞는 PID별 실제 CPU 표본, 앱 임계치·SIGTERM·종료 코드, 해당 cgroup의 CPU 상한과 제한 카운터를 포함한다.

동일 바이너리에서 기존 두 시험과 다른 공급자 조건을 확인하고, 이전 격리·자원 상한·정리 절차에서 검증 가능하다는 근거가 확보되면 그때 별도 승인 범위에서 시험 횟수를 1회로 제한할 수 있다. 이번 작업에서는 해당 조건을 확보하지 못했다.
