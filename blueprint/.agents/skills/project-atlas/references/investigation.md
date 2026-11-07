# Investigation and coverage guide

Use this as a coverage lens, not a fixed chapter count. A subsystem can span
chapters; a small project can combine related topics. Explain why a category
does not apply instead of inventing mechanisms to populate it.

## Evidence model

For important claims, distinguish:

- **Implemented:** source location and concrete behavior.
- **Documented intent:** specification, decision record, or explicit conversation.
- **Inferred rationale:** a plausible explanation supported by constraints, not
  a claim about what the original author intended.
- **Observed:** command, environment, result, date, and source snapshot.
- **Unknown or unverified:** missing evidence and the check needed to establish it.
- **Recommendation:** a proposed change, separate from current behavior.

Use source file paths, symbols, line ranges, and the snapshot consistently.
Rendered source references may point to local project files or include safe
annotated excerpts for offline reading. If a repository remote is configured,
immutable source links can be added without publishing anything; do not assume
the reader can access a private remote. Clearly identify old and deleted code.

Do not capture `.env` values, private keys, tokens, customer records, or raw
sensitive command output. Explain configuration names and semantics through
example files or redacted descriptions. A secret file can have an inventory
entry without its contents being copied, fingerprinted, or inspected.

## Product, architecture, and decisions

Establish the real users, capabilities, domain vocabulary, boundaries, and
external systems. Distinguish implemented, planned, disabled, and abandoned
features. Read manifests, entry points, dependency configuration, startup code,
and deployment definitions to reconstruct what actually runs.

Map modules, layers, dependency directions, state ownership, trust boundaries,
and deployment units. Explain the architectural style based on observed
structure; avoid assigning a fashionable label without evidence.

For each meaningful decision, explain its problem and constraints, actual
mechanism, recorded or inferred motivation, alternatives, tradeoffs, and
conditions under which the choice might need revision. Record divergence
between documentation and code. Do not manufacture ADRs as historical fact.

## Data types and persistence

Explain domain entities, DTOs/request shapes, primitives, enums, nullability,
defaults, units, validation, serialization, relationships, and state transitions.
Show where representations differ across browser, API, domain, database,
messages, and third-party systems, and why those transformations exist.

Cover schema and migrations, indexes and uniqueness, foreign keys and deletion,
query scoping, tenant/owner constraints, transactional boundaries, cache keys,
invalidation, retention, and sensitive data lifecycle. Explain how application
checks and database constraints complement or fail to complement each other.

## End-to-end journeys

Inventory meaningful user and system journeys; trace each through concrete
entry points, middleware/policies, validation, business logic, persistence,
events/jobs, external calls, responses, and interface state as applicable.
For each meaningful feature or flow in scope, include a complete, source-grounded
worked example from input to observable output. Follow one consistent set of
realistic synthetic values across its actual execution path; a type catalog or
flow diagram alone does not satisfy this requirement.

State initial conditions and required existing records or configuration. At
each applicable boundary, show the populated data structure with concrete field
values and types, using annotated snapshots or tables. Name the source function
that creates or transforms it, explain what changes and why, and show what the
next function receives. Trace field origins: user input, authenticated identity,
defaults, lookups, derived values, generated IDs, and timestamps. Show parsing,
validation, normalization, nullability, enum mapping, ownership, persistence,
and serialization where they occur.

For example, an implemented web flow might show form values -> request JSON ->
validated DTO -> domain object -> database record -> response JSON -> rendered
UI. Follow only the stages and types actually present, adapting to background,
CLI, or other flows. End with the observable result. Mark omitted unrelated
fields explicitly rather than presenting partial snapshots as complete objects.

Label examples as illustrative/source-traced unless actually executed and
verified; for a verified example, record the command or test, observed result,
and source snapshot. Synthetic IDs and timestamps are illustrative values, not
captured runtime output. Do not invent missing implementation to complete an
example; identify the gap or planned behavior instead. Examples do not authorize
building a separate demo application or running state-changing commands.

Develop the happy path, invalid input, denied access, missing resources,
dependency failure, partial completion, and retries for each relevant flow.
Include background, scheduled, webhook, command-line, and administrative paths
as well as visible screens. Separate asynchronous acceptance from completion.
Use a concrete variation of the same example for a relevant failure path when
it clarifies behavior, showing the rejected data, error, and resulting state.

Diagrams should identify real components and label edges with data, calls,
events, or state changes. Follow each diagram with a worked explanation.

## Concurrency, failure, and protection

Identify shared resources and invariants before discussing mechanisms. Walk
through competing operations in an explicit interleaving: read, decide, write,
commit, publish, and retry as applicable. Consider duplicate requests/messages,
lost updates, overselling, stale UI responses, and cache races where relevant.

Determine actual transaction scope, database isolation, row/advisory locks,
atomic updates, constraints, optimistic version checks, idempotency storage and
expiry, ordering, and queue delivery semantics. Do not infer exactly-once work
from a queue or duplicate prevention from a transaction alone.

Trace crash windows, rollback boundaries, external side effects, outbox or
compensating actions if present, timeout budgets, retry/backoff, dead letters,
fallback behavior, and recovery. Explain whether a fallback preserves the
contract or returns degraded/stale results. Name absent mechanisms and risks;
do not recommend every possible mechanism as a universal requirement.

## Security and operations

Trace identity, session/token handling, authorization at each boundary,
ownership/tenant scoping, input/output trust, secret handling, file access,
dependency exposure, rate limits, and auditability as relevant. Source review
does not establish production configuration or penetration-test results.

Explain environments, configuration, startup/build/release commands,
infrastructure, health checks, logging, metrics, alerting, backup/restore,
rollback, and incident diagnosis where implemented. Note absent operational
evidence. Do not execute deployment, migration, or recovery instructions as
part of documentation generation.

Explain important performance characteristics with actual query/call patterns,
pagination, boundedness, caching, background work, and scaling constraints.
Separate complexity estimates and likely bottlenecks from measured behavior.

## Code and test walkthroughs

Organize actual code by responsibility and execution flow. For each substantive
unit, explain its contract, callers, dependencies, line-level logic, branches,
side effects, errors, and design rationale. Teach relevant language/framework
concepts in place, using the repository's versions. Configuration and scripts
need the same attention as application functions when they affect behavior.

For tests, explain fixtures, factories, mocks, assertion meaning, boundary
coverage, and limits. Distinguish unit, integration, end-to-end, and concurrency
evidence. Document skipped/disabled tests and meaningful untested paths.

The coverage ledger must link all relevant files to these explanations. Do
not substitute an automatically generated API reference for the walkthrough.

## Findings and completion

Keep atlas-local IDs, such as `AT-001`, stable during updates. For every finding,
give its category (confirmed defect, unverified risk, tradeoff, or documentation
gap), source snapshot/location, preconditions, consequence, evidence, confidence,
priority and rationale, bounded recommendation, and validation still required.
Use concrete broken contracts or observable paths to justify high severity.

Before completion, compare the latest inventory to coverage rows and chapter
anchors. Check cross-cutting claims against every applicable flow. Inspect
representative detailed pages as well as the index; a chapter title alone does
not count as explanation. Confirm each meaningful feature or flow has its worked
example with populated data transitions in both manuscript and HTML. Report the
number of files at each coverage status, excluded directory boundaries,
unverified guarantees, and unresolved findings.
Distinguish a fully authored handbook from a fully verified running system.
