# B4-2 제8장. 장애 분석 리포트 3건 작성

> 교안 V1.0 · 공식 원문 기반. 보고서 초안 3건 작성 · 실제 증거 미검증.

[제7장](07-deadlock-and-thread-wait.md) · [공식 미션](../mission.md) · [실습](../labs/08-three-incident-reports.md)

## 학습 목표

- 핵심 기술 및 공식 평가 요구를 설명한다.
- 실제 근거와 예시를 구분하고 재현 결과를 기록한다.
- 안전한 격리 실습 및 후속 검증을 준비한다.

## 8.1 GitHub Issue 형태의 Description/Evidence/Root Cause/Workaround

공식 원문의 세 보고서 양식은 Description(현상), Evidence & Logs(증거), Root Cause Analysis(원인 분석), Workaround & Verification(조치 및 검증)이다. OOM, CPU 과점유, 교착상태 각각 한 건을 작성한다. 제출은 원문에 따른 PDF 또는 GitHub 저장소 링크 형태로 준비한다. 이 장의 실습에는 보고서 초안 3건을 제공하되 실제 관측 결과가 없으므로 빈 근거를 완료로 표시하지 않는다.

## 8.2 OOM·CPU·Deadlock별 필수 증거 및 Before & After 표

| 장애 | 필수 관측 | 변경 변수 |
|---|---|---|
| OOM | 동일 PID의 RSS 변화, MemoryGuard 및 종료 로그 | MEMORY_LIMIT |
| CPU | 대상 CPU 급상승, Watchdog 및 종료 로그 | CPU_MAX_OCCUPY |
| Deadlock | PID 유지·자원 정체·마지막 로그·스레드 대기 관계 | MULTI_THREAD_ENABLE |

실행마다 시작/종료 시각, PID, 앱 파일 지문, Git 커밋, 환경과 단위, 명령, 원본 로그 경로를 기록한다. 한 변수만 바꾸고 같은 조건에서 전후 비교한다. 제한 시간 종료는 보호 종료가 아니다. 실제 캡처 또는 로그 발췌를 연결해야 하며 원문 예시 수치를 자신의 결과로 쓰지 않는다.

## 8.3 확인된 원인·가설·임시 조치·근본 개선 구분

관측 사실은 실제 자료로 확인된 상태, 가설은 아직 검증되지 않은 설명이다. 보호 종료가 확인되더라도 누수의 코드 위치를 확정할 수 없는 경우 가설로 표시한다. 환경 변수 조정은 임시 완화이고 메모리 수명 관리, 작업량 제한, 락 순서 통일은 코드 접근 가능 시의 개선 제안이다. 바이너리 역공학은 금지다. 장애 영향도가 어느 쪽이 더 큰지는 서비스 상황과 자원 위험에 따라 판단한다.

## 8.4 육하원칙과 협업 커뮤니케이션

누가(담당자/대상 계정), 언제(시간대 포함), 어디서(격리 환경), 무엇을(장애 현상), 어떻게(실행/측정/조치), 왜(증거 기반 원인과 가설)를 기록한다. 공동 검토 시에는 재현 가능 여부, 실제 근거 링크, 안전 조건 및 남은 검증을 명확히 전달한다. 개인 식별정보·비밀키는 가린다. 완료 기준은 세 보고서의 형식과 실제 증거가 모두 갖추어진 상태이지 문서 개수만이 아니다.

## 평가 연결

[B4-2-E07](../evaluation/EVALUATION_GUIDE.md#b4-2-e07) · [B4-2-E08](../evaluation/EVALUATION_GUIDE.md#b4-2-e08) · [B4-2-E15](../evaluation/EVALUATION_GUIDE.md#b4-2-e15) · [B4-2-E17](../evaluation/EVALUATION_GUIDE.md#b4-2-e17) · [B4-2-E19](../evaluation/EVALUATION_GUIDE.md#b4-2-e19) · [B4-2-E20](../evaluation/EVALUATION_GUIDE.md#b4-2-e20)

[추적표](../evaluation/traceability.md) 원문 유지. 실제 사용자 환경·평가 증거 NOT_VERIFIED.

## 이해 확인

1. 예상 로그는 증거인가? — 아니다.
2. 한도 상향은 근본 수정인가? — 아니다.
3. 세 문서 작성만으로 평가 완료인가? — 실제 증거와 재현이 필요하다.

## 다음 장

제9장. 선택 과제: 스케줄링 알고리즘 추론.
