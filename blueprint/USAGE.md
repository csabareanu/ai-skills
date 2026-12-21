# Using the Local Blueprint Skills

This `blueprint/` directory is the source of truth for a personal, Codex-only
Blueprint fork. Reuse its workflow instructions across projects, but keep every
project's plans, context, findings, and history independent.

The central rule is:

> Share skill behavior. Never share project state.

Codex loads repository skills from `.agents/skills/` and supports symlinked
skill folders. Invoke a skill explicitly with `$skill-name`, or let Codex select
one when the request matches its description. See the
[official OpenAI skill documentation](https://learn.chatgpt.com/docs/build-skills).

## Skill handbook

Blueprint's skills are small workflow roles, not synonyms for general coding.
Several deliberately read the same plans or specification, but they differ in
what they produce and what they are allowed to change. Choose the skill by the
decision you are making, not merely by the files it reads.

### Project entry

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$start-project` | The repository is blank or nearly blank and the product and stack still need to be chosen. | Discovers the project intent, users, critical journey, MVP, non-goals, and technology constraints. It recommends a stack, writes the approved project plan, and requires separate approval for the exact scaffold command. It hands the scaffolded project to `$onboard`; use `$onboard` directly when the application already exists. |
| `$onboard` | The application is freshly scaffolded or still early enough that there is little meaningful shipped behavior. | Initializes missing Blueprint files, preserves approved plans and creates or adapts `AGENTS.md`. Compares actual commands and stack with the plan, tunes conventions and asks about Git visibility. Hands off to `$project-plan` for discovery, `$build-plan` for an approved product plan or `$overview` when both plans are approved. |
| `$adopt` | Blueprint is being added to an existing application with meaningful code or shipped behavior. | Surveys the repository, interviews for product intent, creates plans that distinguish completed from remaining work, and aligns commands and standards with reality. It replaces the new-project planning sequence and hands the reconciled plans to `$overview`. |

### Planning and shared context

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| [`$vision`](#project-vision) | You want to explore long-term opportunities, recall a decision or review strategic direction. | Works independently at any stage. Discusses ideas by default, saves curated notes on request and proposes handoffs for planning or research. |
| `$project-plan` | A fresh or scaffolded project needs its first product-level plan. | Runs an adaptive product and technology-fit interview, separates confirmed decisions from recommendations and open questions, and writes only after approval. It defines what and why, not implementation order, and hands off to `$build-plan`. Use `$start-project` if scaffolding has not happened and `$adopt` for brownfield work. |
| `$build-plan` | An approved project plan needs to become an implementation roadmap. | Converts MVP scope into an ordered, numbered checklist of feature outcomes and asks for approval before writing it. It defines sequencing without expanding the product direction or writing feature-level implementation steps. It hands off to `$overview`. |
| `$overview` | The plans are ready or have materially changed and Codex needs an up-to-date operational model of the project. | Validates the two user-owned plans, normalizes them when necessary, and generates `project-overview.md` as the AI-facing source of truth for architecture, data, routes, flows, and conventions. Before the first UI implementation, it should surface the `$prototype` decision rather than letting visual design happen accidentally. |
| `$status` | You need to resume after a break, understand progress, or know the exact next action. | Read-only. Reports roadmap progress, current spec steps, findings, overview freshness, Git state, and workflow drift. It diagnoses project position, not installation health; use `$doctor` when the Blueprint setup itself may be wrong. |

### Before implementation

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$prototype` | A UI-facing project or feature needs its visual direction explored before production components are built. | Proposes the screens and visual questions first, then creates throwaway static HTML/CSS mockups with shared theme tokens after approval. Run it after `$overview` and before the first UI `$feature`. The mockups guide production work but are not production code. |
| `$brief` | You want to understand a planned feature before committing to its specification. | Read-only. Explains the feature's purpose, dependencies, likely files and areas, expected modifications, technical approach, size, possible split, risks, and blockers from the build plan and overview. These are non-binding predictions: `$feature` makes the final implementation decisions and writes the spec. |
| `$feature` | A roadmap item is ready to become buildable work. | Selects the requested or next unchecked feature, sizes and splits it when necessary, writes small observable steps to `current-feature.md`, and red-teams the draft before review. It may propose a new roadmap item but never silently expands scope. It plans the work; `$implement` performs it, while `$run-phase` can carry the whole feature automatically. |
| `$fix` | A bug or small requested change is not represented in the build plan. | Writes a short `Type: Fix` specification so unplanned work receives the same incremental implementation, evidence, history, and completion discipline as a planned feature. Product capabilities large enough for the roadmap belong in `$feature`. |

### Build, evidence, and quality

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$implement` | An approved feature, fix, or rollback spec should be built with human review between small steps. | Creates the matching branch, implements one reviewable step at a time, explains the diff, runs focused checks, and offers optional branch checkpoint commits. It does not archive, merge, or push; those are completion decisions. Use `$run-phase` instead when the whole feature should continue automatically. |
| `$check` | The running behavior must be proven against the spec's observable done-whens. | Operates the real browser, CLI, server, API, or library and records pass, fail, or unverifiable evidence. It may run existing tests as supporting evidence but does not infer behavior from source code. It never edits; failures return to `$implement`. |
| `$try` | You want a practical human walkthrough of the active or most recently completed change. | Read-only and non-operating. Converts the spec and project commands into exact start, open, do, expect, and watch-for instructions. Unlike `$check`, it equips the developer to perform the review rather than performing it for them, and it can reconstruct a guide from archived work. |
| `$audit` | Code quality, maintainability, security, performance, test gaps, dead code, duplication, or standards drift need review. | Reviews the active change, selected paths, changed files, or the project and records durable findings in `findings.md`. It evaluates implementation quality rather than runtime acceptance. Serious unresolved findings block completion; repairs return through the appropriate spec and implementation loop. |
| `$tests` | The project has no suitable unit-test setup or its test commands and conventions need normalization. | Reuses the existing runner when possible or, with the required approval, installs the stack-native runner, adds a small example test, records commands, and verifies the setup. It establishes testing infrastructure; it does not replace feature-specific tests or `$check` acceptance evidence. |

### Explanation and project documentation

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$explain-changes` | You want a full explanation of the latest generated step or a named feature, step, commit, or diff. | Read-only. Explains the change in chat, including architectural rationale and alternatives, every changed line, execution and data flows, protections, tests, and uncertainty. Identifies the exact target and distinguishes proposed from applied code. It does not approve work, advance steps, repair code, or create documentation files by default. |
| `$project-atlas` | You want a complete browsable technical handbook and audit of the project, or an update to an existing one. | Writes only atlas artifacts, by default under `blueprint/docs/project-atlas/` in the consuming project. Maintains Markdown chapters and a local HTML reading edition, source snapshot, file/subsystem coverage, and separate audit findings. Covers architecture, code, data, concurrency, failures, security, tests, and operations without changing application code or the workflow findings ledger. |

### Completion, reversal, and health

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$complete` | The current feature, fix, or rollback is implemented and reviewed. | Runs the final safety pass, archives the spec, updates roadmap state when applicable, clears `current-feature.md`, and creates the work-level commit. A manual completion asks explicitly before the squash merge and asks separately before pushing `main`; publication is never implied by implementation approval. |
| `$rollback` | A previously completed feature must be removed without erasing its history. | Finds the archived specification and exact squashed commit, analyzes later dependencies, and writes a guarded rollback spec for review. It does not reverse code itself. `$implement` applies the protected reverse patch, and `$complete` archives the rollback and updates roadmap state. |
| `$doctor` | Blueprint discovery, adapters, commands, state files, plan shape, ignore rules, or workflow health may be broken or stale. | Read-only. Audits the installation and reports ordered repairs without changing the project. It answers whether Blueprint is healthy; `$status` answers where product work currently stands. |

### Autonomous execution

| Skill | Use it when | Scope, boundary, and handoff |
| --- | --- | --- |
| `$run-phase` | One planned roadmap phase should be built with sensible defaults. Selecting a parent includes its remaining children; selecting an explicit child such as `4b` limits the run to that child. | Orchestrates `$feature`, incremental implementation, evidence, audit, completion, local commits, and local merges. It resumes partial work and defaults routine questions to the model's recommendation, but stops for material product ambiguity, unsafe assumptions, or required access it does not have. Lack of optional push or deployment authority does not stop local completion. Successfully merged feature branches are retained unless branch deletion was also authorized. |
| `$run-project` | An approved milestone or roadmap should be built incrementally from its current state to its defined endpoint. | Repeatedly selects and runs phases, verifies local integration between them, and resumes interrupted work. It respects the requested boundary and excludes deferred or Post-MVP scope unless explicitly included. Large work remains a sequence of small verified changes; publication and deployment stay separate. |

### Choosing between related skills

| Decision | Choose |
| --- | --- |
| Revisit the original ambition or resume the current delivery step? | `$vision` for direction and rationale, `$status` for build progress. |
| Blank repository, scaffolded starter, or established application? | `$start-project`, `$onboard`, or `$adopt`, respectively. |
| Define the product, order the work, or generate AI-facing context? | `$project-plan`, `$build-plan`, or `$overview`. |
| Preview a feature or commit it to a specification? | `$brief` to understand it; `$feature` to write the binding spec. |
| Build one reviewed step, a complete feature, or a bounded roadmap? | `$implement`, `$run-phase`, or `$run-project`. |
| Have the agent prove behavior or prepare a human review path? | `$check` for observed evidence; `$try` for instructions. |
| Verify behavior, review code quality, or configure test infrastructure? | `$check`, `$audit`, or `$tests`. |
| Understand current work or diagnose the Blueprint installation? | `$status` or `$doctor`. |
| Understand a generated change or study the entire system? | `$explain-changes` for a detailed chat walkthrough; `$project-atlas` for a complete local web handbook and audit. |

The default manual feature loop is:

```text
$brief -> $feature -> $implement -> $check -> $try -> [$audit] -> $complete
```

`$try` may also be used after completion, and `$audit` may be scoped or run when
risk justifies it rather than mechanically after every tiny change. Autonomous
execution preserves the same underlying loop through `$run-phase` and
`$run-project`.

In manual work, each step must be generated, verified, and shown with its diff
before you can approve it or authorize its commit. Approval of a plan is only
permission to build. "Approve, commit, and push" applies to the currently
reviewed work and named actions, subject to separate workflow gates; it never
carries forward to later steps or features, even across sessions. The agent
stops afterward unless you explicitly request continuation. "Continue" permits
one next step with its own review gate. Only an explicit request for a bounded
`$run-phase` or `$run-project` run delegates these routine gates to the model.

Use `$explain-changes` whenever you want deeper understanding of a proposed or
implemented change; it is optional and does not move the build loop forward.
Examples:

```text
$explain-changes
$explain-changes feature 4, step 2
$explain-changes commit <sha>
$project-atlas
$project-atlas update the existing atlas for the current source
```

The atlas entry page is normally
`blueprint/docs/project-atlas/site/index.html`. Open it locally; no publishing is
required. Its manuscript, manifest, coverage ledger, and rendered pages are
project-specific state. Keep them in the consuming project, never in the shared
skill folder or symlinked between projects. Large atlases can span sessions;
the manifest records unfinished coverage and where to resume. A partial atlas
must identify itself as partial rather than abbreviating unfinished explanations.
The atlas uses a repeatable Markdown build with Python 3 and an existing
`markdown-it-py` installation; see its
[build contract](.agents/skills/project-atlas/references/building.md). It generates
navigation, validates chapter links, and protects hand-edited output on rebuild.
The atlas directory is excluded from application-source coverage and drift checks.

## Project vision

Use `$vision` before `$start-project`, during
development or after a long break. You can install it alone. No scaffold,
onboarding, approved plan or research tooling is required. You decide when
an idea is worth keeping.

### Explore and capture

For example, consider a CMS whose authors want to migrate existing content.

```text
$vision Explore whether easy migration could be our main advantage.
Compare a one-time importer with ongoing synchronization. Challenge both.

$vision Save the importer idea. We deferred synchronization because we
cannot support conflict resolution yet. Revisit if customers need both
systems to remain editable during migration.
```

The first request stays in chat. The second saves the idea, rationale and
trigger for revisiting it. A small project can keep everything in
`blueprint/vision/vision.md`. Longer histories can add `principles.md` and
individual notes under `ideas/`, `decisions/`, `explorations/` and `reviews/`.
The installed guide at `.agents/skills/vision/references/records.md` explains
idea statuses, corrections and source links. The notes follow the project's
Git visibility settings for `blueprint/`. Onboarding leaves them in place.

### Resume and challenge

```text
$vision Why did we defer synchronization? Has the original constraint changed?
$vision Compare our last two releases with our original purpose. Where have we drifted?
$vision Which architectural choices would be hard to reverse? What can safely wait?
$vision Save this review, including the strongest argument against your recommendation.
```

Only the last request saves a review. When you return to an old project,
bring any earlier notes that are missing from the repository. Code can show
which approach shipped, but it rarely explains why another was rejected.

### Move an idea forward

```text
$vision For Ludus, use the latest transfer-learning evaluation to reconsider
shared agents. What is the smallest experiment that could change our decision?

$vision Draft a proposal for the CMS importer for Blueprint review.
Keep synchronization outside the proposed scope.
```

For Ludus, take the question to `$experiment` if useful. Accepting a pilot
only establishes the scope of that study. The decision to share agents
across games remains open. Link the reviewed evidence through `$research-log`
when revisiting the product decision.

For an existing CMS roadmap, use `$feature` when you want to propose and
specify the new capability. For a change to product direction alone, request
a targeted plan edit. Review the proposed changes before approval and refresh
`$overview` after the plans change. You can then ask `$vision` to record the
accepted scope and link its destination. Neither `$run-phase` nor
`$run-project` takes work from vision notes.

## What to link, copy, or create

| Path | Action in a consuming project | Why |
| --- | --- | --- |
| `.agents/skills/<skill>/` | Symlink the whole directory, or copy it as a snapshot | Reusable workflow behavior |
| `blueprint/vision/` | Created by `$vision` only when saving notes | Optional strategic history owned by the project |
| `blueprint/project-plan.md` | `$onboard` copies only when absent | User-owned product direction. An approved `$start-project` plan is preserved |
| `blueprint/build-plan.md` | `$onboard` copies only when absent | Project-specific roadmap and progress |
| `blueprint/context/` | `$onboard` merges missing starter files only | Generated and evolving project context |
| `blueprint/history/` | `$onboard` merges missing starter files only | Project-specific feature, fix, and rollback archives |
| `blueprint/docs/project-atlas/` | Generate in the consuming project when requested | Project-specific handbook, audit, source snapshot, and coverage; never symlink |
| `blueprint/README.md`, `USAGE.md`, `FORK.md`, and `LICENSE` | `$onboard` copies the recommended references when absent | Local workflow reference and fork provenance |
| Root `AGENTS.md` | `$onboard` creates or adapts it from inspected project facts | Commands and conventions differ by project |

Do not symlink `vision/`, `project-plan.md`, `build-plan.md`, `context/`, `history/`,
or a project `AGENTS.md`. If two projects link any of those paths, activity in
one project will corrupt the other's workflow state.

## Recommended setup: symlink skills, initialize state through onboarding

This is the best setup for personal projects on this machine:

- Every project immediately sees approved changes made in this repository.
- Each project owns independent Blueprint state.
- Project-specific skills can still live beside the linked Blueprint skills.

Set the two paths for the current shell:

```bash
BLUEPRINT_FORK=/home/csabareanu/Projects/codex/ai-skills/blueprint
PROJECT_ROOT=/absolute/path/to/your/project
```

The commands below assume GNU coreutils, as available in this Linux/WSL
environment.

### 1. Link all curated skills

Create the target directory, then link each skill folder:

```bash
mkdir -p "$PROJECT_ROOT/.agents/skills"
for skill_dir in "$BLUEPRINT_FORK"/.agents/skills/*; do
  skill_name=${skill_dir##*/}
  ln -sT "$skill_dir" "$PROJECT_ROOT/.agents/skills/$skill_name"
done
```

This links the 24 curated skills individually. Link whole directories so
references, templates, scripts and UI metadata travel with each `SKILL.md`.

Do not replace the entire target `.agents/skills/` directory with one symlink.
Keeping it as a real directory allows the project to add its own local skills.

If a skill name already exists, `ln -sT` fails for that item instead of
replacing it or nesting another link inside it. Inspect the conflict and decide
which version the project should use.

For a blank, unscaffolded project, pause here. Launch Codex from
`$PROJECT_ROOT`, confirm that `$start-project` is available, and run it before
onboarding. The skill discovers the product, recommends a stack, writes the
approved `blueprint/project-plan.md`, and scaffolds only after separate approval
of the exact command. After scaffolding succeeds, continue to `$onboard`.

### 2. Run `$onboard`

After scaffolding, run `$onboard` from the consuming project. If the project
already has a scaffold and no shipped behavior, start here. The skill previews
missing files, initializes project state, creates or adapts the root `AGENTS.md`
from real commands and configures the workflow. It preserves approved plans
and asks how to handle Git visibility. Continue with `$project-plan` if you
need a product plan, `$build-plan` if you have approved only the product plan,
or `$overview` when both plans are approved.

For example, with just the skill links, a scaffold and an approved
`blueprint/project-plan.md`, the initializer keeps the plan and adds
the build worksheet, five context files, three history READMEs and four
references when available. Run `$onboard` directly. No manual copying is needed.

#### Preview or initialize templates manually

For a standalone preview or to prepare starter files for `$adopt`, use the
[initializer](.agents/skills/onboard/scripts/init_blueprint.py) from the fork
with the two paths set above. It needs Python 3 and a project filesystem
that supports hard links. It publishes each file from a temporary copy in
the destination directory. The resulting files are independent of the fork.

```bash
initializer="$BLUEPRINT_FORK/.agents/skills/onboard/scripts/init_blueprint.py"
python3 "$initializer" "$PROJECT_ROOT" --dry-run
```

After reviewing the preview, apply the same options without `--dry-run`.

```bash
python3 "$initializer" "$PROJECT_ROOT"
```

If a workflow README occupies the root README slot, add `--defer-readme` to
both commands. This keeps `blueprint/README.md` available for the skill's
migration. Keep a real product README in place.

The initializer checks the named files and directories before writing. It
rejects symlinks in managed paths, incompatible file types and unavailable
required templates. It skips unavailable optional references. If interrupted
after some files are created, preview again and rerun. Existing files are
preserved, including customized state and historical records. The helper
only supplies starter files. The skill owns `AGENTS.md`, README migration,
stack configuration and the planning handoff.

### 3. Verify discovery and project state

Open Codex at the project root and check `/skills`. Restart Codex if newly
linked skills are missing. After onboarding, check the installed helper and
local state from the target directory.

```bash
python3 .agents/skills/onboard/scripts/init_blueprint.py . --dry-run
test -f AGENTS.md
```

Expect existing starter files to be reported as preserved. Confirm that
`AGENTS.md` documents the actual commands and any missing test setup. Do not
copy or symlink a personal working agreement into the project.

## Link only selected skills

To add just `$vision` to an existing installation or use it alone, set
`BLUEPRINT_FORK` and `PROJECT_ROOT` as above, then run

```bash
mkdir -p "$PROJECT_ROOT/.agents/skills"
ln -sT "$BLUEPRINT_FORK/.agents/skills/vision" "$PROJECT_ROOT/.agents/skills/vision"
```

Existing individual links pick up edits to those skills automatically.
Each newly added skill needs its own link. Restart Codex if needed, then
try the [project vision examples](#project-vision).

The full curated set is recommended because skills hand work to one another. To
install only a subset, link complete skill directories explicitly:

```bash
mkdir -p "$PROJECT_ROOT/.agents/skills"
ln -sT "$BLUEPRINT_FORK/.agents/skills/project-plan" "$PROJECT_ROOT/.agents/skills/project-plan"
ln -sT "$BLUEPRINT_FORK/.agents/skills/build-plan" "$PROJECT_ROOT/.agents/skills/build-plan"
ln -sT "$BLUEPRINT_FORK/.agents/skills/overview" "$PROJECT_ROOT/.agents/skills/overview"
```

Check every skill's handoff before omitting others. For example,
`$project-plan` hands off to `$build-plan`, which hands off to `$overview`.
For pre-scaffold discovery, also link `start-project` and its required handoff
skills:

```bash
ln -sT "$BLUEPRINT_FORK/.agents/skills/start-project" "$PROJECT_ROOT/.agents/skills/start-project"
ln -sT "$BLUEPRINT_FORK/.agents/skills/onboard" "$PROJECT_ROOT/.agents/skills/onboard"
```

## Portable alternative: copy the skills

Absolute symlinks are convenient locally but break when the central repository
moves or when another machine checks out the consuming project. For a portable
or team-owned project, copy a snapshot instead:

```bash
mkdir -p "$PROJECT_ROOT/.agents/skills"
cp -R --update=none "$BLUEPRINT_FORK/.agents/skills/." "$PROJECT_ROOT/.agents/skills/"
```

A copied skill works offline with complete project state. If required starters
are missing, give `$onboard` the path to the matching fork's `blueprint/`
directory. Preview from the consuming project root with the source path set.

```bash
python3 .agents/skills/onboard/scripts/init_blueprint.py . --source "$BLUEPRINT_FORK" --dry-run
```

Use the same source when applying the preview. If the fork will be unavailable
later, initialize state before moving the project. Commit copied skills only
if the project should carry its own workflow snapshot.

This method changes update behavior:

- Symlinked projects receive central fork changes immediately.
- Copied projects remain pinned until their skill folders are deliberately
  reconciled with this repository.
- Never bulk-copy over a project that has modified its local skill snapshot;
  compare the two versions first.

## Starting a new project

Create or open the project directory, set `PROJECT_ROOT`, and complete step 1
of the recommended setup so the repository-local skills are discoverable.
Leave starter templates to `$onboard` after scaffolding.

If you have already explored the idea, you can ask [`$vision`](#project-vision)
to save the reasoning first. `$start-project` automatically consults relevant
notes in `blueprint/vision/`, including local notes ignored by Git and
standalone records without a `vision.md` summary. It summarizes what it used
and focuses discovery on gaps or conflicting assumptions. Your current
instructions take priority. You still confirm the MVP and technology choices.
With no notes, discovery proceeds from your brief or the usual opening question.

For example, if the CMS notes suggest a one-time importer and defer ongoing
synchronization, discovery can ask whether a single import meets the first
users' needs. Both ideas remain proposals until you decide the scope.

### Project setup sequence

1. `$start-project` - clarify the problem, users, critical journey, MVP, and
   non-goals; receive a stack recommendation; confirm the shared understanding;
   approve the project plan; and separately approve the exact scaffold command.
2. `$onboard` - initialize only missing state, preserve the approved project
   plan, create or adapt `AGENTS.md`, detect the real stack and commands, compare
   them with the approved technology choices, tune conventions and adapters,
   and choose repository visibility.
3. [Verify discovery and project state](#3-verify-discovery-and-project-state).
4. `$build-plan` - turn the approved MVP into an ordered, reviewed roadmap.
5. `$overview` - generate the AI-facing project overview from both plans.
6. Decide whether `$prototype` is needed before implementation. For a UI-facing
   project whose visual direction is not already settled, run it now, before the
   first `$feature` and its first production build step.
7. Choose the execution mode:
   - Manual: `$brief`, `$feature`, `$implement`, `$check`, `$try`, optional
     `$audit`, then `$complete`.
   - One complete feature: `$run-phase`.
   - The approved milestone or roadmap: `$run-project`.

Manual `$complete` archives the work and creates its work-level commit, then
asks explicitly before merging and separately before pushing. The autonomous
runners may perform their documented local commits and merges, but pushing,
deployment, publication, and other external actions remain separate decisions.
Without explicit cleanup authority, runners retain successfully merged feature
branches and report them at handoff; this safe cleanup policy does not block the
next phase.

Use `$status` at any time to inspect progress.

If the application was already scaffolded before Blueprint was installed, skip
`$start-project`: run `$onboard`, then `$project-plan`, `$build-plan`, and
`$overview`. `$project-plan` includes the same product and technology-fit
consultation but never runs a scaffolder.

## Adopting an existing project

Install the same skill links and [prepare the starter files](#preview-or-initialize-templates-manually)
before running `$adopt`. Use the adoption workflow for projects with shipped behavior.

1. `$adopt` — survey the existing code, generate plans reflecting shipped
   behavior, and adapt commands and coding standards.
2. Review the generated `project-plan.md` and `build-plan.md`.
3. `$overview` — generate the project overview.
4. Continue with the manual loop beginning at `$brief` or choose `$run-phase`
   or `$run-project` for bounded autonomous execution.

Do not run `$project-plan` or `$build-plan` first for a brownfield application
with meaningful shipped behavior. Those two skills initialize new-project
plans; `$adopt` reconciles plans with existing reality.

## Git visibility

Choose per consuming project:

- **Local personal workflow:** ignore `.agents/` when it contains absolute
  symlinks. Decide separately whether the project's `blueprint/` state should
  be tracked.
- **Portable team workflow:** copy the skill folders and commit them with the
  project, together with any Blueprint state the team wants to share.

Do not commit absolute symlinks and expect them to work on another machine. Git
stores the link target text, not the linked directory contents.

The `$onboard` skill asks whether Blueprint files should be committed or kept
local and can update `.gitignore` accordingly.

## Updating and troubleshooting

- Make shared behavior changes in this `ai-skills` repository, validate them,
  and commit them here.
- A symlinked project sees the updated skill immediately. Restart Codex if the
  change is not detected.
- A copied project must be updated manually and reviewed like any other
  dependency update.
- If this repository moves, recreate absolute links from each target project's
  `.agents/skills/` directory.
- Run `$doctor` in a consuming project to check adapters, state files,
  commands, plan shape, and workflow health.
- Remember that edits made through a symlink change this central repository, not
  the consuming project's Git history.
