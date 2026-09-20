---
name: run-project
description: "Build the approved Blueprint roadmap incrementally by sequencing run-phase, with automatic continuation through routine decisions, verified steps, local commits, and merges. Use when the user requests an automatic project or milestone build. Resumes unfinished work, respects deferred scope and user limits, and keeps publication separate. Use run-phase for one feature and implement for manual step review."
---

# run-project - execute a bounded roadmap incrementally

    approved scope -> run-phase -> verify local integration -> next phase
                   -> stop at the agreed boundary

Read the installed sibling `run-phase` skill in full. It owns delegated review,
preflight, prototype decisions, small implementation steps, verification, bounded
repairs, audit, completion, and recovery. Follow its instructions in the current
session; this skill adds only project scope and sequencing. If it is missing,
report the dependency instead of improvising. No parallel feature runners:
the specs, branches, and plans share mutable state.

## Choose a finite scope

Read the approved project plan, ordered build plan, overview, active spec, relevant
archives, and Git status before selecting anything. Use `run-phase`'s recovery
rules before assuming a reset spec or checked box means work is complete.

An explicit request to run the project delegates routine review as described in
`run-phase`. Selecting this skill automatically from a generic coding request
does not grant that authority. State the intended scope and local completion
behavior before starting.

- Honor a named milestone, an explicit set of items, or a stopping item such as
  `/run-project through 4`. Include its sub-features and required earlier work
  only within the authorized boundary; do not silently add prerequisites from
  outside it.
- With no limit, use the remaining committed-to scope in the approved plan.
  Exclude sections/items marked Post-MVP, optional, backlog, or deferred unless
  the user explicitly includes them. A list of ideas is not authorization to
  implement all of them. If milestone intent is ambiguous, resolve that scope
  decision before coding.
- Snapshot the selected top-level IDs and any explicit child limits. Normal
  scope-preserving splits inherit their parent's eligibility. Later additions
  or changes to plan content need authorization; merely appending an unchecked
  checkbox must not extend a running project indefinitely.

Resume an active leaf or pending completion within this scope before starting
anything else, even if it is not the first unchecked item. If it conflicts with
an explicit limit, report that mismatch. Never overwrite an active fix, rollback,
or unrelated feature to get the project loop started.

## Carry scope through interruptions

Pass the project boundary, stopping item, prototype decision, and caller to
`run-phase`; it records them in the active spec's Runner context and preserves
them in the completed archive. Carry those same limits forward to each spec.
Reuse actual user authorization already given for that boundary, including
local merges; do not convert file notes into fresh permission for external work.

On resume, reconcile the current spec, relevant archive, branch, and integration
history. An invocation without a new limit resumes the recorded boundary. Do
not recover it from an arbitrary latest archive or silently expand to the whole
plan. If no relevant context is recoverable, restate a boundary from the current
request and approved plan; ask only when the intended scope is unclear.

An archive and checked item on a feature branch may mean `/complete` has logged
the work but has not merged it. Resume that completion through `run-phase`
before any next feature, including when the final roadmap box is already ticked.
Do not call `/complete` from scratch against its reset stub.

## Sequence phases

For each selected top-level feature, in roadmap order:

1. Re-read the plans, active spec, findings, and Git state. Check dependencies and
   meaningful drift against the recorded scope. Checkbox updates and unchanged
   scope splits do not themselves make the overview stale. Use `run-phase`'s
   overview refresh path if approved product content needs regeneration.
2. Follow `run-phase` for the selected parent (or explicitly selected child),
   including its remaining sub-features. Let it handle the prototype decision
   once, when needed; do not add a second prototype gate here.
3. Advance only when the phase reports local completion and evidence agrees:
   correct items checked, specs archived, product changes integrated on the
   resolved integration branch, and verification passing on that tree. A branch
   commit, a reset spec, or a checkbox alone does not satisfy this boundary.
4. Report the phase outcome, evidence, local commit/merge state, findings, and
   next selected item. Continue automatically within the agreed scope. If a
   phase is blocked, paused, or awaiting authorization, propagate that status
   and stop; do not skip ahead to another item.

If there is no eligible unfinished work and no pending completion, report the
selected scope complete without creating another spec or commit. Reaching a
requested stopping item ends the run even when later roadmap work remains.

## Merge and publication behavior

An explicit request to run this workflow includes local commits and squash
merges after each leaf passes its gates. State this once at startup and pass
the same bounded authority to `run-phase`. Continue through those routine
completion stages without asking again. If the user instead says to ask before
merging, or prohibits commits or merges, honor that narrower policy and pause
only at its boundary after doing the authorized preparation. A generic coding
request or automatic skill selection does not activate this authorization.

Keep results local by default. Defer `/complete`'s optional push prompt to the
project handoff, so declining or omitting publication does not block the next
local feature. If pushing was explicitly requested, follow that request's scope
and timing; report failures and stop for recovery without undoing local completion.
Deployment, provisioning, and destructive data changes need their own authority.
Do not infer any of these from automatic continuation through routine choices.

## Handoff

Report the selected boundary, completed items, archive/commit references, final
verification, remaining findings or evidence gaps, and whether work is local,
pushed, or deployed. Name excluded/deferred work when it remains, so completing
the selected scope is not confused with implementing every roadmap entry.

If interrupted, give the exact phase and stage to resume and the blocker or
missing decision. A locally completed run is complete even if publication was
not requested; a failed requested push is a separate outstanding task. Use the
project's formatting conventions and concise phase updates.

For long projects, keep going while the requested scope remains actionable.
Persist decisions and evidence at each step and the project boundary in each
spec/archive so a context clear does not reset progress. Stop for a material
unresolved product choice, exhausted repair loop, missing required access or
evidence, or an explicit user pause. If an execution/session limit interrupts
the run, save a precise handoff and report it as paused; do not promise a
background process or uninterrupted execution that the environment cannot
provide.
