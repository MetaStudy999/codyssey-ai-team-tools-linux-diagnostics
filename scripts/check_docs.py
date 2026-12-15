#!/usr/bin/env python3
"""운영 교안의 상대 링크, 제목 앵커 및 제한된 Mermaid 순서도 문법을 검사한다."""

from collections import Counter
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
NODE = r"[A-Za-z_][A-Za-z0-9_]*(?:\[[^\]\n]+\]|\{[^}\n]+\})?"
EDGE = re.compile(rf"{NODE}\s*-->\s*(?:\|[^|\n]+\|\s*)?{NODE}")
SUBGRAPH = re.compile(rf"subgraph\s+{NODE}")


def slug(title):
    """현재 문서에서 사용하는 GitHub 제목 앵커의 기본 규칙."""
    return "".join(c for c in title.lower().strip()
                   if c.isalnum() or c in " _-").replace(" ", "-")


def inspect_markdown(text):
    anchors, links, diagrams, errors = set(), [], [], []
    duplicates = Counter()
    fence = None
    diagram = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                if diagram is not None:
                    diagrams.append(diagram)
                fence, diagram = None, None
            elif diagram is not None:
                diagram.append(line)
            continue
        if marker:
            fence = marker[1]
            diagram = [] if marker[2].strip() == "mermaid" else None
            continue
        heading = HEADING.match(line)
        if heading:
            base = slug(heading[1])
            index = duplicates[base]
            anchors.add(base if index == 0 else f"{base}-{index}")
            duplicates[base] += 1
        anchors.update(re.findall(r'(?:id|name)="([^"]+)"', line))
        links.extend(LINK.findall(line))
    if fence:
        errors.append("unclosed Markdown fence")
    return anchors, links, diagrams, errors


def check_mermaid(lines):
    """현재 교안의 flowchart/단일 방향 간선/중첩 subgraph 범위만 검사한다."""
    statements = [line.strip() for line in lines
                  if line.strip() and not line.lstrip().startswith("%%")]
    if not statements or not re.fullmatch(r"flowchart\s+(?:TD|TB|BT|LR|RL)", statements[0]):
        return ["expected Mermaid flowchart declaration"]
    depth, edges, errors = 0, 0, []
    for line in statements[1:]:
        if SUBGRAPH.fullmatch(line):
            depth += 1
        elif line == "end":
            depth -= 1
            if depth < 0:
                errors.append("unexpected subgraph end")
        elif EDGE.fullmatch(line):
            edges += 1
        else:
            errors.append(f"unsupported or malformed flowchart line: {line}")
    if depth:
        errors.append("unbalanced subgraph")
    if not edges:
        errors.append("flowchart has no supported edge")
    return errors


def check_repository(root):
    root = Path(root).resolve()
    files = [root / "README.md", root / "AGENTS.md"]
    for folder in ("docs", "harness"):
        files.extend(sorted((root / folder).rglob("*.md")))
    counts = Counter(files=0, links=0, anchors=0, diagrams=0)
    errors = []
    cache = {}

    def inspect(path):
        if path not in cache:
            cache[path] = inspect_markdown(path.read_text(encoding="utf-8"))
        return cache[path]

    for source in files:
        name = source.relative_to(root).as_posix()
        counts["files"] += 1
        _, links, diagrams, markdown_errors = inspect(source)
        errors.extend(f"{name}: {error}" for error in markdown_errors)
        for link in links:
            parts = urlsplit(link)
            if parts.scheme or parts.netloc:
                continue
            counts["links"] += 1
            target = (source.parent / unquote(parts.path)).resolve() if parts.path else source
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{name}: missing or external relative target {link}")
            elif parts.fragment and target.is_file() and target.suffix == ".md":
                counts["anchors"] += 1
                if unquote(parts.fragment) not in inspect(target)[0]:
                    errors.append(f"{name}: missing anchor {link}")
        for diagram in diagrams:
            counts["diagrams"] += 1
            errors.extend(f"{name}: {error}" for error in check_mermaid(diagram))
    return counts, errors


def main():
    root = Path(__file__).resolve().parents[1]
    try:
        counts, errors = check_repository(root)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    print("Docs: {files} files, {links} relative links, {anchors} Markdown anchors, "
          "{diagrams} Mermaid structural checks".format(**counts))
    print(f"Errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
