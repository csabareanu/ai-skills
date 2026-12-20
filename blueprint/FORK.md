# Fork policy

This directory is an independent local fork of Brad Traversy's AI Coding Blueprint.

## Provenance

- Upstream: <https://github.com/bradtraversy/ai-blueprint>
- Website: <https://ai-blueprint.dev/>
- Baseline commit: `8bcd450da903795e5df0a651c92445e7084b3761`
- Baseline commit date: 2026-08-01
- License: MIT; the upstream `LICENSE` is retained here.

## Independence

This fork has no upstream Git remote, automatic updater, npm installer, or Claude adapter. Changes are made deliberately in this repository. Upstream updates may be reviewed manually, but they must not overwrite local decisions or silently reintroduce deferred skills.

The five general-purpose Codex skills installed outside this repository remain independent too: `engineering-coach`, `knowledge-curator`, `laravel-mentor`, `learning-lab`, and `software-architecture-professor`.

## Current curation

Twenty-four workflow skills are included. The fork supports two deliberate modes:

- The manual loop exposes feature understanding, specification, incremental
  implementation, evidence, human review, quality review, and completion as
  separate checkpoints.
- `run-phase` and `run-project` automate one feature or a bounded roadmap while
  preserving those small specifications, checks, archives, and local integration
  boundaries. They default routine decisions to the model's recommendation and
  stop when meaningful human input or required access is unavailable. Missing
  authority for optional publication does not stop local completion.

The local runners replace the upstream `autopilot`; they do not make publishing
implicit. `ci` remains project-specific, and `release` remains outside the local
workflow because deployment and provider actions require their own scope and
authorization.

Read-only skills such as `brief`, `status`, `try`, and `doctor` are deliberately
retained as distinct control surfaces. They may read overlapping state, but they
answer different questions: technical preview, current progress, human review
instructions, and installation health.

The locally authored `explain-changes` and `project-atlas` extend understanding
without changing the build loop. The former explains selected changes in chat;
the latter writes a detailed local web handbook and evidence-based project
audit. Atlas artifacts belong to the consuming project and do not alter the
workflow findings ledger or completion gates.

The locally authored `vision` skill works independently at any stage. It
preserves strategic reasoning and alternatives in the consuming project's
optional `blueprint/vision/` directory. Only the approved plans define build
scope. Vision records have no required setup, synchronization or review gate.

## State ownership

`project-plan.md`, `build-plan.md`, `context/`, and `history/` are workflow state owned by each consuming project. Treat the files copied here as starter templates and do not use one project's active feature or findings as another project's context.
