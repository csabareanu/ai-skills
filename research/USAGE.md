# Install and operate the research skills

[Handbook](TUTORIAL.md) · [Records](ARCHITECTURE.md) · [Validation](VALIDATION.md)

## Link the packages on Linux or WSL

Set PROJECT to an existing **consuming** project. Keep the two paths distinct.
Run these commands in Bash with GNU coreutils. Select fewer names in the loop
to install individual skills. Inspect existing targets before resolving conflicts.

```bash
FAMILY=/home/csabareanu/Projects/codex/ai-skills/research
PROJECT=/absolute/path/to/your/project
(
  set -eu
  cd "$PROJECT"
  mkdir -p .agents/skills
  for name in experiment train evaluate research-log; do
    ln -sT "$FAMILY/.agents/skills/$name" ".agents/skills/$name"
  done
)
```

Links inherit changes immediately. Link the whole package. Keep .agents/skills/
a real project directory for coexistence with Blueprint. Never link the family
itself to the consuming project's research/ path. Keep absolute links local.

## Portable snapshot

Instead of the link loop, use this alternative in a fresh destination.

```bash
(
  set -eu
  cd "$PROJECT"
  mkdir -p .agents/skills
  for name in experiment train evaluate research-log; do
    target=".agents/skills/$name"
    mkdir "$target"
    cp -R "$FAMILY/.agents/skills/$name/." "$target/"
  done
)
```

Both methods stop on conflicts. Compare updates deliberately. Never bulk-overwrite
a customized package. To uninstall a link inspect it with `readlink` and use
`unlink` on that link alone. Leave project research records intact.

Open Codex at PROJECT, check `/skills` for the installed names and restart if
discovery is stale. Test with a consultation before writing. The bundled
helpers use Python 3.10+ and its standard library. The supervisor uses Linux/WSL
process groups and file locking. Other platforms can use equivalent native
project commands. No ML framework is installed by these skills.

## Start small

```text
$experiment Critique my research question. Give me the cheapest informative
pilot and any engineering dependencies. Keep it in chat.

$train Check readiness for EXP-0001-area v001 RUN-0001. Do not execute yet.

$evaluate Review these external experiment files against their original protocol.
Report missing evidence and leave all files untouched.

$research-log Resume the bidding direction from recorded evidence only.
```

The [tutorial](TUTORIAL.md#2-a-complete-cpu-walkthrough) includes a runnable
example independent of Blueprint. Nothing in a plan or indexed finding
constitutes authority to execute.

## Storage

From the target project, if research/ is absent and you want to start recording,
preview initialization first.

```bash
python3 .agents/skills/experiment/scripts/protocol.py init --dry-run
python3 .agents/skills/experiment/scripts/protocol.py init
```

For versionable metadata add `--track-metadata` to **both** commands instead.
Default init creates a research/.gitignore containing `*`. Metadata mode
ignores /artifacts/ and /.lock there. Check repository-specific exclusions and
`git status --short`. Ignore rules cannot untrack files. Do not mix research
state with Blueprint commits or assume rollback protects it. Keep data,
sensitive commands, secrets, models and raw logs private. Plan local backups.

Never repeat init against existing state. A standalone evaluator needs no
workspace. For other individual installations see [native training records](.agents/skills/train/references/execution.md)
and [standalone curation](.agents/skills/research-log/references/synthesis.md).
