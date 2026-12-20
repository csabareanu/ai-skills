# Conditional design checks

Select what changes the decision. For confirmation, state the target contrast,
direction, practical margin, sample size or precision rationale, independent unit,
blocking or pairing, interval or test method and assumptions, replication seeds,
handling of missing trials, multiplicity, exclusions and stopping rule. Reserve a
fresh assessment for selected configurations. Distinguish natural variability,
training stochasticity, dataset uncertainty and measurement error. If affordable
precision cannot distinguish the alternatives, propose a pilot and narrow the claim.

- **Supervised learning.** Define the label's meaning, availability time and
  generating policy. Group related entities, trajectories or deals before
  splitting. Fit transformations on training only. Reserve validation for
  tuning. Record previous uses of each holdout. Compare naive and competitive
  simple models under equal input and search opportunities.
- **Architectures, ablations and transfer.** Specify the isolated change, what
  stays fixed, parameter and compute trade-offs, scratch control and source-target
  overlap. Record pretrained model ancestry. Test for negative transfer. A
  compute-matched and a quality-at-fixed-capacity comparison answer different questions.
- **Search.** Bound the grid, seed schedule, selection rule and total cost.
  Preserve all trials. Never present the best validation score as final test evidence.
- **RL and self-play.** Define reward, horizon, observation rights, opponent
  sampling, total interactions and policy snapshots. Separate training opponents
  from unseen families, rotate seats on common deals, test historical policies,
  watch strategy cycles and measure across independently trained policies.
- **Algorithms and simulations.** Define input distributions, boundary cases,
  invariants, known solutions, tolerances, solver and timestep sensitivity.
  Control warmup, cache effects, timing order and hardware for speed claims.
  Check calibration separately from validation. A deterministic exact result
  may require neither dataset splits nor repeated training seeds.

Pilot on the intended hardware using authorized development inputs. Estimate
peak host/device memory, disk, throughput and checkpoint overhead with a margin.
Label extrapolations. Include smoke runs and recovery in total cost. A pilot that
reveals test outcomes changes what can still be claimed prospectively.
