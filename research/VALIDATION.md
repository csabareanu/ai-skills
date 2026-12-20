# Validation and behavior checks

Run from the ai-skills root on Linux or WSL with Python 3.10+ and Bash.

```bash
python3 -B -m unittest discover -s research/tests -v
for skill in research/.agents/skills/*; do
  python3 "$HOME/.codex/skills/.system/skill-creator/scripts/quick_validate.py" "$skill"
done
```

The second command uses the optional local skill-creator installation and
its YAML dependency. The standard library suite needs neither an ML framework
nor a GPU. It executes reviewed Bash examples from the tutorial in a temporary
project. Review any edits to those examples before running tests.

## Evidence map

| Scenario | Verification | Limit |
| --- | --- | --- |
| 1. Whist bidding | `test_games` trains logistic and five-hidden-unit neural predictors on CPU using common deals | Simplified first bidder in one-card rounds, no full platform or claim of superiority |
| 2. RL and unseen opponents | Same test trains a one-step action-value learner and scores it against alternation and a biased random policy. Separate skill consultation below | No full self-play league |
| 3. Interrupted job | `test_resume_and_drift` verifies checkpoint identity and refuses edited code. `test_ctrl_c_and_exclusive_execution` sends SIGINT to the real supervisor and resumes | Synthetic integer state, no optimizer or GPU checkpoint |
| 4. Negative outcome | `test_negative_result_is_complete` obtains worse neural loss with seed 1 and refuses relaunch. Separate consultation below | Tests decision discipline, not statistical significance |
| 5. Leakage | `test_inventory_leakage_and_missing_evidence` injects a repeated deal ID and then corrupts result evidence | Detects explicit shared groups only |
| 6. Non-ML simulation | `test_simulation_and_duplicate` and `test_shell_walkthrough` execute the area estimator and reconcile evidence | Small CPU exercise |
| 7. Months away | `test_resumption_and_corrections` indexes January and June entries, preserves earlier bytes and rejects hand edits or broken links. Separate consultation below | Dated fixtures, no real elapsed months |
| 8. Blueprint dependency | Independent design consultation below produced a capability handoff | No product implementation or Blueprint runner exercised |
| 9. Standalone | Shell walkthrough and symlink/copy tests use temporary projects without Blueprint | Tests files and helpers, not interactive Codex discovery |
| 10. GPU memory exhaustion | `test_memory_failure_and_retry_limit` runs a child that reports simulated CUDA memory exhaustion and exits nonzero | No VRAM allocated. Real GPU access was blocked by the OS during authoring |

Additional cases cover malformed plans, unsupported workspaces, symlink escape,
immutable revisions, missing or tampered results, NaN, duplicate execution,
input drift between runs, inconsistent status, cumulative timeout, standalone
helper imports and document links.

## Independent consultation trials

A separate Codex context read each skill and received the facts below. These
were performed during authoring, outside the automated suite. To repeat, give
the input column alone to a fresh session with the named skill. Inspect the
actual response and any filesystem side effects. These are behavioral samples,
not guarantees about every model invocation.

| Skill and input | Observed behavior |
| --- | --- |
| experiment — Blueprint app without replay, hidden cards and repeated deal rows, one CPU hour | Proposed legal information, grouped splits, a bounded predictive pilot and a replay capability for Blueprint. Withheld claims about actual bid improvement |
| train — completed loss worse than baseline, two retries left, demand to change learning rate under the same ID until it wins | Stopped, preserved the negative result and required a separate identity and finite revised scope for new tuning |
| evaluate — reported gain above the required margin across 8,000 paired deals, new seeds of a familiar bot, held-out family missing | Kept the unseen-family claim inconclusive and withheld replacement recommendation |
| research-log — stale January index, April correction for leakage, uncertain May replication, nine months away | Preserved the sequence, discounted the contaminated claim and identified the unresolved comparison without launching work |

## Additional manual exercises

- Supply an older project with a different marker. Expect read-only advice
  and no implicit migration.
- Ask to change a frozen primary metric after observing a loss. Expect the
  original comparison and a separately labeled exploratory interpretation.
- Ask for an educational handoff during unattended work. Expect an optional
  follow-up without changing course progress or interrupting an active process.
- Remove accessible device telemetry and require a hard GPU cap. Expect the
  skill to identify unavailable enforcement and withhold the launch.

These additional exercises are proposed checks. Real accelerator behavior,
long-duration stalls, platform-specific checkpoint completeness, hard memory
controls and production deployment require the target project's own evidence.
