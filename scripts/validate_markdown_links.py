#!/usr/bin/env python3
"""Validate relative Markdown links and image targets stay inside the repository."""
import re
import sys
from pathlib import Path

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(((?:\\.|[^()])*(?:\([^()]*\)(?:\\.|[^()])*)*)\)")
EXTERNAL_PREFIXES = ("https://", "http://", "mailto:", "#", "data:")


def strip_code_examples(content: str) -> str:
    """Remove fenced and inline code so examples are not treated as real links."""
    lines = content.splitlines(keepends=True)
    kept = []
    fence_char = None
    fence_length = 0
    for line in lines:
        match = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence_char is not None:
            if match and match.group(1)[0] == fence_char and len(match.group(1)) >= fence_length:
                fence_char = None
                fence_length = 0
            continue
        if match:
            fence_char = match.group(1)[0]
            fence_length = len(match.group(1))
            continue
        kept.append(line)
    content = "".join(kept)
    # Inline code spans must use a closing run of the same number of backticks.
    return re.sub(r"(?<!`)(`+)[^\n]*?\1(?!`)", lambda m: " " * len(m.group(0)), content)


def validate_markdown_links(root: Path) -> list[str]:
    root = root.resolve()
    errors = []
    for document in sorted(root.rglob("*.md")):
        if ".git" in document.parts:
            continue
        try:
            content = document.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{document.relative_to(root)} cannot be read: {exc}")
            continue
        content = strip_code_examples(content)
        for raw_target in LINK_PATTERN.findall(content):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(EXTERNAL_PREFIXES):
                continue
            target_path = target.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            resolved = (document.parent / target_path).resolve()
            try:
                resolved.relative_to(root)
            except ValueError:
                errors.append(
                    f"{document.relative_to(root)} references target outside repository: {target}"
                )
                continue
            if not resolved.exists():
                errors.append(f"{document.relative_to(root)} references missing target: {target}")
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errors = validate_markdown_links(root)
    if errors:
        print("\n".join(errors))
        return 1
    count = sum(1 for path in root.resolve().rglob("*.md") if ".git" not in path.parts)
    print(f"Validated local Markdown links in {count} Markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
