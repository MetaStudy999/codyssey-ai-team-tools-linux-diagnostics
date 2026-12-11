# B4-2 진행 관리

- 기준: 2026-12-12 문서 표준화 V1.3.0. [미션](mission.md) · [평가](evaluation/criteria.md) · [추적표](evaluation/traceability.md) · [README](../README.md).
- 과거 11장 고정 조건 취소, 신규 10장 재설계. 공식 미션·평가 원문과 백업 유지. 제공 ZIP은 현재 [저장소 최상위](../agent-app-leak.zip)에 존재한다. 무결성 및 앱 실행 미검증. 기존 공식 미션 문서의 과거 미등록 문구는 변경하지 않았다.

| 단계 | 상태 | 근거 |
|---|---|---|
| 01 미션 원문 분석 | DONE | 제공 원문 확보 |
| 02 공식 평가항목 분석 | DONE | 20개 원문·ID 유지 |
| 03 평가 대응 사전 설계 | DONE | 답변·근거·재현·심화 초안 20개, 시험 미실시 |
| 04 학습 목차 검토 및 연결 | DONE | 현행 10장과 평가 ID 연결 |
| 05 장별 따라하기 교안 | COMPLETE | 현행 10장 중 제1~10장 작성 완료 (10/10); 기존 자료 유지 |
| 06 장별 실습 및 개발 | IN_PROGRESS | 실습 문서 10/10 작성 완료; 제10장 증거 파일 구조 시험 4/4 PASS; 실제 실습 및 보고서 NOT_VERIFIED |
| 07 실제 검증 및 근거 확보 | NOT_VERIFIED | 시험 0건 |
| 08 평가 대응 자료 최종 완성 | IN_PROGRESS | DRAFTED 20/20, 실제 증거·시연 미확인 |
| 09 발표 및 포트폴리오 제작 | TODO | 미작성 |
| 10 독립 모의 평가 및 최종 인수 | TODO | 사용자 수행 미실시 |

## 문서 표준화
초기 표준화 6종 반영 후 사용자 요청에 따라 AGENTS/README_TEMPLATE/README/mission-profile/progress 5종 갱신. 추적표·공식 원문·백업 유지. 이번 범위는 개발·배포·실습이 아님. 다음 작업은 승인된 장 또는 요청 범위만 수행한다.

## 이전 이력
[표준화 전 진행 기록](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics/blob/af882a3ccc2d0ffb45aa3d906498509eaa555092/docs/progress.md). [기존 자료](../backup/).

## 평가 우선 적용
[평가 현장 안내](evaluation/EVALUATION_GUIDE.md). DRAFTED 20/20, 실제 VERIFIED/REPRODUCED/REHEARSED/READY 각 0/20. 다음은 장별 교안·실습과 해당 평가 자료 보완이다.

## 현행 제1장 작성 기록

- [교안](chapters/01-mission-and-os-failures.md) · [실습](labs/01-mission-and-os-failures.md): 문서 작성 완료.
- 관련 기초 평가 ID: B4-2-E01, B4-2-E03, B4-2-E05, B4-2-E07, B4-2-E08, B4-2-E11, B4-2-E12, B4-2-E13, B4-2-E14, B4-2-E15, B4-2-E17, B4-2-E18. 기존 추적표 및 공식 원문 유지.
- 실제 명령 실행·미션 구현·시험 증거·학습자 숙달: NOT_VERIFIED. 다음: 제2장. 격리 환경과 선행 미션 준비.

## 현행 제2장 작성 기록

- [교안](chapters/02-isolation-and-prerequisites.md) · [실습](labs/02-isolation-and-prerequisites.md): 작성 완료.
- 관련 기초·준비 평가 ID: B4-2-E01, B4-2-E02, B4-2-E03, B4-2-E04, B4-2-E05, B4-2-E06, B4-2-E08, B4-2-E09, B4-2-E10, B4-2-E11, B4-2-E18, B4-2-E20. 기존 추적표 및 공식 원문 유지.
- 실제 환경 설정·앱 실행·증거·학습자 숙달: NOT_VERIFIED. 다음: 제3장. 장애 재현 앱 실행 환경 구축.

## 현행 제3장 작성 기록

- [교안](chapters/03-diagnostic-app-environment.md) · [실습](labs/03-diagnostic-app-environment.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E02, B4-2-E03, B4-2-E04, B4-2-E05, B4-2-E06, B4-2-E08, B4-2-E20. 원문 및 추적표 유지.
- 실제 설정·실행·검증 증거·학습자 숙달: NOT_VERIFIED. 다음: 제4장. 관제 도구 및 증거 수집.

## 현행 제4장 작성 기록

- [교안](chapters/04-monitoring-and-evidence.md) · [실습](labs/04-monitoring-and-evidence.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E03, B4-2-E05, B4-2-E08, B4-2-E09, B4-2-E10, B4-2-E11, B4-2-E16, B4-2-E20. 원문·추적표 보존.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제5장. 메모리 누수와 보호 종료 분석.

## 현행 제5장 작성 기록

- [교안](chapters/05-memory-leak-and-guard.md) · [실습](labs/05-memory-leak-and-guard.md): 작성 완료.
- 관련 평가 ID: B4-2-E01, B4-2-E02, B4-2-E09, B4-2-E12, B4-2-E16, B4-2-E17, B4-2-E18, B4-2-E19. 원문·추적표 보존.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제6장. CPU 과점유와 Watchdog 분석.

## 현행 제6장 작성 기록

- [교안](chapters/06-cpu-spike-and-watchdog.md) · [실습](labs/06-cpu-spike-and-watchdog.md): 작성 완료.
- 관련 평가 ID: B4-2-E03, B4-2-E04, B4-2-E10, B4-2-E13, B4-2-E17, B4-2-E19. 원문·추적표 유지.
- 사용자 VM 실행 및 실제 증거 NOT_VERIFIED. 다음: 제7장. 교착상태와 스레드 대기 분석.

## 현행 제7장 작성 기록

- [교안](chapters/07-deadlock-and-thread-wait.md) · [실습](labs/07-deadlock-and-thread-wait.md): 작성 완료.
- 관련 평가 ID: B4-2-E05, B4-2-E06, B4-2-E11, B4-2-E14, B4-2-E15, B4-2-E17, B4-2-E18, B4-2-E19. 원문·추적표 유지.
- 실제 제공 앱 미검증. 사용자 VM 및 평가 근거 NOT_VERIFIED. 다음: 제8장. 장애 분석 리포트 3건 작성.

## 현행 제8장 작성 기록

- [교안](chapters/08-three-incident-reports.md) · [실습](labs/08-three-incident-reports.md): 작성 완료.
- 보고서 초안 3건 작성 · 실제 증거 미검증. 평가 ID: B4-2-E07, B4-2-E08, B4-2-E15, B4-2-E17, B4-2-E19, B4-2-E20. 공식 추적표 유지.
- 실제 사용자 환경 및 평가 증거 NOT_VERIFIED. 다음: 제9장. 선택 과제: 스케줄링 알고리즘 추론.

## 현행 제9장 작성 기록

- [교안](chapters/09-scheduling-inference.md) · [실습](labs/09-scheduling-inference.md): 작성 완료.
- 선택 과제 모의 로그 분석 3/3 PASS. 실제 앱 정책과 사용자 숙달 NOT_VERIFIED.
- 공식 선택 과제 유지, 신규 평가 ID 없음. 다음: 제10장. 통합 검증과 실습 환경 복구.

## 현행 제10장 작성 기록

- [교안](chapters/10-integration-and-environment-recovery.md) · [실습](labs/10-integration-and-environment-recovery.md): 작성 완료. 확정 학습 목차 10/10장 완료.
- 증거 파일 구조 모의 시험 4/4 PASS. E07/E18/E20 연결. 실제 앱 장애·환경 복구·보고서 최종 제출·사용자 숙달 NOT_VERIFIED.
- 공식 원문·추적표 유지. 다음 단계는 실제 검증 및 근거 확보(07)이며 추가 장은 만들지 않는다.
