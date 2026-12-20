#!/usr/bin/env python3
"""Read-only inventory of local supervisor evidence. Never assigns a verdict."""
import argparse
import hashlib
import json
from pathlib import Path
import re


def check(value, problem):
    if not value:
        raise ValueError(problem)


def safe(path):
    check(path.resolve().is_relative_to(Path("research").absolute())
          and path.resolve() == path.absolute(), f"unsafe: {path}")
    return path


def digest(path):
    with safe(path).open("rb") as stream:
        h = hashlib.sha256()
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read(path):
    data = json.loads(safe(path).read_text())
    json.dumps(data, allow_nan=False)
    return data


def inspect_groups(path):
    data = json.loads(path.read_text())
    check(isinstance(data, dict) and len(data) >= 2, "need two or more splits")
    seen = set()
    for split, groups in data.items():
        check(isinstance(groups, list) and groups and all(isinstance(s, str) and s for s in groups),
              f"expected nonempty string group IDs in {split}")
        check(seen.isdisjoint(groups), f"group overlap involving {split}")
        seen.update(groups)
    print("No repeated IDs across supplied splits. Other leakage remains untested.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experiment")
    parser.add_argument("version")
    parser.add_argument("--groups", type=Path)
    args = parser.parse_args()
    if args.groups:
        inspect_groups(args.groups)
    root = Path("research")
    check(read(root / "research.json") == {"type": "research", "schema": 1}, "unsupported workspace")
    check(re.fullmatch(r"EXP-[0-9]{4,}-[a-z0-9-]+", args.experiment)
          and re.fullmatch(r"v[0-9]{3,}", args.version), "invalid ID")
    exp = root / "experiments" / args.experiment
    proto = exp / "protocols" / args.version
    record = read(proto / "protocol.json")
    check((record["experiment"], record["version"]) == (args.experiment, args.version), "protocol ID")
    fp = digest(proto / "protocol.json")
    print("Protocol", fp)
    for name in ("spec.md", "plan.json"):
        check(digest(proto / name) == record["sha256"][name], f"drift: {name}")
    runs = read(proto / "plan.json")["runs"]
    issues = []
    for folder in safe(exp / "runs").glob("RUN-*"):
        if folder.name not in runs and read(folder / "manifest.json")["version"] == args.version:
            issues.append("unplanned " + folder.name)
    for name, run in runs.items():
        check(re.fullmatch(r"RUN-[0-9]{4,}", name), "invalid run ID")
        folder = exp / "runs" / name
        try:
            m = read(folder / "manifest.json")
            check((m["experiment"], m["version"], m["protocol"], m["run"]) ==
                  (args.experiment, args.version, fp, name), "identity mismatch")
            config = folder / "config.json"
            check(digest(config) == m["config_sha256"] and read(config) == run["config"]
                  and m["command"] == run["command"], "config or command drift")
            for number, attempt in enumerate(m["attempts"], 1):
                out = root / "artifacts" / args.experiment / name / f"{number:03}"
                print(name, number, attempt["status"], attempt.get("metrics", {}))
                check(str(out) == attempt["directory"], "output identity")
                for field, file in (("log", "output.log"), ("checkpoint", "checkpoint.bin"),
                                    ("result", "result.json")):
                    if field in attempt:
                        check(digest(out / file) == attempt[field], f"{file} drift")
                if attempt["status"] == "completed":
                    check("result" in attempt and "log" in attempt and
                          read(out / "result.json")["metrics"] == attempt["metrics"], "result mismatch")
            check(m["attempts"] and m["status"] == m["attempts"][-1]["status"] == "completed",
                  "incomplete run")
        except (ValueError, KeyError, TypeError, OSError) as exc:
            issues.append(f"{name}: {exc}")
    if issues:
        raise ValueError("\n".join(issues))
    print("Planned files reconciled. Review provenance, design and inference separately.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        raise SystemExit(f"evidence gap: {error}")
