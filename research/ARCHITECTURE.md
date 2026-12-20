# Research records · schema 1

Share skill directories. Keep every study in its consuming project. Each of the four
packages works alone. A project may supply equivalent records with different paths.
Map them explicitly, preserve originals and flag missing information. Never invent
prior approval, preregistration or provenance when importing a study.

## Who owns what

| Record under project research/ | Writer | Meaning |
| --- | --- | --- |
| research.json | Initial setup | Exact marker `{"type":"research","schema":1}` |
| experiments/EXP-0001-slug/protocols/v001/spec.md | experiment | Scientific question, comparisons and interpretation rules |
| Same directory, plan.json | experiment | Finite configurations and operational limits |
| Same directory, protocol.json | experiment | Identity, freeze time and SHA-256 of both files |
| experiments/EXP-0001-slug/runs/RUN-0001/config.json | train | Resolved run parameters |
| Same directory, manifest.json | train | Execution snapshot, provenance and attempt list |
| artifacts/EXP-0001-slug/RUN-0001/001/ | train and project program | One attempt's command output, metrics, result and checkpoint |
| experiments/EXP-0001-slug/evaluations/EVAL-0001.md | evaluate | Independent judgment tied to protocol and exact evidence |
| log/YYYY/YYYY-MM-DD-slug.md | research-log | Curated entry with relationships and sources |
| index.md | research-log | Disposable navigation derived from records |

Use stable complete IDs, next unused numeric suffixes and unique slugs. Scope run and
evaluation IDs to the experiment across revisions. An attempt resumes or retries one
realization. Never count it as another seed. A new question takes a new experiment.
An amendment takes a new revision with rationale, parent, timing and prior exposure.
A post-hoc criterion remains exploratory on the evidence that suggested it.

## Interoperability

The protocol helper snapshots exact UTF-8 bytes. The digest of protocol.json binds
the specification and plan. Keep a trusted reference to it in the reviewed handoff.
Fingerprints detect drift relative to that reference. Local files cannot prove
who approved them or independently establish timing. Use separately preserved
metadata for stronger assurance. There is no global active experiment pointer.

Plan fields are `kind` (exploratory or confirmatory), positive integer `wall_seconds`
and `max_runs`, nonnegative integer `max_retries` per run, project-relative file
`inputs` and a finite `runs` object keyed by RUN ID. Each value carries an argv
`command` and a `config` object. Include seeds, model identity, splits and parameters
as applicable. List every effective program/data input or a verified inventory.
Bind environment and resource constraints in the spec and project configuration.
The bundled supervisor covers local sequential Linux/WSL programs only.
See [execution](.agents/skills/train/references/execution.md) for the interface.

Each skill reports scope, status, IDs, artifacts, observations, gaps, remaining
budget if relevant and the exact next action. These handoffs support future
orchestration. They convey context. Only an actual user request delegates authority.
No automatic cross-skill calls, loops, Git actions or mutual installation dependency.

## Ownership and durability

Use one writer at a time. Never operate on state reached through skill links.
Unrecognized markers, conflicting ownership or incomplete records require
read-only inspection. No implicit migration, forced overwrite or deletion.
Preserve terminal evidence, issue linked corrections and retain failed attempts.
Back up local findings and irreplaceable inputs under the project's privacy rules.
Ignored files have no automatic backup. A digest alone cannot restore lost bytes.

Blueprint owns software and Git. Keep research changes out of its feature commits.
Mastery Tutor owns the learner's evidence. No synchronized roadmap, findings ledger,
course state, external service or database is required.
