---
name: evaluate
description: "Independently review scientific evidence from completed or partial experiments, trained models, agent matches, simulations or benchmarks. Assess validity, uncertainty and hypothesis support. Software acceptance and code audits belong to the engineering workflow."
---

# Evaluate the evidence

Read the consuming project's rules. Start from the original question, protocol
revision, evidence and analysis plan before reading earlier verdicts. For high
impact claims recommend a fresh-context review with original artifacts. Identify
any prior involvement. A separate role in the same conversation can still be biased.

1. Establish what was specified before outcomes were observed. If the study
   comes from outside this family, map its native specifications, code, inputs,
   records and outputs without converting them. Missing advance criteria limit
   claims to retrospective evidence. Never invent a hypothesis.
2. Inventory **all** relevant planned, completed, excluded, failed, retried and
   missing runs. For schema 1 use [the inventory helper](references/review.md)
   when useful. Verify protocol digest, original data and code snapshots, split
   integrity, model ancestry, effective configuration and selection procedure.
   Stop the affected inference on material leakage or invalid measurement.
3. Apply [review guidance](references/review.md) and for agents the
   [game checks](references/games.md). Recompute important estimates from
   available records. Check assumptions. Report what cannot be reconstructed.
   Keep reanalysis and new observations separate from prespecified evidence.
4. Report **experimental validity**, **hypothesis support**, **model quality**,
   **engineering suitability** and **deployment readiness** separately. Use
   [the report template](assets/evaluation.md), marking inapplicable or
   unassessed dimensions explicitly. Explain competing accounts, bounds on
   generalization and one investigation likely to resolve the main uncertainty.
5. Answer in chat for consultation. When recording, create a new unique
   experiments/<EXP>/evaluations/EVAL-0001.md under the owned research root,
   citing exact revision, run/attempt IDs and evidence paths. Never replace
   earlier reports. Use dated links for corrections. For foreign layouts use
   an agreed separate destination. No writes to unknown schemas.

Do not edit source, original design, checkpoints, data, manifests, Blueprint
findings or learner state. Only use permitted read-only analyses or isolated
derived outputs. Never expose a sealed holdout, launch expensive evaluations
or run new trials without authorization and finite budget. Route further
execution to `$train` or the project operator. Hand defects to engineering.

Collaborative by default. Educational mode invites interpretation of an interval
or a rival explanation, with optional `$mastery-tutor` practice. Autonomous mode
reviews the fixed evidence set once, preserving missingness and negative findings.
End with IDs, conclusion and confidence limits, actual checks, gaps, remaining
budget if relevant and a precise `$research-log` or follow-up handoff.
