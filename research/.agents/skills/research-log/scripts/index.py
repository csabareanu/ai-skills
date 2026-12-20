#!/usr/bin/env python3
"""Preview or rebuild local research navigation. Validate simple relative Markdown links."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote, urlsplit

ROOT = Path("research").absolute()


def safe(path):
    if path.resolve() != path or not path.is_relative_to(ROOT):
        raise ValueError(f"unsafe or symlink path: {path}")
    return path


def render():
    if json.loads(safe(ROOT / "research.json").read_text()) != {"type": "research", "schema": 1}:
        raise ValueError("unsupported workspace")
    lines = ["# Research index", "", "## Findings", ""]
    for title, pattern in [("", "log/*/*.md"), ("Protocols", "experiments/*/protocols/*/spec.md"),
                           ("Runs", "experiments/*/runs/*/manifest.json"),
                           ("Evaluations", "experiments/*/evaluations/*.md")]:
        if title:
            lines.extend(["", "## " + title, ""])
        for path in sorted(ROOT.glob(pattern), reverse=True):
            text = safe(path).read_text()
            rel = path.relative_to(ROOT).as_posix()
            label = rel
            if path.suffix == ".md":
                heading = re.search(r"^# (.+)$", text, re.M)
                if heading:
                    label += " · " + heading[1]
                for link in re.findall(r"\]\(([^\s()]+)\)", text):
                    parsed = urlsplit(link)
                    if parsed.scheme or not parsed.path:
                        continue
                    target = Path(os.path.abspath(path.parent / unquote(parsed.path)))
                    if not safe(target).is_file():
                        raise ValueError(f"{rel}: missing {link}")
            else:
                label += " · " + json.loads(text)["status"]
            lines.append(f"- [{label}]({rel})")
    return "\n".join(lines) + "\n"


def generated(body):
    checksum = hashlib.sha256(body.encode()).hexdigest()
    return f"<!-- research-index {checksum} -->\n" + body


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    content = generated(render())
    if not args.write:
        print(content, end="")
        return
    index = safe(ROOT / "index.md")
    if index.exists():
        existing = index.read_text()
        if existing != generated(existing.partition("\n")[2]):
            raise ValueError("refusing handwritten or edited index")
    with tempfile.NamedTemporaryFile("w", dir=ROOT, delete=False) as tmp:
        tmp.write(content)
    os.replace(tmp.name, index)
    print(index)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        raise SystemExit(f"error: {exc}")
