#!/usr/bin/env python3
"""Create project-local research records without updating existing ones."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import tempfile

ROOT = Path("research")
MARKER = {"type": "research", "schema": 1}


def validate(plan):
    if plan.get("kind") not in ("exploratory", "confirmatory"):
        raise ValueError("specify kind")
    for field in ("wall_seconds", "max_runs", "max_retries"):
        n = plan.get(field)
        if type(n) is not int or n < (0 if field == "max_retries" else 1):
            raise ValueError(f"invalid {field}")
    runs = plan.get("runs")
    if not isinstance(runs, dict) or not 1 <= len(runs) <= plan["max_runs"]:
        raise ValueError("list one or more runs within max_runs")
    for name, run in runs.items():
        cmd = run.get("command")
        if not re.fullmatch(r"RUN-[0-9]{4,}", name) or not isinstance(run.get("config"), dict):
            raise ValueError(f"invalid run ID or config for {name}")
        if not isinstance(cmd, list) or not cmd or not all(isinstance(s, str) and s for s in cmd):
            raise ValueError("command must be a nonempty argument array")
    inputs = plan.get("inputs")
    if not isinstance(inputs, list) or not inputs:
        raise ValueError("list relevant inputs")
    for name in inputs:
        path = Path(name)
        if path.is_absolute() or ".." in path.parts or not path.name:
            raise ValueError("use project-relative input files")


def create(target, files, preview):
    for path in [*target.parents, target]:
        if path.is_symlink():
            raise ValueError(f"symlink refused: {path}")
    if target.exists():
        raise ValueError(f"destination exists: {target}")
    print("Preview" if preview else "Create", target, ", ".join(files))
    if preview:
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as temp:
        stage = Path(temp) / "new"
        stage.mkdir()
        for name, data in files.items():
            (stage / name).write_bytes(data)
        if target.exists() or target.is_symlink():
            raise ValueError("destination exists")
        stage.rename(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    init = sub.add_parser("init")
    init.add_argument("--track-metadata", action="store_true")
    freeze = sub.add_parser("freeze")
    for name in ("experiment", "version", "spec", "plan"):
        freeze.add_argument(name)
    for command in (init, freeze):
        command.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if args.action == "init":
        ignore = b"/artifacts/\n/.lock\n" if args.track_metadata else b"*\n"
        create(ROOT, {"research.json": json.dumps(MARKER).encode() + b"\n",
                      ".gitignore": ignore}, args.dry_run)
        return
    marker = ROOT / "research.json"
    if (ROOT.is_symlink() or marker.is_symlink() or not marker.is_file()
            or json.loads(marker.read_text()) != MARKER):
        raise ValueError("missing or unsupported research workspace")
    if not (re.fullmatch(r"EXP-[0-9]{4,}-[a-z0-9]+(?:-[a-z0-9]+)*", args.experiment)
            and re.fullmatch(r"v[0-9]{3,}", args.version)):
        raise ValueError("invalid experiment ID or revision")
    target = ROOT / "experiments" / args.experiment / "protocols" / args.version
    files = {"spec.md": Path(args.spec).read_bytes(), "plan.json": Path(args.plan).read_bytes()}
    if not files["spec.md"].decode().strip():
        raise ValueError("empty specification")
    plan = json.loads(files["plan.json"])
    json.dumps(plan, allow_nan=False)
    validate(plan)
    record = {"experiment": args.experiment, "version": args.version,
              "frozen_at": datetime.now(timezone.utc).isoformat(),
              "sha256": {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}}
    files["protocol.json"] = (json.dumps(record, indent=2) + "\n").encode()
    create(target, files, args.dry_run)
    print("Protocol digest", hashlib.sha256(files["protocol.json"]).hexdigest())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, TypeError, AttributeError) as error:
        raise SystemExit(f"error: {error}")
