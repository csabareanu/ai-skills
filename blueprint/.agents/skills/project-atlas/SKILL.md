---
name: project-atlas
description: "Generate or update a comprehensive, source-grounded local web handbook and project audit, covering architecture and decision rationale, data models and flows, code walkthroughs, concurrency and failure protections, operations, tests, and findings. Use when the user invokes $project-atlas or requests a complete browsable explanation or technical book about a repository. A latest-step chat walkthrough belongs to explain-changes; an ordinary code quality review belongs to audit."
---

# Project Atlas

Build a readable technical book about the actual project, with a distinct audit
of what the evidence supports and where protections or understanding are
missing. Favor completeness of explanation over brevity. Multiple linked pages
and multiple work sessions are expected when the repository requires them.

## Establish source, scope, and destination

Read project instructions, inspect the stack and repository structure, and
consult relevant Blueprint plans, overview, standards, feature history, and
existing findings when available. Plans explain intended design; source and
runtime evidence establish implemented behavior. Do not substitute a plan
recap for repository inspection. This skill also works without Blueprint state.

The default scope is the entire project-owned repository: application code,
tests, migrations/schema, configuration, scripts, infrastructure, and relevant
documentation. Inventory generated/vendored/dependency files separately rather
than explaining their internals line by line. Include their interfaces, versions,
and operational effects where they matter. Honor explicit narrower scope and
identify the resulting atlas as scoped, not a full-project audit.

Announce the scope, excluded material, intended chapters, and output path before
writing. Use an existing requested destination, otherwise
`blueprint/docs/project-atlas/` inside the consuming project. Keep outputs outside
the shared or symlinked skill directory. Do not overwrite unrelated files or
handwritten documentation. If the proposed destination conflicts, choose a new
non-conflicting directory and report it, or ask when the user's chosen path
cannot safely be used.

Create or update only atlas artifacts. Reading application code does not
authorize repairs, workflow state changes, dependency installation, migrations,
commits, publication, or deployment. Do not silently invoke `audit`, whose
findings ledger has separate workflow effects. Atlas findings stay in the atlas
unless the user requests their integration with that ledger.

## Inventory and preserve coverage

Resolve the atlas output directory before taking the source inventory or
snapshot. Exclude that entire directory (manuscript, site, assets, configuration,
and build records) from application-source coverage, source fingerprints, and
tracked/untracked drift checks. Record its resolved project-relative path as
an explicit output exclusion in the manifest. Apply the same exclusion on
resume and to previously recorded atlas output directories. Do not infer source
drift merely from an unfiltered dirty Git status. Validate the excluded atlas
artifacts separately as documentation output; never add them as unexplained
application files. Other project-owned documentation remains in source scope.

Maintain `manifest.md` with the scope, output layout, source revision, dirty and
untracked source state, generation date, evidence conventions, exclusions, and
continuation point. Record content fingerprints for examined files when dirty
or non-Git sources require them; a HEAD SHA alone cannot identify local edits.
Never embed secret values or secret-file contents to identify a snapshot.

Maintain `coverage.md` with a row for every relevant project-owned source,
configuration, test, and documentation file. Give each row its source path,
subsystem, status (`pending`, `inspected`, `explained`, `verified`, `excluded`,
or `stale`), chapter/anchor, evidence, and remaining work or exclusion reason.
`inspected` means read, `explained` means the relevant code has a substantive
walkthrough, and `verified` additionally names the specific observed check and
contract; it never means the whole file is proven correct. Excluded generated
trees can use directory rows with explicit boundaries. Keep subsystem-level
coverage for architecture, flows, and cross-cutting guarantees as well.

Coverage must be driven by a fresh inventory, not just existing findings or
the list of already written chapters. Do not claim completeness while relevant
files or guarantees remain pending, only inspected, stale, or unexplained.

## Inspect and author the handbook

Read [the investigation and coverage guide](references/investigation.md), then
inspect and explain the project in coherent subsystem batches. Read source
beyond isolated search matches and follow important calls across boundaries.
Do not stop after an inventory or skeleton when the request authorizes the
complete atlas. Keep meaningful progress updates while continuing the work.

Write the maintained manuscript as linked Markdown chapters under `chapters/`.
Produce the local HTML reading edition under `site/`, starting at
`site/index.html`. Keep the full explanations in both editions; HTML is a
reading edition of the manuscript, not a second abbreviated account. Changes
to explanations go into Markdown first, followed by regenerating affected HTML.

For the reading edition, read [the presentation guide](references/presentation.md)
and [the build contract](references/building.md). Use
`scripts/build_site.py` to render the manuscript through the bundled chapter
shell and stylesheet. Choose chapter and page
boundaries from the project's complexity. Avoid a single enormous page when
separate pages would make the explanation easier to navigate.

Explain mechanisms in prose and walk through actual code at line level. Cover
each project-owned function, class, module, configuration section, schema, and
test's purpose, behavior, relationships, and reason for existing. For substantive
code, pair source excerpts with line-level explanations of its logic; preserve
distinct branches, invariants, side effects, and field semantics. Group purely
mechanical repetition explicitly, naming its members and any differences rather
than silently omitting files. Make it possible to trace every coverage row to
the relevant explanation. Do not use pasted source or a symbol catalog as a
substitute for explanation.

Include a complete worked example for each meaningful feature or flow in scope,
following consistent synthetic values through populated data structures and
type transitions as required by the investigation guide. Keep these examples
in both reading editions and distinguish source-based illustrations from
examples actually executed and verified.

Separate documented rationale, inferred rationale, recommendations, and
unknowns throughout. Explain meaningful alternatives and tradeoffs without
inventing historical decisions. State absent protections plainly; do not make
the handbook describe an idealized system that the repository does not have.

## Evidence and audit

For findings, record a stable atlas-local ID, source location and snapshot,
trigger/preconditions, consequence, severity with justification, confidence,
supporting evidence, missing checks, and a bounded suggested remedy. Separate
confirmed defects, unverified risks, design tradeoffs, and documentation gaps.
Do not assign Blueprint ledger IDs, close its findings, or imply that the atlas
is a substitute for its completion gate.

Use available, relevant project checks when their side effects are understood
and permitted. Do not install tools, use production data, or run state-changing
commands merely to complete coverage. Inspect commands before running them.
Separate source analysis, tests inspected, recorded historical results, checks
run now, and observed runtime behavior. Verification unavailable in this
environment remains explicitly unavailable, not passed.

Use authoritative documentation when needed to verify external mechanisms,
version-sensitive guarantees, or niche claims; use the project's actual
versions and cite sources beside those claims. Repository evidence remains
the authority for how this particular application uses those mechanisms.
Redact secrets and sensitive data from excerpts, rendered pages, indexes,
evidence, and command output. Use synthetic examples for walkthroughs.

## Resume, verify, and hand off

When updating an atlas, read its manifest and coverage first. Compare the
current source to the recorded snapshot; mark changed files and affected
callers, flows, diagrams, and claims stale. Reinspect their dependencies before
regenerating their pages. Preserve stable finding IDs and useful anchors; do
not overwrite unrelated artifacts. Label historical findings by their snapshot
until re-examined. If source changes during generation, resolve the drift or
label the affected coverage stale rather than presenting a mixed snapshot as
current.

Verify the HTML edition against the presentation guide, manuscript, inventory,
and evidence. A good-looking index does not establish content completeness.
Do not mark the atlas complete if it contains unfinished chapters, placeholders,
unexplained material, stale claims, or unreported verification limitations.
Completed documentation can still explicitly report unavailable runtime checks;
it must not claim those guarantees were verified.

If work must span sessions, persist the exact remaining coverage and next task
in the manifest. Continue as far as permitted rather than shortening unfinished
sections. Report partial status honestly and resume from the manifest next time.

End with the entry-page link, source snapshot, coverage and verification status,
important findings, limitations, files generated, checks run, commit status,
and next smallest useful action. Keep the chat handoff concise; the full
explanation belongs in the handbook. Publishing requires its own authorization.
