---
name: run-phase
description: "Build or resume one planned Blueprint feature through specification, incremental implementation, verification, local commits, and merges, including its sub-features. Use when the user requests automatic continuation through a whole feature with sensible defaults. Run-project sequences several features; implement retains manual step review."
---

# run-phase - finish one planned feature incrementally

    selected feature -> spec -> small verified steps -> review -> complete
                      -> repeat for its remaining sub-features -> stop

## Scope and invocation

Accept a build-plan number or unambiguous name: `/run-phase 4` or
`$run-phase "Authentication"`. A parent such as `4` includes its remaining
children (`4a`, `4b`, ...); an explicit child such as `4b` includes only that
child. Each leaf still gets its own spec, branch, archive, and completion.
Splitting the selected feature does not shrink the requested scope to its first
child. Never advance into the next top-level feature from this skill.

With no target, resume the active feature or pending completion first. Recover
its enclosing phase from the recorded runner context; if none exists, resume
only the active spec's item. With no unfinished work, choose the first unchecked
top-level feature in the current milestone, excluding deferred/optional work
unless requested. Check for pending completion before reporting a no-op.
An unknown, ambiguous, or completed explicit target is not a new-feature request.
Report it without adding scope or rebuilding it.

## Read the workflow and establish authority

Read the consuming project's instructions, `blueprint/context/ai-interaction.md`,
the two plans, overview, current spec, coding standards, and findings ledger.
Read the installed sibling `feature`, `implement`, and `complete` skills in full
before their stages, including the references they require. Load `check`,
`audit`, `overview`, and `prototype` when their stage is needed. These are
instructions to follow, not shell commands or an assumed skill-invocation API.
If a required skill is unavailable, report the missing dependency before that
stage; do not invent its workflow.

An explicit runner request, or an equivalent request to build automatically,
delegates routine spec and step review to the model for the selected scope.
Automatic discovery of this skill alone is not that authorization. Honor a
user's request for manual review and any narrower limits they give.

Within that delegation, the runner replaces `/feature`'s routine spec and
scope-preserving split pauses, `/implement`'s per-step approval and Continue
prompts, and the handoff pause before `/complete`. Review the spec and each diff,
report evidence, and continue; call this model review, never user approval.
Qualify the spec's Build loop accordingly: model review applies while a runner
is active; direct `/implement` use restores manual review. Higher-priority
instructions still apply.

Choose and briefly record sound defaults for in-scope implementation details,
scope-preserving splits, and unspecified details consistent with the plan.
Introducing the behavior promised by the feature is authorized; changing an
accepted requirement, shared contract, stack, or scope is not a routine default.
Stop only when a material decision cannot be resolved from the user's intent.

An explicit request to run this workflow authorizes its normal local lifecycle:
feature branches, verified work commits, and squash merges into the integration
branch for the selected scope. Announce this at the start and continue without
separate local-completion prompts. This is the documented runner workflow; it
replaces `/complete`'s routine merge prompt within that boundary. Skip optional
step commits by default. A user's narrower instruction, such as "ask before
merging" or "leave it on the feature branch", takes precedence. Prepare the
verified work before pausing at that requested boundary, and reuse any actual
permission already given. Never treat automatic skill discovery as consent.

Pushing, deployment, provisioning, and destructive data operations require their
own authority; keep results local unless requested. Never default to accepting a
risk finding or expanding product scope. Routine local details and design choices
consistent with the approved plan should not trigger permission prompts.

## Preflight and recovery

Inspect Git status (including untracked files), branch, diff, recent history, and
relevant feature archives, including matching local feature branches when the
current branch has no active spec. Resolve the integration branch from project
instructions or local Git evidence without fetching; do not silently change
`/complete`'s target to a guessed branch. Check for an unfinished merge first.
Stop on conflicting work, uncertain ownership, or an unresolved Git operation;
do not auto-stash, reset, overwrite, or force a branch switch.

Allow attributable work from this feature, including an uncommitted spec on the
integration branch before `/implement` branches. Unrelated changes must not enter
the feature branch or `/complete`'s commit. A matching branch name alone does
not establish ownership. Reject a conflicting active feature, fix, or rollback;
these runners operate on planned features.

Plans must be substantive and trackable, with no blocking contradictions. Route
missing plans to `/project-plan` or `/build-plan`, and missing project setup to
`/onboard`. Check overview freshness by content, not timestamps: ticking a box or
splitting a feature without changing its scope does not invalidate the product
model. Use `/overview` to refresh an absent or materially stale overview from
already-approved plans when safe; stop if that requires a user-owned plan change.
Check prerequisites before starting a later explicitly selected item.

Recover the next stage from evidence:

| Observed state | Resume action |
| --- | --- |
| Matching active spec with unchecked steps | Inspect existing code, then build the first genuinely unfinished step. |
| Matching active spec with all steps checked | Revalidate and review, then complete. |
| Spec reset, archive/checkbox/logging changes on the feature branch but not integrated | Resume unfinished completion using the archived spec and Git evidence, even though the active spec is now a stub. |
| Completed archive, checked item, and corresponding product changes on the integration branch | That leaf is locally complete; select another leaf only within the phase boundary. |
| No active or pending work | Spec the selected pending feature, or report no eligible work. |

`/complete` resets the active spec before committing and merging. In that window,
do not invoke its fresh-start preflight against the stub, recreate the spec,
overwrite the archive, or start the next feature. Validate against the archived
spec, check which logging and commit steps already happened, and execute only
the remaining completion stages. If the interruption left inconsistent or
ambiguous artifacts, stop and report them.

A checkbox or archive on an unmerged branch is not completion. Squash merges
also do not make the feature commit an ancestor of the integration branch:
verify the archive, completion commit, and product diff there. Recheck runtime
criteria if their evidence is missing or the code changed.

## Prepare or resume a leaf

Before drafting a UI spec or doing its first implementation, reuse prototypes,
design references, an established app theme, or a recorded choice to skip
prototyping. Directory existence alone is insufficient: inspect the referenced
theme and screens.
If visual direction would benefit from prototyping, follow `/prototype` to
propose the theme and key screens from the approved plan, present the proposal,
and continue under delegated review. The runner request covers this routine
prototype decision and plan pause too. Record the model's choice and rationale;
ask only when a consequential design requirement cannot be inferred, or the user
reserved visual approval. Direct `/prototype` use retains its approval gate.
Do not ask again merely because `/complete` removed consumed prototypes. Skip
this for headless work. Missing references for an explicit design-replication
requirement remain blocking even if general prototyping was declined.

State the selected phase boundary, current leaf, integration branch, and review
mode before editing. Preserve a matching spec and its completed steps. Otherwise
follow `/feature` to split if necessary, draft, and critique the next leaf's spec.
When new prototypes were created, link them and include the token-porting step
per `/feature` before implementing, updating an unstarted UI spec if necessary.
Continue after model review when it faithfully implements the approved scope.
Do not use `/feature`'s new-feature intake from a runner.

Keep concise **Runner context** notes inside the current spec's Notes for the AI:
the selected phase, caller (`run-phase` or `run-project`), bounded project targets
and stopping point when applicable, integration branch, prototype decision, and
decisions made by the model. Update evidence alongside the relevant steps and
carry the context to the next leaf. `/complete` preserves it in the archive.
These notes support recovery; they are not a substitute for actual user
authorization in the conversation and do not extend it to later work.

## Implement and verify incrementally

Follow `/implement` one build step at a time under the delegated review mode:

1. Create or resume the verified feature branch. Implement only the current step
   and inspect its incremental diff, including untracked files. Keep the step
   diff distinct from accumulated uncommitted work; take a baseline before each
   step rather than making checkpoint commits solely to separate diffs.
2. Review correctness and scope, then run focused checks and the exact declared
   `Verify` command, or the documented build and configured tests. Preserve the
   testing rules in `/implement`; do not install a runner as a side effect.
3. Follow `/check` for behavioral criteria using the actual app, CLI, or API.
   If required evidence cannot be obtained, leave the step incomplete and report
   the gap. A skipped check or a plausible code reading is not a pass.
4. Record the result, exact commands, and evidence paths; check off a step only
   after its criteria pass and its diff has been reviewed. Report a concise
   result and continue without the routine choice menu.

For a failed check, record the attempt in the spec, diagnose, and attempt an
in-scope repair. Preserve that attempt count on resume. After three failed
repair-and-verification attempts at the same blocker (or a stricter project
limit), stop with the attempts and remaining cause. Missing access, unavailable
evidence, or a needed scope decision should stop sooner. Do not weaken tests,
skip criteria, or install tools just to get past a gate.

## Review findings and complete each leaf

Run `/audit current` before completion because step review is delegated. Review
the full feature diff, including checkpoint commits and working-tree changes.
Existing P0/P1 findings are repair/review work, not an automatic preflight exit:
record in-scope `open` repairs as steps, verify them, and mark them `fixed`.
Send `fixed` entries through a fresh audit pass; do not blindly repair them again.
Only that review can mark them `closed` or invalidate a finding with evidence.
Use the same bounded repair loop. Out-of-scope blockers require a user decision;
never set `accepted` on their behalf. Preserve unresolved lower-priority findings.

When all criteria pass and blocking findings are resolved, present the completion
packet and follow `/complete` for logging, archiving, the local work commit, and
the authorized squash merge. Inspect its exact staged scope before committing.
Check prototype cleanup against remaining references; do not delete unconsumed
screens required by later leaves. Honor existing merge authorization or pause
only at a boundary the user reserved. Resolve mechanical merge conflicts when
the intended result follows unambiguously from the approved spec, then verify
the result; stop for competing product behavior or uncertain ownership. Never
force a merge or discard work to finish the run. Unlike `/complete`'s normal
cleanup, retain a merged feature branch unless its deletion is authorized.
Optional branch cleanup must not block continuation after verified integration.

After a local merge, inspect Git and run the declared verification on the
integrated tree before advancing. If it fails, stop and report the integration
failure. In runner mode, defer `/complete`'s optional push prompt to the final
handoff: without an explicit push request, leave the result local and continue
within the authorized phase. When a push was requested and failed, report it
separately from local completion and stop for recovery.

Re-read state after every leaf. Continue with the next unfinished child of the
selected phase only after the preceding leaf is integrated. Stop when the
selected leaf or every child of the selected parent is locally complete. Pass
control back to `run-project` only when it is the caller.

## Handoff

Report **locally complete**, **awaiting merge approval**, **blocked**, or
**paused**, based on the observed state. Name the scope completed, current
branch, archives and commits, checks/evidence, findings and remaining risks,
publication status, and the exact resume target if unfinished. Completion means
the selected scope is verified and integrated locally; it does not imply it was
pushed or deployed. Follow the project's formatting conventions and keep step
updates brief.
