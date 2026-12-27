#!/usr/bin/env python3
"""Validate relative Markdown links and image targets stay inside the repository."""
import re
import sys
from pathlib import Path

LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(((?:\\.|[^()])*(?:\([^()]*\)(?:\\.|[^()])*)*)\)")
EXTERNAL_PREFIXES = ("https://", "http://", "mailto:", "#", "data:")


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
        # Links inside fenced or inline code are examples, not navigable targets.\n        content = re.sub(r"(?ms)^ {0,3}(```+|~~~+).*?^ {0,3}\\1[^\\n]*(?:\\n|$)", "", content)\n        content = re.sub(r"`+[^`]*`+", "", content)\n        for raw_target in LINK_PATTERN.findall(content):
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
