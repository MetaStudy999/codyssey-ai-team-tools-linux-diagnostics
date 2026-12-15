# 보존 증거 무결성 확인

[SHA-256 목록](SHA256SUMS)은 2026-12-16 기준으로 이미 공개된 실측·시험·준비 기록 6건과 장애 보고서 3건, 총 9개 Markdown 원본의 정확한 파일 내용을 고정한다. 기준 커밋은 `72221bf242fb5c83c61f8fe44c672973f4ab086a`이다. 원시 로그가 재확보됐다는 뜻은 아니다.

## 확인 명령

저장소 루트에서 다음 읽기 전용 검사를 실행한다.

```bash
sha256sum -c docs/evidence/SHA256SUMS
python3 scripts/check_docs.py
```

첫 명령은 각 증거 문서의 SHA-256 일치 여부를 확인한다. 파일을 변경하지 않는다. 해시 일치는 지정한 기준의 파일 내용이 같은지를 증명할 뿐, 측정의 진실성·발행자 인증·원시 로그 완전성을 보장하지 않는다. 목록 자체도 기준 Git 커밋과 비교해 신뢰한다. 후속 증거를 추가하기 전에 민감 정보와 공개 권한을 점검하고, 별도 승인된 버전으로 관리한다. 실패 시 먼저 변경 내용을 비교하며 기존 증거를 덮거나 해시만 맞추지 않는다.

두 번째 명령은 현재 README·AGENTS·docs·harness의 Markdown 단순 상대 링크, 읽을 수 있는 Markdown 제목 앵커, 현재 사용하는 Mermaid flowchart 구문(간선·중첩 subgraph)을 점검한다. 외부 링크, 보관용 backup의 출발 링크, README_TEMPLATE의 자리표시자와 GitHub 실제 Mermaid 렌더링은 검사하지 않는다. 제공 ZIP은 경로 존재만 확인하며 실행하지 않는다.

[데이터 계약](../design/data-flow.md) · [IP01~IP10 계획](../../harness/plans/ip01-ip10.md).
