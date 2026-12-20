# Review the original claim

From the consuming root run
`python3 .agents/skills/evaluate/scripts/inventory.py EXP-0001-area v001`.
Optionally pass `--groups splits.json` containing e.g.
`{"train":["deal1"],"validation":["deal2"],"test":["deal3"]}`.
Use the independent grouping key from real membership records. The helper
checks supplied ID intersections, plan/config identity, all expected attempts
listed in manifests and recorded output digests. It cannot verify truthful
membership, absent metadata, source equivalence, statistical validity or unseen
holdouts. Inspect the records and actual data pipeline separately. Missing files
may reflect artifact retirement. Say which claims remain verifiable.

## Start with validity

- Compare frozen design, implementation and observations. Look for future data,
  duplicate groups, preprocessing fit across splits, privileged features, training
  contamination, repeated holdout queries and post-selection. Account for search
  cost, failed seeds, exclusions and unequal tuning. Reproduce key computations
  where possible. Do not silently pool incompatible versions.
- Check controls and baseline strength. For transfer compare with scratch and
  source-only controls where relevant. Check comparable capacity, compute,
  information, labels, inference settings and environment. Investigate missing
  trials that could selectively favor one approach.
- Check learning curves, train/validation gaps, calibration, underfit, error
  slices, ablations, distribution shifts and perturbation sensitivity. Treat
  unplanned subgroup patterns as discovery. For simulations examine invariants,
  calibration, solver error, convergence and sensitivity to modeling choices.
- Report latency distribution, memory, complexity, cost and throughput under
  stated measurement conditions when relevant. A single benchmark win cannot
  establish deployment quality or universal superiority.

## Estimate the contrast

Show units, sign, sample counts at each level, seed-level values and absolute
effect alongside any relative effect. Pair observations when the design pairs
them. For example, on shared deals compute candidate minus baseline per deal,
keeping rotated seats together. Resample independent groups for a grouped
bootstrap when defensible. This quantifies deal variation conditional on those
policies. Assess training-seed and opponent-family variation separately.
Repeated checkpoints, episodes from one trajectory and retries are not fresh
training replications. Avoid precision claims unsupported by a few clusters.

Use the planned uncertainty method and level. State assumptions, departures,
multiple comparisons, stopping and missingness. Compare the interval with both
zero and the practical threshold. For example, if the claim requires a gain
above 2 points and a valid interval spans −1 to +4, call it inconclusive.
A narrow interval entirely below 2 can weigh against that specific claim even
if the candidate scores slightly higher. Equivalence needs its own prespecified
margin and adequate precision.

| Conclusion | When justified |
| --- | --- |
| Supported by current evidence | Valid evidence meets the advance decision rule within scope |
| Partially supported | Identifiable prespecified components receive different support |
| Unsupported | Adequately informative evidence weighs against the stated claim |
| Inconclusive | Evidence is too sparse, noisy, incomplete or ambiguous |
| Invalid experiment | A material flaw defeats the intended inference |

For discovery without a hypothesis, report descriptive findings, validity and
a testable follow-up. For invalid studies preserve useful diagnostics without
declaring the candidate inferior. Never repair disappointing results by tuning.
