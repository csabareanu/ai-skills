---
name: experiment
description: "Design or critique a controlled scientific experiment, simulation, ML comparison, ablation or exploratory pilot. Turn a question into a reproducible protocol with baselines, evidence criteria and a bounded plan. Use train for execution and evaluate for conclusions."
---

# Design the smallest informative experiment

Work in the consuming project. Read its instructions, relevant research entries,
prior protocols, evaluations, failed runs, source capabilities and holdout history.
Search beyond the index for duplicates and corrections. Say what was searched,
what remains unknown and why another study would add information.

1. State the decision, population, target quantity and what could change the user's
   mind. Challenge ambiguous proxies. Separate observations, external knowledge,
   interpretations and guesses. Check primary sources for material unfamiliar
   claims and record citations. Avoid a literature survey for a simple pilot.
2. Select **exploratory** for discovery or feasibility. Require a question,
   inputs, observation, bounded configuration, provenance and limitations.
   **Confirmatory** needs advance criteria, falsifiers, alternatives and a
   defensible analysis before seeing outcomes. A discovery may motivate a fresh
   confirmation with independent evidence. Never backdate a criterion.
3. Use [design checks](references/design.md) for the relevant domain. Draft from
   [spec](assets/spec.md) and [plan](assets/plan.json). Omit irrelevant fields.
   Identify the cheapest useful comparison and explain the main trade-off.
4. Try to break the design. Could leakage, weak baselines, selective exclusions,
   unbalanced compute or a dependent sample produce a misleading win? Would a
   negative result be interpretable? Report what changed after critique.
5. Where implementation is missing, provide observable requirements, data and
   command contracts, known risks and acceptance evidence. Suggest Blueprint
   `$feature` for capabilities or `$fix` for a defect, respecting any active work.
   Otherwise use the project's engineering process. Leave code, plans, Git and
   verification to that workflow. Reconcile actual commands before freezing.
6. Present the proposed design. For consultation stay in chat. Save a draft when
   requested. For a reviewed protocol follow [recording](references/recording.md).
   Never run training, access a sealed test set or change an existing protocol.

Default to collaborative decisions. Ask one question with a recommendation when
a material choice remains. In educational mode invite a prediction or critique
before explaining the key assumption, and offer an optional `$mastery-tutor`
exercise. In autonomous mode complete only delegated design work, record defaults
and stop at unresolved scientific choices. No model review counts as user approval.

End with status (draft, implementation needed, ready for review or frozen), IDs,
evidence and sources, time and resource estimate, unresolved threats and one
exact handoff. Freezing never starts or authorizes computation.
