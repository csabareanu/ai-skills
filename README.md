# AI Skills

A personal collection of 29 Codex skills maintained as reusable, independent
building blocks. Skill behavior lives here; project plans, development history,
research evidence, learner progress, and other working state stay in the projects that use them.

## Skill sets

### Blueprint workflow

[`blueprint/`](blueprint/) contains 24 skills for discovering, planning, implementing,
explaining, documenting, checking, and completing software work. It supports
small, human-reviewed steps and bounded autonomous execution. It is an
independent Codex-only fork of
[AI Coding Blueprint](https://ai-blueprint.dev/), deliberately curated without
automatic upstream updates.

- [Included skills and deferred upstream features](blueprint/README.md)
- [Explore project direction and preserve decisions with `$vision`](blueprint/USAGE.md#project-vision)
- [Installation and project workflow](blueprint/USAGE.md)
- [Fork provenance and maintenance policy](blueprint/FORK.md)

### Mastery Tutor

[`mastery-tutor/`](mastery-tutor/) is a locally authored standalone skill, not
part of the Blueprint fork. It designs and runs adaptive learning journeys,
uses evidence to assess mastery, and preserves progress in a separate learning
studio.

- [Skill definition](mastery-tutor/SKILL.md)
- [Symlink installation and usage](mastery-tutor/USAGE.md)

### Computational research

[`research/`](research/) contains four standalone skills for designing studies
(`$experiment`), executing bounded local runs (`$train`), reviewing scientific
evidence (`$evaluate`) and preserving findings (`$research-log`). A well-run
study can reject its hypothesis. The skills work with or without Blueprint
and offer optional learning handoffs to Mastery Tutor.

- [Full tutorial and worked examples](research/TUTORIAL.md)
- [Installation and usage](research/USAGE.md)
- [Project records and ownership](research/ARCHITECTURE.md)
- [Validation scenarios and limitations](research/VALIDATION.md)

## Reusing the skills

Link or copy complete skill directories into a consuming repository's
`.agents/skills/` directory. Prefer symlinks for personal projects that should
receive updates from this repository immediately; use reviewed copies when a
project needs a portable snapshot.

Never share project-specific state through those links. Follow the usage guide
for the selected skill set to see which files belong in each consuming project.
