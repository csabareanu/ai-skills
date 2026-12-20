#!/usr/bin/env python3
"""Supervise ONE reviewed local argv on Linux/WSL. Preview unless --execute DIGEST."""
import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import resource
import signal
import subprocess
import tempfile
import time

ROOT = Path("research")


def now():
    return datetime.now(timezone.utc).isoformat()


def safe(path):
    if path.is_absolute() or ".." in path.parts or path.resolve() != Path.cwd() / path:
        raise ValueError(f"unsafe or symlink path: {path}")
    return path


def read(path):
    return json.loads(safe(path).read_text())


def digest(path):
    h = hashlib.sha256()
    with safe(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save(path, data):
    safe(path)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as tmp:
        json.dump(data, tmp, indent=2, allow_nan=False)
        tmp.write("\n")
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, path)


def inspect_protocol(args, exp):
    if read(ROOT / "research.json") != {"type": "research", "schema": 1}:
        raise ValueError("unsupported workspace")
    base = exp / "protocols" / args.version
    record = read(base / "protocol.json")
    fingerprint = digest(base / "protocol.json")
    if args.execute is not None and args.execute != fingerprint:
        raise ValueError("protocol digest drift")
    if record["experiment"] != args.experiment or record["version"] != args.version:
        raise ValueError("identity mismatch")
    for name in ("spec.md", "plan.json"):
        if digest(base / name) != record["sha256"][name]:
            raise ValueError(f"protocol drift: {name}")
    plan = read(base / "plan.json")
    json.dumps(plan, allow_nan=False)
    for field in ("wall_seconds", "max_runs", "max_retries"):
        if type(plan[field]) is not int or plan[field] < int(field != "max_retries"):
            raise ValueError(f"invalid {field}")
    if not plan["inputs"] or not isinstance(plan["inputs"], list):
        raise ValueError("missing inputs")
    if len(plan["runs"]) > plan["max_runs"]:
        raise ValueError("too many runs")
    entry = plan["runs"][args.run]
    cmd = entry["command"]
    if not isinstance(cmd, list) or not cmd or not all(isinstance(s, str) and s for s in cmd):
        raise ValueError("expected argv")
    if not isinstance(entry["config"], dict):
        raise ValueError("expected config object")
    return plan, entry, fingerprint


def provenance(inputs):
    try:
        rev = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD"],
                                      stderr=subprocess.DEVNULL, text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        rev = None
    return {"git": rev, "inputs": {name: digest(Path(name)) for name in inputs},
            "system": platform.platform(), "machine": platform.machine(),
            "logical_cpus": os.cpu_count(), "supervisor_python": platform.python_version()}


def budget(exp, plan, args, fingerprint, inputs):
    remaining = plan["wall_seconds"]
    seen = set()
    outputs = safe(ROOT / "artifacts" / args.experiment)
    for artifact in outputs.glob("RUN-*"):
        if not safe(exp / "runs" / artifact.name / "manifest.json").is_file():
            raise ValueError(f"unreconciled artifacts for {artifact.name}")
    for folder in safe(exp / "runs").glob("RUN-*"):
        m = read(folder / "manifest.json")
        if m["experiment"] != args.experiment or m["run"] != folder.name:
            raise ValueError("inconsistent run identity")
        if m["status"] in ("running", "unknown") or not m["attempts"]:
            raise ValueError(f"reconcile unfinished execution {folder.name}")
        if (m["status"] != m["attempts"][-1]["status"]
                or any(a["status"] not in ("failed", "interrupted", "paused")
                       for a in m["attempts"][:-1])):
            raise ValueError(f"inconsistent attempt history for {folder.name}")
        if m["version"] != args.version:
            continue
        if m["protocol"] != fingerprint or folder.name not in plan["runs"]:
            raise ValueError("protocol drift in existing run")
        if m["provenance"]["inputs"] != inputs:
            raise ValueError(f"input drift since {folder.name}")
        previous = plan["runs"][folder.name]
        if (m["command"] != previous["command"]
                or digest(folder / "config.json") != m["config_sha256"]
                or read(folder / "config.json") != previous["config"]):
            raise ValueError(f"configuration drift for {folder.name}")
        seen.add(folder.name)
        for a in m["attempts"]:
            elapsed = a["seconds"]
            if not math.isfinite(elapsed) or elapsed < 0:
                raise ValueError("invalid accounting")
            remaining -= elapsed
            if a["status"] == "budget-exhausted":
                raise ValueError("budget-exhausted")
    if len(seen | {args.run}) > plan["max_runs"] or remaining <= 0:
        raise ValueError("budget-exhausted")
    return remaining


def recover(args, folder, outputs, plan, identity):
    if not folder.exists():
        if args.resume or args.retry:
            raise ValueError("no run to recover")
        return dict(identity, attempts=[]), None
    m = read(folder / "manifest.json")
    if m["status"] not in ("interrupted", "failed", "paused"):
        raise ValueError(f"cannot relaunch {m['status']} run")
    if not (args.resume or args.retry):
        raise ValueError("explicit --resume or --retry required")
    if any(m[k] != v for k, v in identity.items()) or digest(folder / "config.json") != m["config_sha256"]:
        raise ValueError("run provenance or config drift")
    attempts = m["attempts"]
    if len(attempts) > plan["max_retries"]:
        raise ValueError("retry limit reached")
    if not args.resume:
        return m, None
    checkpoint = outputs / f"{len(attempts):03}" / "checkpoint.bin"
    if attempts[-1].get("checkpoint") != args.resume or digest(checkpoint) != args.resume:
        raise ValueError("checkpoint drift")
    return m, checkpoint


def stop_group(process):
    try:
        os.killpg(process.pid, signal.SIGTERM)
        process.wait(timeout=1)
    except (ProcessLookupError, subprocess.TimeoutExpired):
        pass
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    process.wait()


def supervise(command, env, out, seconds, attempt, persist, lock):
    start = time.monotonic()
    process = None
    status = "failed"
    try:
        with (out / "output.log").open("xb") as log:
            process = subprocess.Popen(command, env=env, stdout=log, stderr=subprocess.STDOUT,
                                       stdin=subprocess.DEVNULL, start_new_session=True,
                                       pass_fds=(lock,))
            attempt["pid"] = process.pid
            persist()
            code = process.wait(timeout=max(0, seconds - (time.monotonic() - start)))
        attempt["exit"] = code
        if code == 0:
            metrics = read(out / "result.json")["metrics"]
            if not isinstance(metrics, dict) or not metrics or not all(
                type(x) in (float, int) and math.isfinite(x) for x in metrics.values()
            ):
                raise ValueError("expected finite numeric metrics")
            attempt["metrics"] = metrics
            status = "completed"
        elif code == 75 or code < 0:
            status = "interrupted"
    except (KeyboardInterrupt, subprocess.TimeoutExpired) as exc:
        status = "interrupted" if isinstance(exc, KeyboardInterrupt) else "budget-exhausted"
        if process:
            stop_group(process)
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as exc:
        if process and process.poll() is None:
            stop_group(process)
        attempt["reason"] = str(exc)
    attempt.update(seconds=time.monotonic() - start, ended=now(),
                   child_max_rss_kib=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss)
    for name, field in [("checkpoint.bin", "checkpoint"), ("result.json", "result"),
                        ("output.log", "log")]:
        if safe(out / name).is_file():
            attempt[field] = digest(out / name)
    return status


def execute(args, exp, lock):
    plan, entry, fp = inspect_protocol(args, exp)
    folder = safe(exp / "runs" / args.run)
    outputs = safe(ROOT / "artifacts" / args.experiment / args.run)
    identity = dict(experiment=args.experiment, version=args.version, protocol=fp, run=args.run,
                    command=entry["command"], provenance=provenance(plan["inputs"]))
    seconds = budget(exp, plan, args, fp, identity["provenance"]["inputs"])
    m, checkpoint = recover(args, folder, outputs, plan, identity)
    out = safe(outputs / f"{len(m['attempts']) + 1:03}")
    out.mkdir(parents=True, exist_ok=False)
    config = folder / "config.json"
    if not m["attempts"]:
        folder.mkdir(parents=True, exist_ok=False)
        save(config, entry["config"])
        m["config_sha256"] = digest(config)
    env = dict(os.environ, RESEARCH_CONFIG=str(config.absolute()), RESEARCH_OUTPUT=str(out.absolute()),
               RESEARCH_RESUME=str(checkpoint.absolute()) if checkpoint else "")
    attempt = {"started": now(), "status": "running", "directory": str(out),
               "resume": args.resume, "remaining_at_start": seconds}
    m["attempts"].append(attempt)
    m["status"] = "running"

    def persist():
        save(folder / "manifest.json", m)

    persist()
    status = supervise(entry["command"], env, out, seconds, attempt, persist, lock)
    if digest(config) != m["config_sha256"] or provenance(plan["inputs"]) != identity["provenance"]:
        status = "failed"
        attempt["reason"] = "input drift during execution"
    m["status"] = attempt["status"] = status
    persist()
    print(args.run, status, "remaining seconds", max(0, seconds - attempt["seconds"]))
    if status != "completed":
        raise SystemExit(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("experiment", "version", "run"):
        parser.add_argument(name)
    parser.add_argument("--execute", metavar="REVIEWED_PROTOCOL_SHA256")
    recovery = parser.add_mutually_exclusive_group()
    recovery.add_argument("--resume", metavar="CHECKPOINT_SHA256")
    recovery.add_argument("--retry", action="store_true")
    args = parser.parse_args()
    if not (re.fullmatch(r"EXP-[0-9]{4,}-[a-z0-9]+(?:-[a-z0-9]+)*", args.experiment)
            and re.fullmatch(r"v[0-9]{3,}", args.version)
            and re.fullmatch(r"RUN-[0-9]{4,}", args.run)):
        raise ValueError("invalid ID")
    exp = ROOT / "experiments" / args.experiment
    plan, entry, fp = inspect_protocol(args, exp)
    if args.execute is None:
        snapshot = provenance(plan["inputs"])
        print("Preview only", fp, entry, snapshot)
        print("Remaining seconds", budget(exp, plan, args, fp, snapshot["inputs"]))
        return
    with safe(ROOT / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        execute(args, exp, lock.fileno())


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError) as exc:
        raise SystemExit(f"error: {exc}")
