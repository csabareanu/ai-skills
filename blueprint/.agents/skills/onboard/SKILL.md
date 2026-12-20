---
name: onboard
description: Initialize missing Blueprint state safely in a freshly scaffolded or early project, preserve existing plans and files, then detect the real stack, configure project files and adapters, and document commands. Hand off to project-plan when product discovery is missing or to build-plan when start-project already created the plan. Use when the user runs /onboard, invokes $onboard, just scaffolded through start-project, or just overlaid the Blueprint. For meaningful shipped behavior, use adopt instead.
---

# onboard - finish the Blueprint overlay setup

    /start-project -> scaffold -> [onboard] -> /build-plan -> /overview
    scaffolded app with no approved plan -> [onboard] -> /project-plan

Initialize only missing starter files, then configure the consuming project
from its actual stack, commands and conventions. Preserve approved plans,
active work, findings, archives and project-specific instructions.

## Step 0 - check the project and initialize missing state

Inspect the target repository before writing. A blank project needs
`$start-project` or a scaffold first. For meaningful shipped behavior, stop
and recommend `$adopt` before initialization. Never scaffold here.

1. Work from the consuming project root. Identify a copied workflow README
   using Step 2. If present, add `--defer-readme` to both commands so the
   migration keeps its destination free. Resolve any conflicting README
   before writing. Stop on links or incompatible paths at entry files you
   would edit, including `AGENTS.md`. A linked skill directory is expected.
2. Preview the installed [initializer](scripts/init_blueprint.py) with Python 3.
   Report the project root and what will be created or preserved.

   ```bash
   python3 .agents/skills/onboard/scripts/init_blueprint.py . --dry-run
   ```

   Linked installations find the fork through the resolved skill path. A
   copied skill can use complete local state directly. If required starters
   are missing, pass `--source /path/to/ai-skills/blueprint` to both commands
   using the matching fork. Ask for the path only if unavailable. Never use
   another project's live state as a source.
3. On a successful preview, apply the same options without `--dry-run`
   unless the user requested inspection only.

   ```bash
   python3 .agents/skills/onboard/scripts/init_blueprint.py .
   ```

   The helper copies only named plan worksheets, context starters, history
   READMEs and available reference documents. Report skipped references.
   On failure, stop and give the exact conflict and any files already created.
   Resolve the cause and rerun from preview. Never force a copy or bypass a
   failed check with a recursive copy.
4. Read both plans. Leave placeholders for the relevant planning skill and
   preserve all substantive content. Compare existing Tech and Deployment
   decisions with the scaffold during Step 1.

## Step 1 - survey the project facts

Read only enough to identify the setup:

- package manager and lockfile (`pnpm-lock.yaml`, `package-lock.json`,
  `yarn.lock`, `bun.lockb`, etc.)
- manifest scripts (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, and
  similar)
- framework and runtime config (`astro.config.*`, `next.config.*`, `vite.config.*`,
  `tailwind.config.*`, database config, test config)
- source layout, route layout, and app/package directories
- existing `.gitignore`
- whether `.agents/` and `.claude/` are both needed
- whether Blueprint workflow paths are already tracked by git
- existing verification commands and `.github/workflows/`
- project name, from `package.json`, the folder name, existing docs, or the user

Do not infer more than the files support. Mark uncertain items as `> TODO` in the
summary rather than inventing a convention.

Compare the detected framework, runtime, package manager, database, integrations,
and deployment-relevant configuration with any accepted choices in
`project-plan.md`:

- Report matches briefly.
- Surface mismatches and missing scaffold output explicitly.
- Do not silently change the plan or the repository to reconcile a mismatch.
- Ask whether the approved plan or the generated repository should be treated as
  authoritative when the difference affects later work.

## Step 2 - update project entry files

Create a concise root `AGENTS.md` when absent. Describe the project and its
observed conventions. For an existing file, retain project rules, permissions
and boundaries. Add or update the Commands section using only real commands.
Do not copy the global working agreement. Include applicable commands only.

- dev server
- build
- preview or start
- lint, format, typecheck, and test, if configured
- verify, when a real combined verification command already exists
- useful app-specific commands, if obvious

If no test command exists, say so explicitly. Do not claim tests are a gate until
a real test command is configured.

### Handle a misplaced workflow README

Keep the product README intact. Treat a root README as a copied workflow
document only when its first heading is `# AI Coding Blueprint` or the opening
clearly documents Blueprint itself. When identified in Step 0, defer the
reference copy and move the workflow document to `blueprint/README.md` here.
If an identical destination exists, retain it. Stop on different content or
an unsafe path. Once the workflow document is preserved, put a small project
README in the root with the detected name, known purpose and actual commands.
Update any existing workflow pointers in `AGENTS.md` subject to Step 6.

If `CLAUDE.md` exists and still has the placeholder `# Project Name`, replace it
with the detected project name. Keep the `@AGENTS.md` and `@blueprint/...`
imports intact. Do not move detailed app context into `CLAUDE.md`; that belongs
in `AGENTS.md` and the generated project overview.

## Step 3 - tune coding standards

Tune `blueprint/context/coding-standards.md` to the detected stack. Preserve
custom project decisions and flag any conflicts before changing them.
Keep stable, tool-agnostic sections such as writing style, comments, scope, and
testing philosophy. Replace stack-specific defaults that do not apply.

Cover the practical conventions the build loop needs:

- framework and rendering model
- package manager
- project structure
- styling approach
- data access and API boundaries, if known
- validation and error handling expectations
- test gate status
- build and verification commands, via `AGENTS.md`

If the project is too new to reveal a convention, leave a concise `> TODO` rather
than pretending a pattern exists.

## Step 4 - check AI interaction rules

Read `blueprint/context/ai-interaction.md` and update only obvious mismatches.
Usually the default review loop should stay intact. Flag preferences for the user
instead of guessing, such as:

- whether commits should be offered after every step
- whether branches should use a different naming pattern
- whether `/check` should require browser evidence for UI work

If no changes are needed, say so.

## Step 5 - point to optional CI setup

Do not create or change Verify commands or GitHub workflows during onboarding.
Report any verification command or CI already present. When equivalent automatic
pull-request checks are absent, note that CI setup is optional and outside this
fork. It can be added later as a separate, project-specific task; CI is not
required to continue with planning or the Blueprint build loop.

## Step 6 - check ignore files, visibility, and adapters

Update `.gitignore` for common generated files from the detected stack while
preserving existing entries. Typical examples include dependencies, build output,
framework caches, logs, environment files, test output, temporary files, and OS or
editor files.

Ask how Blueprint workflow files should be handled in git, unless the user
already gave a preference:

```text
Blueprint visibility?

1. Commit Blueprint workflow files
   Portable. Best for teams and working across machines.

2. Keep Blueprint workflow files local
   Adds .agents/, .claude/, blueprint/, and CLAUDE.md to .gitignore.
   Keeps AGENTS.md public as the lightweight project agent guide.
```

Recommend option 1 by default. If the user chooses option 2:

- Add this block to `.gitignore`, preserving existing entries:

  ```gitignore
  # AI Blueprint local workflow files
  .agents/
  .claude/
  blueprint/
  CLAUDE.md
  ```

- Keep `AGENTS.md` tracked. It remains the lightweight public project guide for
  commands and conventions.
- Make `AGENTS.md` public-safe: keep project description, commands, testing gate,
  and coding conventions, but remove or avoid Blueprint workflow explanations,
  hidden adapter paths, `blueprint/README.md` pointers, and core skill lists that
  would expose the local-only workflow.
- Explain that local-only mode hides the workflow contents from the repo, but the
  `.gitignore` names still reveal the ignored paths.
- Explain that Blueprint state, specs, findings, and history will not travel
  with the repo; another machine needs the Blueprint reinstalled or restored
  locally.
- If any of `.agents/`, `.claude/`, `blueprint/`, or
  `CLAUDE.md` are already tracked, say `.gitignore` will not hide tracked files.
  Ask before running
  `git rm --cached -r .agents .claude blueprint CLAUDE.md`, and
  only run it if the user explicitly approves. Never delete the local files.

Then report which adapter folders are needed:

- Codex only: keep `AGENTS.md`, `.agents/`, and `blueprint/`; `CLAUDE.md` and
  `.claude/` can be deleted.
- Claude Code only: keep `AGENTS.md`, `CLAUDE.md`, `.claude/`, and `blueprint/`;
  `.agents/` can be deleted.
- Mixed tools: keep both adapters.

Do not delete adapters unless the user explicitly asks.

## Step 7 - hand off to planning

Stop with a concise onboarding report:

- stack and package manager detected
- project name used for entry files
- README handling, especially if the copied Blueprint README was moved
- Blueprint visibility choice
- tracked-file warning if local-only mode was chosen after files were already tracked
- files changed, including the state templates created or preserved during
  initialization
- commands now available
- testing gate status
- verification command and GitHub checks status
- adapter recommendation
- TODOs or uncertainties
- planning-file readiness and whether either file already contains user-owned
  content
- comparison of the detected stack with any accepted Tech and Deployment choices

End with one next action based on current plan contents and approval.

| State | Next action |
| --- | --- |
| Project plan still a worksheet | `$project-plan` |
| Approved project plan and build plan still a worksheet | `$build-plan` |
| Both plans substantive and approved | `$overview` |
| Existing draft or conflicting decisions | Resolve the outstanding review without recreating the plan |

## Rules

- Setup files are fair game; planning docs are user-owned.
- Never overwrite real `project-plan.md` or `build-plan.md` content.
- Leave scaffolding and dependency installation outside onboarding.
- Reflect the stack that exists, not the stack the default Blueprint mentions.
- Surface differences between approved technology intent and the scaffolded
  repository instead of silently choosing one.
- Be honest about tests. No `test` command means no required test gate yet.
- Keep `AGENTS.md` public in local-only mode unless the user explicitly asks for
  a more advanced setup.
- Do not untrack Blueprint files with `git rm --cached` without a separate
  explicit approval.
- Keep changes small and explain what changed.

## Formatting

Format the output to match the project's conventions in
`blueprint/context/ai-interaction.md`: concise, scannable markdown, with lists for
enumerations and tables for matrices rather than dense paragraphs.
