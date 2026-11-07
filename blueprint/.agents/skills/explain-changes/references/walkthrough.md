# Walkthrough guide

Use this to build a coherent explanation, not as a questionnaire or a fixed
outline that forces irrelevant topics into a small change.

## Problem and architecture

Develop the before/after story with a concrete input and observable result.
Explain the relevant domain concept before relying on its terminology. Locate
the change within the application's layers and explain why each responsibility
lives where it does: interface, validation, policy, domain/service, persistence,
background work, or external boundary as applicable.

For each meaningful decision, establish the constraint, chosen mechanism,
reason supported by evidence, a plausible alternative, and the cost of the
choice. Identify inference explicitly. Explain what would make a different
choice preferable; avoid pretending every project requires the same pattern.

## Annotated code

For each changed file:

1. State its responsibility and callers/consumers.
2. Show manageable, correctly attributed code excerpts in execution or
   dependency order. Cover every changed line and relevant unchanged context.
3. Explain each line's operation, inputs, outputs, side effects, and reason for
   existing. Explain language/framework constructs at the depth needed to
   understand their consequences.
4. Explain imports, declarations, types, nullability, default values, branches,
   async boundaries, return values, and errors when present. Connect these to
   actual call sites rather than explaining a function in isolation.
5. Explain deleted/replaced code using the old revision's line numbers and why
   the new behavior differs. Treat migrations, constraints, configuration, and
   test assertions as behavior-bearing material too.

Avoid enormous pasted files followed by a shallow recap. Pair small excerpts
with their full explanation. Do not invent line numbers for conversation-only
patches; use patch-relative labels and say so.

## Execution and data

For each meaningful feature or flow within the selected scope, include a
complete, source-grounded worked example from entry point to observable result.
Follow one consistent set of realistic synthetic values through the actual
execution path. A list of types or a diagram alone does not satisfy this
requirement.

At each applicable boundary, show the populated data structure with concrete
field values and their types, using annotated snapshots or tables. Name the
actual source function that creates or transforms it, explain what changes and
why, and show what the next function receives. Trace field origins: user input,
authenticated identity, defaults, lookups, derived values, generated IDs, and
timestamps. Make parsing, validation, normalization, nullability, enum mapping,
ownership checks, persistence, and serialization visible where they occur.

For example, an implemented web flow might show form values -> request JSON ->
validated DTO -> domain object -> database record -> response JSON -> rendered
UI. Use only the stages and types that actually exist; for a smaller step,
trace its real inputs and outputs without expanding to the whole feature.
State initial conditions, required existing records or configuration, and the
final observable result so the example is understandable end to end. Mark any
omitted unrelated fields explicitly rather than presenting partial snapshots
as complete objects.

Label examples as illustrative/source-traced unless actually executed and
verified; for a verified example, name the command or test and observed result.
Synthetic IDs and timestamps are illustrative values, not captured runtime
output. Never invent missing implementation to make an example appear to work;
identify the gap or proposed behavior instead. A worked example does not require
building a separate demo application or mutating data to execute it.

Then trace applicable failure paths: invalid input, denied access, absent data,
dependency failure, cancellation, partial work, and retry. Identify where errors
are caught, propagated, logged, or shown, and what state survives a failure.
Use a concrete variation of the same example for a relevant failure path when
it clarifies behavior, showing the rejected data, error, and resulting state.

For concurrency-sensitive changes, describe two interleaved operations and
the exact invariant at risk. Explain actual transaction scope, isolation,
locks, constraints, compare-and-swap, uniqueness, idempotency keys, or ordering
used. A transaction alone does not prove that duplicates or lost updates are
prevented. Say when a protection is absent, only assumed, or outside this step.
Apply the same care to asynchronous UI races and stale responses when relevant.

## Evidence and critique

Explain test setup and each meaningful assertion: the contract it exercises,
why it can fail for the wrong implementation, and what it cannot establish.
Distinguish mocks from integration evidence and sequential tests from evidence
about concurrency. Passing tests are not proof of every described guarantee.

Present confirmed defects separately from suspected risks and design tradeoffs.
Name the source location, trigger, consequence, evidence, and missing validation
where applicable. Explain why the current design is reasonable where evidence
supports it, but do not rationalize an error to make generated work look sound.

Finish only after checking the target's file list and changed lines against
the explanation. Identify uncovered material explicitly when incomplete.
