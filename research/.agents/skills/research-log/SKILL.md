---
name: research-log
description: "Record, resume, compare or synthesize project research across experiments and sessions. Trace negative results, contradictions, corrections, unresolved questions and evidence sources. Use for scientific history, not software status, training logs or course progress."
---

# Preserve what the project learned

Identify the consuming project and research direction. Read local instructions,
index when available, relevant dated entries, protocols, evaluations, manifests
and primary evidence. Search by question, topic, aliases and linked experiments,
including unindexed recent work. Follow corrections forward and back. Prefer
targeted reads to raw logs. Disclose missing or stale evidence.

## Choose the operation

- **Resume, summarize, compare, find contradictions or repeated mistakes, report,
  recommend** are read-only by default. Use [synthesis](references/synthesis.md).
  Return the current answer, evidence strength, limits and smallest useful next
  action. Resuming a direction never launches compute.
- **Record or correct** only on request or explicit bounded delegation. Use
  [the entry template](assets/entry.md) in research/log/YYYY/YYYY-MM-DD-slug.md
  with a unique descriptive suffix if needed. Create a fresh file. State topic,
  relationships, date of events and date of recording. Link original evidence,
  including technical failures and negative results. Never overwrite an earlier
  interpretation, even after a correction. For a requested saved progress report
  identify the time range and source coverage.
- **Reindex** only when requested or part of authorized recording. From project
  root preview `python3 .agents/skills/research-log/scripts/index.py`, then use
  `--write`. This replaces only an unedited generated index. See the reference
  for path, ownership and link rules. A stale index never outranks evidence.

Separate empirical observations, interpretations, speculation and established
external knowledge with sources. Record changes in confidence and what would
resolve remaining contradictions. Never promote a training summary into a reviewed
scientific verdict. Preserve unresolved differences. Cite relevant literature
precisely and verify unfamiliar source-dependent assertions before adopting them.

Collaborative by default. Ask about consequential ambiguity in attribution or
scope. Educational mode may ask the learner to defend a conclusion or offer
`$mastery-tutor` practice. Autonomous mode processes only the named evidence set
and operations, flags gaps and stops. Leave Git, software completion, raw outputs,
learner records and experimental criteria alone.

End with coverage, entries and IDs, checks performed, uncertain or missing
evidence and one next handoff. No installation of sibling skills required.
