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

Trace one realistic successful operation from entry point to observable result.
Track the changing data shape: field names/types, parsing, validation,
normalization, ownership checks, transformations, persistence, serialization,
and rendering or delivery. Explain who owns each decision and why the next
layer receives that representation.

Then trace applicable failure paths: invalid input, denied access, absent data,
dependency failure, cancellation, partial work, and retry. Identify where errors
are caught, propagated, logged, or shown, and what state survives a failure.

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
