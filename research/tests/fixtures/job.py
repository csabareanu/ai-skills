"""Small cooperative child for process tests. Never allocates GPU memory."""
import json
import os
from pathlib import Path
import random
import sys
import time

out = Path(os.environ["RESEARCH_OUTPUT"])
config = json.loads(Path(os.environ["RESEARCH_CONFIG"]).read_text())
action = config.get("action")
resume = os.environ["RESEARCH_RESUME"]
if action in ("interrupt", "signal") and not resume:
    (out / "checkpoint.bin").write_text("41")
    if action == "signal":
        time.sleep(20)
    sys.exit(75)
if action == "oom":
    sys.exit("SIMULATED CUDA out of memory")
if action == "stall":
    time.sleep(20)
if action == "nan":
    (out / "result.json").write_text('{"metrics":{"loss":NaN}}')
    sys.exit()
if action in ("interrupt", "signal"):
    metrics = {"steps": int(Path(resume).read_text()) + 1}
else:
    rng = random.Random(config["seed"])
    n = config["samples"]
    hits = sum(rng.random()**2 + rng.random()**2 <= 1 for _ in range(n))
    metrics = {"area": 4 * hits / n}
(out / "result.json").write_text(json.dumps({"metrics": metrics}))
