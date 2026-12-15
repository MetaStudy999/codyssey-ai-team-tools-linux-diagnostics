"""문서 검사기는 임시 문서에서 정상/실패 조건을 시험한다."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import check_docs


class DocsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs").mkdir()
        (self.root / "AGENTS.md").write_text("# Guide\n")
        (self.root / "docs" / "note.md").write_text("# 제목\n# 제목\n")

    def readme(self, text):
        (self.root / "README.md").write_text(text, encoding="utf-8")

    def test_relative_links_and_duplicate_heading(self):
        self.readme("[문서](docs/note.md#제목-1) [외부](https://example.invalid)\n")
        counts, errors = check_docs.check_repository(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(counts["links"], 1)
        self.assertEqual(counts["anchors"], 1)

    def test_missing_relative_file_and_anchor(self):
        self.readme("[없음](docs/missing.md) [제목](docs/note.md#없음)\n")
        _, errors = check_docs.check_repository(self.root)
        self.assertEqual(len(errors), 2)

    def test_link_outside_repository_not_allowed(self):
        self.readme("[경로](../)\n")
        _, errors = check_docs.check_repository(self.root)
        self.assertEqual(len(errors), 1)

    def test_ignore_links_in_code_fences(self):
        self.readme("```text\n[예시](missing.md)\n```\n")
        counts, errors = check_docs.check_repository(self.root)
        self.assertEqual(counts["links"], 0)
        self.assertEqual(errors, [])

    def test_valid_mermaid_with_subgraph(self):
        self.readme("```mermaid\nflowchart LR\nsubgraph Lab[범위]\nA[입력] -->|기록| B[출력]\nend\n```\n")
        counts, errors = check_docs.check_repository(self.root)
        self.assertEqual(counts["diagrams"], 1)
        self.assertEqual(errors, [])

    def test_malformed_mermaid_and_unbalanced_subgraph(self):
        self.readme("```mermaid\nflowchart LR\nsubgraph Lab[범위]\nA -->|누락 B\n```\n")
        _, errors = check_docs.check_repository(self.root)
        self.assertGreaterEqual(len(errors), 2)

    def test_unclosed_fence(self):
        self.readme("```mermaid\nflowchart LR\n")
        _, errors = check_docs.check_repository(self.root)
        self.assertTrue(any("unclosed" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
