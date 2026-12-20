# Local supervisor

Run from the consuming project. Linux/WSL, Python 3.10+, trusted cooperative
foreground jobs only. Use one workspace and one writer. No package install.
A preview validates files and prints command, config, inputs and remaining time.
Review actual protocol, command and digest against the approved request.
Never derive permission from a digest or execute an unfamiliar plan.

```sh
tool=.agents/skills/train/scripts/run.py
python3 "$tool" EXP-0001-area v001 RUN-0001
python3 "$tool" EXP-0001-area v001 RUN-0001 --execute "$reviewed_digest"
```

The runner reads research/research.json with exact marker
`{"type":"research","schema":1}` and
`research/experiments/<EXP>/protocols/<version>/{spec.md,plan.json,protocol.json}`.
For standalone adoption preserve the original source. Supply an approved
UTF-8 spec, a plan like [this example](../assets/plan.json), and protocol.json
with experiment ID in `experiment`, `version`, UTC `frozen_at`, and `sha256`
mapping spec.md and plan.json to the SHA-256 of exact file bytes.
Use `sha256sum` to verify these and the protocol file itself. Initialize
only a new owned project directory, ignoring artifacts and locks or all local
state. Use an existing native supervisor for other layouts.

The program runs the exact command array, from project root, inheriting the
environment. Review inherited settings and prevent unwanted integrations.
No shell is added. Only pass trusted commands. The helper is not a sandbox.
It sets three environment variables with absolute paths.

| Variable | Contract |
| --- | --- |
| RESEARCH_CONFIG | Read the exact JSON config, including seed and all variable parameters |
| RESEARCH_OUTPUT | Write only here. Use result.json with e.g. `{"metrics":{"loss":0.41}}` and optional additional evidence |
| RESEARCH_RESUME | Empty or the verified preceding checkpoint.bin to restore read-only |

Flush progress, periodic safe checkpoints and diagnostics to the new attempt.
Finish with exit 0 and finite numeric metrics. An intentional resumable interruption
may exit 75. Other nonzero codes preserve failures. For a deterministic simulation
report its measured numeric result. A zero exit alone never proves scientific validity.

The helper serializes launches with a local advisory lock. It snapshots config,
command, selected input hashes, Git HEAD if available, platform and UTC timing
in experiments/<EXP>/runs/<RUN>/{config,manifest}.json. Attempts are recorded
in the manifest, with output.log, result.json and optional checkpoint.bin under
research/artifacts/<EXP>/<RUN>/001/ etc. Keep detailed hardware, dependency,
dataset, resource measurements and reproducibility notes via inputs and the
[record template](../assets/record.md) beside the manifest. Redact secrets
before launching. Keep raw logs private.

The helper counts child wall time cumulatively per revision across trials,
caps retries per run, refuses duplicate completion and signals the process group
on timeout or keyboard interrupt (TERM then KILL after up to one second).
Reserve cleanup headroom. It does not enforce memory, overall session deadlines,
progress, checkpoint contents, environment completeness, outside compute or
external work. Use native controls for tighter limits. No detached workers.
If prior spending is uncertain, reconcile before running. Never reset a budget
by revising the protocol. Preserve artifacts even when finalization fails.
