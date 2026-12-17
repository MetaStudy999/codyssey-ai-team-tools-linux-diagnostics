# 최종 제출 준비 체크리스트

공식 미션은 PDF 또는 GitHub Repository 링크와 Issue 형태 보고서 3건을 요청한다. 이 저장소에서는 기존 Markdown 형식을 사용한다. 별도 PPTX나 PDF를 만들었다거나 공식 제출을 완료했다고 주장하지 않는다.

- **2026-12-17 사용자 현장 실습:** [현장 관측 및 한계](../evidence/2026-12-17-b4-2-user-field.md) · [보고서 3건](../reports/README.md#2026-12-17-사용자-현장-실습-보고서). 사용자 제공 터미널 출력 기반, 원본 전체·공식 평가 미검증. 기존 보존 및 기술 판정 유지.

기존 보고서와 원본은 보존한다. 원시 파일의 해시를 아직 독립 검증하지 않았으며 CPU 필수 근거의 미충족 및 공식 제출 미완료 상태를 그대로 표시한다.

## 제출 자료

| 자료 | 확인 위치 | 현재 상태 |
|---|---|---|
| 공식 미션 및 평가 기준 | [원문](../mission.md) / [20문항](../evaluation/criteria.md) | 보존 |
| 장애 보고서 3건 | [보고서 목록](../reports/README.md) | 작성, CPU 실측 일부 부족 |
| 소스 및 시험 | [진단 도구](../../scripts/diagnostics.sh) / [분석기](../../src/analysis/summarize.py) | 기존 정상 기능 유지 |
| 기술 판정 | [6요구·20문항](../evaluation/final-readiness.md) | 4/6, 7/20 기존 판정 |
| 발표 원고 | [10개 주제](../presentation/slides.md) / [8분 대본](../presentation/script.md) / [시연](../presentation/demo.md) | 문서 준비 |
| 실제 안전 시험 | [GitHub Actions](../evidence/2026-12-16-b4-2-github-actions.md) | 16/16, 제공 앱 신규 검증 아님 |
| 직접 모의 평가 | [작성용 기록지](../evaluation/rehearsal-record.md) | 미실시 |

## 제출 전 사용자가 확인할 일

- [ ] 담당자의 CPU 공식 재현 조건·지표 정의·공식 PDF를 확인하고 승인 환경에서 추가 검증한다. [공식 조건 문의](../evaluation/cpu-confirmation-request.md)
- [ ] 20문항 직접 설명과 실제 증거를 열어 보는 연습을 완료한다.
- [ ] 발표 8분 시간은 제안이므로 평가기관 안내에 맞게 대본을 조정하고 직접 시간 측정한다.
- [ ] 제출할 최종 GitHub 브랜치 및 정확한 커밋을 확인하고 링크가 나에게 열리는지 확인한다.
- [ ] 원본 제공 자료 재배포 허용 범위, 민감 정보와 시험 로그 공개 범위를 확인한다. 자료 공개 범위는 이번 준비에서 변경하지 않았다.
- [ ] 실제 공식 제출 후 접수 확인을 남긴다. 현재 미제출.

**최종 완료 조건:** 공식 CPU 실측 R04/E03 및 R01 재판정, 사용자 직접 이해·시연·공식 제출 확인. 현재 프로젝트 기술 및 제출 준비 상태를 구별한다.

[FP01~FP10 진행 계획](../../harness/plans/fp01-fp10.md) · [GitHub 저장소](https://github.com/MetaStudy999/codyssey-ai-team-tools-linux-diagnostics)
