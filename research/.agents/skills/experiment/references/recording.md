# Record a design

From the consuming root, use the installed skill's scripts/protocol.py with Python 3.
Use a real project directory, never a shared skill directory. Inspect an existing
research/ before writing. Unknown layouts stay read-only. For a fresh project
preview `init --dry-run` then use `init` for local ignored state or, only if selected,
`init --track-metadata` to ignore just artifacts and locks. No Git operations.
Do not mix metadata with a Blueprint feature. Keep drafts private and outside
frozen directories. Check for sensitive data before recording.

Choose an unused EXP-0001-slug or the exact existing ID for a revision.
Use increasing v001, v002, etc. Supply UTF-8 spec and plan paths. For example:

```sh
python3 .agents/skills/experiment/scripts/protocol.py freeze EXP-0001-area v001 spec.md plan.json --dry-run
python3 .agents/skills/experiment/scripts/protocol.py freeze EXP-0001-area v001 spec.md plan.json
```

The plan example uses a project-provided simulation.py. Each command is an
argument array running from project root. Supply all relevant relative input
files including code, data or verified dataset inventories and environment
locks. Use a unique RUN-0001 etc. per planned configuration across revisions.
The local runner exports RESEARCH_CONFIG (JSON path), RESEARCH_OUTPUT (new
attempt directory) and RESEARCH_RESUME (checkpoint path or empty). Require
result.json with a metrics object of finite numbers on successful completion.
Additional constraints belong in the specification and executable settings.
Use a project-native plan when the adapter would be inappropriate.

Review the actual content, record the returned digest and preserve the original.
The helper checks structure only. Record reason, parent and outcome exposure for
every revision. Plan changes never reset previously authorized spending.
