#!/usr/bin/env python3
"""Read-only structural and local-link check for a 4Brain vault."""
import argparse
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

REQUIRED = [
    "AGENTS.md", "INDEX.md", "LOG.md", "Raw/README.md",
    "Wiki/README.md", "Wiki/01-我/README.md", "Wiki/02-外部/README.md",
    "Wiki/03-AI/README.md", "Wiki/04-主题中心/README.md",
    "Skills/INDEX.md", "Skills/fourbrain-chat/SKILL.md",
    "Skills/fourbrain-lookup/SKILL.md", "Skills/fourbrain-daily/SKILL.md"
]
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\((<[^>\n]+>|[^)\n]+)\)")
FENCE = re.compile(r"^\s*(?:`{3,}|~{3,})")
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("root", nargs="?", default=".")
    parser.add_argument("--starter", action="store_true")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    issues = []
    for entry in REQUIRED:
        if not (root/entry).is_file():
            issues.append("Missing: "+entry)
    count = 0
    for p in root.rglob("*.md"):
        if any(part in {".git",".obsidian","node_modules"} for part in p.relative_to(root).parts):
            continue
        count += 1
        try:
            s = p.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            issues.append(f"Cannot read: {p.relative_to(root)}")
            continue
        fenced = False
        for line in s.splitlines():
            if FENCE.match(line):
                fenced = not fenced
                continue
            if fenced:
                continue
            for raw in LINK.findall(line):
                target = raw[1:-1] if raw.startswith("<") and raw.endswith(">") else raw
                if target.startswith("#"):
                    continue
                u = urlsplit(target)
                if u.scheme or u.netloc:
                    continue
                local = unquote(u.path)
                if not local:
                    continue
                resolved = (p.parent/local).resolve()
                if not resolved.is_relative_to(root):
                    issues.append(f"Link outside vault: {p.relative_to(root)}")
                elif not resolved.exists():
                    issues.append(f"Missing link: {p.relative_to(root)} -> {local}")
    if args.starter:
        for dirname in ("Raw","Wiki"):
            for p in (root/dirname).rglob("*"):
                if p.is_file() and p.name != "README.md":
                    issues.append(f"Nonempty starter data: {p.relative_to(root)}")
        for p in root.rglob("*"):
            if p.is_symlink():
                issues.append(f"Symlink: {p.relative_to(root)}")
            if p.name in {".git",".obsidian",".env"} or p.name.startswith(".env.") or p.suffix.lower() in {".pem",".key",".p12",".pfx"}:
                issues.append(f"Unexpected private config/history: {p.relative_to(root)}")
    if issues:
        print("\n".join(sorted(set(issues))))
        return 1
    print(f"PASS: {count} Markdown files; structure and local links checked.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
