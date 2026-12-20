# Local Blueprint Skills

This is a standalone, Codex-only fork of [AI Coding Blueprint](https://ai-blueprint.dev/). It supports both small, human-reviewed development steps and bounded autonomous execution that uses the same incremental workflow.

The source of truth for the fork is `blueprint/.agents/skills/`. Each consuming
project owns its plans, context and history. After scaffolding, `$onboard` uses
the [initializer](.agents/skills/onboard/scripts/init_blueprint.py) to preview
and add missing starter files. It preserves existing plans and configures the
project's own `AGENTS.md` from the commands it finds.

## Workflow at a glance

Use [`$vision`](USAGE.md#project-vision) at any stage, even before scaffolding,
to explore possibilities, recover the reasons behind decisions or reconsider
direction. It works independently. Saved notes live in the consuming project's
`blueprint/vision/` and carry no authority to schedule or implement work.

The manual path keeps the developer involved at each important boundary:

```text
blank repo       -> start-project -> scaffold -> onboard -> build-plan
scaffolded app   -> onboard -> project-plan -> build-plan
existing product -> adopt
                                      |
                                      v
                                  overview
                                      |
                          prototype, when useful
                                      |
                      brief -> feature -> implement
                                  -> check -> try -> [audit] -> complete
```

Existing applications enter through `adopt`. Unplanned bugs and small changes
enter through `fix`. `rollback` safely reverses completed work without erasing
Blueprint history.

For approved work that should continue with sensible defaults:

```text
run-project -> run-phase -> feature -> incremental implementation
                          -> verification -> completion -> local merge
```

`run-phase` finishes one selected roadmap phase: a parent target includes its
remaining sub-features, while an explicitly selected child includes only that
child. `run-project` sequences phases across an approved milestone or roadmap.
Both stop for material product decisions, unsafe assumptions, or required access
they do not have. Missing publication authority is not a blocker: they continue
locally and leave pushing or deployment for a separately authorized handoff.

## Included skills

The active set contains 24 skills.

- Project strategy (optional) — `vision`
- Project entry: `start-project`, `onboard`, `adopt`
- Planning and context: `project-plan`, `build-plan`, `overview`, `status`
- Pre-build decisions: `prototype`, `brief`, `feature`, `fix`
- Build, evidence, and quality: `implement`, `check`, `try`, `audit`, `tests`
- Explanation and documentation: `explain-changes`, `project-atlas`
- Completion and recovery: `complete`, `rollback`, `doctor`
- Autonomous execution: `run-phase`, `run-project`

Some skills intentionally inspect the same work from different perspectives.
`brief` is a read-only technical preview, while `feature` creates the binding
specification. `check` operates the application and records evidence, while
`try` tells a human exactly how to experience the change. `audit` examines code
quality rather than product behavior. `explain-changes` gives an exhaustive chat
walkthrough of a proposed or implemented step, feature, or diff. `project-atlas`
creates a local web handbook and project audit with explicit source coverage;
it keeps its findings separate from the workflow's findings ledger.

See the [skill handbook in `USAGE.md`](USAGE.md#skill-handbook) for the scope,
best timing, boundaries, and handoff of every skill.

The following upstream skills are not included:

- `autopilot` — replaced by the local `run-phase` and `run-project` skills,
  which preserve Blueprint's incremental specifications, verification, history,
  and local integration boundaries
- `ci` — project-specific setup, not needed for the initial fork
- `release` — deployment and provider work remain outside the local build loop

The Claude adapter, npm installer, updater, and upstream remote are also intentionally omitted. To use this fork in another project, copy or link the selected skills into that project's `.agents/skills/` directory and keep the fork's state files under that project's `blueprint/` directory.

For a blank greenfield repository, link the skills first and run
`$start-project` before scaffolding. It aligns the product and MVP, recommends a
stack, and requires separate approval before running the scaffold command. Then
run `$onboard` directly. It keeps the approved plan and hands off to `$build-plan`.

See [`USAGE.md`](USAGE.md) for installation and project setup, and
[`FORK.md`](FORK.md) for provenance and maintenance policy.
