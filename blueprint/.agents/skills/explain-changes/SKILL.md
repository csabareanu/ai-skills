---
name: explain-changes
description: "Explain already proposed or implemented code changes thoroughly in chat, including architectural reasoning, alternatives, line-by-line code, execution and data flows, protections, and verification limits. Defaults to the latest implementation step; accepts a named feature, step, commit, or diff. Use when the user invokes $explain-changes or asks for a detailed walkthrough of generated changes. Ordinary implementation summaries, previews of unimplemented features, and full-project web handbooks belong to other workflows."
---

# Explain Changes

Deliver a complete, source-grounded explanation in chat so the developer can
understand and question the change. This is a read-only explanation, not an
implementation, approval checkpoint, quiz, or repair workflow. Do not write an
explanation file unless asked. Do not advance steps, update findings or progress,
commit, or interpret understanding as approval of the implementation.

## Resolve the exact change

Default to the latest implementation step actually produced or proposed in the
conversation. A request for a named feature, step, commit, or supplied diff takes
precedence. Proposed patches count as proposed code; never describe them as
applied or tested without evidence.

Read project instructions and the relevant source. When available, consult
`blueprint/context/current-feature.md`, `project-overview.md`, coding standards,
the selected item in `blueprint/build-plan.md`, and matching archived specs in
`blueprint/history/`. Read only the context needed for this target. Blueprint
state helps identify intent; it does not override what the code actually does.

Use conversation diffs and reliable step checkpoints to establish before/after
boundaries. Check local Git status, staged and unstaged diffs, untracked source,
and relevant history as necessary. A dirty tree is not automatically the latest
step; a feature branch diff can contain many steps. Do not silently broaden a
step request to a whole feature. If multiple boundaries are plausible and the
difference matters, ask one focused question. If only the current code is
available, offer a current-code walkthrough and disclose that the exact change
cannot be reconstructed. Never invent a patch, earlier code, or step history.

For a whole feature, resolve its recorded base or archive/introducing commit.
Where needed, use the declared base, locally recorded default branch, or local
`main`/`master` and its merge base, adding explicitly relevant uncommitted work.
Do not fetch or pull. Record the selected range and any unavailable portion.

For historical work, resolve immutable before/after revisions and read both
versions with read-only Git operations such as `git show <revision>:<path>`.
Read callers, schemas, configuration, dependency manifests/lockfiles, and tests
from the corresponding revision too. Do not combine an old diff with today's
surrounding code. Label any comparison with the current working tree separately.
For a merge commit, establish the comparison parent from the requested intent;
ask when the parent is ambiguous. For an initial commit, identify the absent
before tree explicitly. Report missing historical context instead of borrowing
it silently from HEAD. Do not check out, reset, or stash the user's working tree
to inspect history. For a proposed patch, use its stated base plus the proposal
and distinguish that reconstructed view from files actually present on disk.

Start the explanation by naming the target, its applied/proposed status, source
revision and local changes where available, affected files, and the evidence
used to identify it. Keep this orientation short so the depth goes into teaching.

## Build the explanation

Read [the walkthrough guide](references/walkthrough.md) before composing the
response. Adapt its order to the change while retaining its coverage.

- Explain the motivating problem, prior behavior, intended result, and actual
  behavior. Surface differences between specification and implementation.
- Explain architectural placement, responsibilities, contracts, constraints,
  dependencies, and meaningful alternatives with their tradeoffs.
- Walk through every changed file and every added or modified line, including
  tests and configuration. Explain deletions and their consequences. Include
  the surrounding unchanged code needed to understand the change.
- Trace concrete data and execution through success, failure, and applicable
  concurrent paths. Name the actual functions, types, fields, and boundaries.
- Include a complete worked example for each meaningful feature or flow within
  the selected scope, following consistent synthetic values through populated
  data structures and type transitions. Follow the walkthrough guide's example
  requirements and distinguish source-based illustrations from verified runs.
- Explain protections and their limits, test evidence, remaining uncertainty,
  and issues discovered without repairing them as a side effect.

For decisions, distinguish **documented rationale**, **inferred rationale**, and
**your assessment or alternative**. Point to the supporting spec, source, or
conversation. Never present a likely benefit as proof of the author's motive.
Explain framework behavior only when relevant, using the project's actual
version and authoritative documentation when verification is needed.

## Teach at full depth in chat

Use developed prose, short annotated code excerpts with accurate file and line
references, and diagrams or tables where they clarify relationships. Explain
syntax when needed, but connect it to behavior, intent, and consequences rather
than merely translating each token into English.

Cover all changed lines. You may explain a contiguous unit together when every
line's role is clear; do not hide meaningful lines behind an ellipsis or summarize
away repetitive fields with distinct semantics. Explain formatting-only lines
as a named group. AI-written application code, tests, and configuration receive
the same full line-by-line explanation as human-written code. The exception is
for derived artifacts such as compiled binaries, minified bundles, and
reproducible generated build output: explain their purpose, producer, generating
source/configuration, and observable impact, and disclose the absence of textual
line-level analysis. Do not infer that a file is a derived artifact merely
because Codex created it.

The developer requested exhaustive explanation. Concise coordination messages
and normal short implementation summaries must not shorten the requested
substance. Do not require prediction questions or comprehension tests before
providing it. Follow-up questions can deepen any part of the explanation.

If the complete target exceeds response capacity, use explicitly numbered
parts, with a coverage list of files/line ranges covered and remaining and the
exact next point. Continue across responses when possible; otherwise give a
clear continuation instruction. Never label a partial explanation complete or
replace unfinished detail with a short concluding summary. After a context
reset, re-resolve the source before continuing; disclose drift.

## Evidence and boundaries

Existing test output may be explained without rerunning tests. Separate checks
actually run, earlier evidence with its revision, tests only inspected, and
behavior inferred from source. Run existing focused checks only when useful
and permitted by project instructions; do not install tools or mutate data to
make an explanatory claim. Be explicit when runtime behavior is unverified.

Do not reproduce secrets or sensitive fixture/customer values in excerpts,
diffs, or tool output. Describe their role with redacted or synthetic examples.
Link local source using the environment's file-link convention and identify
historical/deleted line references as such.

At completion, state what was covered and what remains uncertain. If a calling
implementation workflow was paused for this walkthrough, return control to
that checkpoint without marking approval or continuing implementation.
