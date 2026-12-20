# A practical guide to computational research with Codex

Use this guide on your first day and when you come back months later.
The runnable example needs only Python and a Linux or WSL shell. For real
projects, Codex can perform the same operations through the installed skills.

## Find your place

| Situation | Start here |
| --- | --- |
| I have an idea | [Choose the question](#1-choose-the-question) |
| I want to try all four skills today | [Complete CPU walkthrough](#2-a-complete-cpu-walkthrough) |
| I want a realistic game example | [Whist](#3-whist-from-prediction-to-decisions) |
| I need a simulator or training loop | [Blueprint](#4-when-the-implementation-is-missing) |
| I want a bounded run on my laptop | [Compute and autonomy](#5-delegate-a-finite-budget) |
| My job crashed or ran out of memory | [Recovery](#6-resume-without-losing-evidence) |
| My model won or lost | [Evaluation](#7-read-results-skeptically) |
| I am returning after months away | [Research memory](#8-return-after-months-away) |
| I want to learn the theory | [Educational mode](#9-learn-from-the-study) |
| I work outside supervised ML | [Other research designs](#10-adapt-the-workflow) |
| I need the shortest prompts | [Reference card](#11-reference-card) |

[Install the skills](USAGE.md) · [Record formats](ARCHITECTURE.md) · [Test evidence](VALIDATION.md)

## 1. Choose the question

Imagine you are developing Ludus. You want a neural network that bids better
than a simple model. Before choosing its architecture ask what you would change
if the result were positive. Would you adopt the model, collect more data, or
fund a larger study? That decision determines the useful measurement.

Four apparently similar goals lead to different studies.

| Goal | Target | What success would leave unresolved |
| --- | --- | --- |
| Imitate a human bidder | Historical bid | Whether that bid was a good decision |
| Predict tricks | Conditional distribution of tricks won | Which action maximizes score |
| Improve bidding | Paired score difference under fixed continuation policies | Whether it generalizes to other players |
| Deploy a stronger agent | Held-out match results and operating cost | Behavior outside the tested conditions |

Start with a cheap question that can alter your next decision.

```text
$experiment Search previous Whist findings and failed approaches. I believe
a neural network will improve bidding. Challenge that assumption. What is
the smallest comparison that could make us abandon or refine the idea?
Keep this consultation in chat.
```

Look for a proposed target, believable baseline, available information at
decision time, competing explanation and an explanation of what a loss means.
If the design can explain every possible outcome as a win, revise it.

### Pick the level of formality

An **exploratory pilot** might ask whether the pipeline contains enough signal
to justify a larger test. Record the question, observation, inputs, settings,
limits and evidence. Unexpected patterns are legitimate discoveries.

A **confirmatory study** tests an advance prediction. Before inspecting outcomes
decide on the population, baseline, practical threshold, independent units,
sample size, primary measure, uncertainty method, failure handling and stopping
rules. Freeze these choices. Be clear about previous exposure to the test set.

Suppose a pilot suggests an advantage only on late bids. Preserve the original
result. Write a new question about late bids and reserve fresh evidence to test
it. A new filename cannot make previously observed data unseen.

## 2. A complete CPU walkthrough

This exercise estimates the area of a circle of radius one. Draw points uniformly
in a unit square, count the fraction in the quarter circle, then multiply by four.
The known answer π gives you a useful check on a new pipeline. One noisy estimate
says little about how precise the method will be in general.

### 2.1 Create a disposable consuming project

Run the following sections in the same Bash shell from this repository's root.
They create a new temporary directory and leave it available for inspection.
No Git repository, training library or GPU is required.

```bash
FAMILY="$PWD/research"
DEMO=$(mktemp -d)
cd "$DEMO"
printf 'Practice project: %s\n' "$DEMO"
mkdir -p .agents/skills
for name in experiment train evaluate research-log; do
  ln -sT "$FAMILY/.agents/skills/$name" ".agents/skills/$name"
done
cp "$FAMILY/tests/fixtures/job.py" simulation.py
cp .agents/skills/experiment/assets/plan.json plan.json
tools=.agents/skills
python3 "$tools/experiment/scripts/protocol.py" init --dry-run
python3 "$tools/experiment/scripts/protocol.py" init
```

The fixture also contains deliberately triggered failure modes for tests.
The supplied plan selects its normal simulation path. Read both files before
execution. In an actual project use the project's reviewed program.

### 2.2 Design and freeze

```text
$experiment Design a one-run exploratory Monte Carlo area check. Use seed 17,
1,000 draws, one CPU process, no retries and at most 60 seconds. Explain what
the result can establish. Show the proposed protocol before saving it.
```

Here is a minimal equivalent specification for the shell exercise.

```bash
cat > spec.md <<'SPEC'
# EXP-0001-area v001 · area pilot

Does the sampler give a plausible estimate of the unit circle area?
Exploratory. Use 1,000 independent pseudorandom point draws from seed 17.
Measure four times the hit fraction. Compare descriptively with pi.
One run on CPU, 60 seconds total, no retry. Preserve result and log.
One estimate cannot establish the estimator's long-run precision.
SPEC
cat plan.json simulation.py
python3 "$tools/experiment/scripts/protocol.py" freeze EXP-0001-area v001 spec.md plan.json --dry-run
python3 "$tools/experiment/scripts/protocol.py" freeze EXP-0001-area v001 spec.md plan.json
```

The helper prints a protocol digest. Inspect the new snapshot. The human
specification explains why the experiment matters. The JSON plan names the
command and configuration. The record binds their exact contents. Editing the
loose draft later has no effect on the frozen version.

### 2.3 Inspect and execute

```bash
exp=research/experiments/EXP-0001-area
proto="$exp/protocols/v001"
cat "$proto/spec.md" "$proto/plan.json" "$proto/protocol.json"
python3 "$tools/train/scripts/run.py" EXP-0001-area v001 RUN-0001
```

The last command is a preview. Compare the digest and inputs with the freeze
output. If you have reviewed and chosen to execute this local example, run:

```bash
reviewed_digest=$(sha256sum "$proto/protocol.json" | cut -d' ' -f1)
python3 "$tools/train/scripts/run.py" EXP-0001-area v001 RUN-0001 --execute "$reviewed_digest"
cat "$exp/runs/RUN-0001/manifest.json"
cat research/artifacts/EXP-0001-area/RUN-0001/001/result.json
```

For real delegation, give Codex the reviewed digest and scope. Computing a
digest from an arbitrary plan never makes its command safe to run. The program
receives a configuration path and fresh output directory. Its exit and result
are recorded together. Repeating the launch after completion is refused.

### 2.4 Evaluate

```bash
python3 "$tools/evaluate/scripts/inventory.py" EXP-0001-area v001
python3 - <<'PY'
import json, math, pathlib
path = pathlib.Path('research/artifacts/EXP-0001-area/RUN-0001/001/result.json')
area = json.loads(path.read_text())['metrics']['area']
print('Estimate', area, 'absolute error', abs(area - math.pi))
PY
```

Now ask Codex to review the study in the practice project.

```text
$evaluate Assess EXP-0001-area v001 against its exploratory question. Recompute
the error, state what one seed cannot show, and save a new evaluation report.
```

Check whether the evaluator distinguishes “the process finished”, “the estimate
was close” and “the method reliably achieves a specified accuracy”. The third
claim needs additional evidence. Never add a pass threshold after seeing the value.

### 2.5 Preserve the lesson

```text
$research-log Record this pilot with links to the protocol, run and assessment.
Separate measured error from interpretation. Suggest one follow-up to study
precision at two sample sizes. Do not run it.
```

For a shell-only walkthrough the following creates a minimal evidence note
directly from the measurement. Run it only if you skipped the Codex recording
step. It intentionally makes no claim of an independent scientific review.

```bash
python3 - <<'PY'
from pathlib import Path
from datetime import date
import json
root = Path('research')
today = date.today()
folder = root / 'log' / str(today.year)
folder.mkdir(parents=True, exist_ok=True)
result = root / 'artifacts/EXP-0001-area/RUN-0001/001/result.json'
area = json.loads(result.read_text())['metrics']['area']
with (folder / f'{today}-area.md').open('x') as note:
    note.write(f'# Area pilot\n\nObserved area estimate {area} for seed 17.\n\n'
               '[Run](../../experiments/EXP-0001-area/runs/RUN-0001/manifest.json)\n\n'
               'Single realization. Precision across seeds remains open.\n')
PY
python3 "$tools/research-log/scripts/index.py" --write
cat research/index.md
```

You now have a complete small example. For a useful rehearsal start a fresh
Codex conversation in the same temporary directory and ask what remains unknown.

## 3. Whist from prediction to decisions

### Start with a deliberately small game

The [CPU fixture](tests/fixtures/games.py) trains two predictors for the
first bidder in a simplified four-player, one-card round using 32 cards. All
players must play their only card. A turned card indicates trump. The bidder
sees its rank, whether it holds trump and the turned rank. Opponents' cards
determine the outcome but never enter the feature vector.

Logistic regression combines the features linearly before predicting a
probability. The small network first transforms them through five nonlinear
hidden units. For instance, high rank may carry a different meaning depending
on whether the player holds trump. The comparison asks whether the extra
flexibility improves predictions under these conditions.

Both models learn from 500 generated deals and predict the same 300 evaluation
draws. Probability quality is measured by average negative log probability of
the observed outcome. Lower loss is better. Thresholding at 0.5 also gives a
simple bid of zero or one. That secondary measure ignores how confident each
prediction was.

### Read the actual CPU examples

These are observed fixture results rounded to four decimals. Both examples
reuse the same generated data. The seed changes model initialization and
training order. These exercises demonstrate workflow behavior. They are far
too small to settle the architecture question.

| Seed | Logistic loss | Neural loss | Neural minus logistic | Correct bids, logistic vs neural |
| --- | ---: | ---: | ---: | ---: |
| 17 | 0.5566 | 0.5539 | −0.0027 | 70.33% vs 71.33% |
| 1 | 0.5472 | 0.5576 | +0.0104 | 70.00% vs 70.33% |

The second row is particularly useful. The network gets one more bid right in
300 draws while assigning worse probabilities on average. Changing the primary
metric after seeing that row would change the story. Preserve both measures
and the original question. Both runs completed. The reversal across seeds
makes a confident superiority claim premature.

### Move toward a real study

```text
$experiment Design a confirmatory comparison for Romanian Whist under the
actual project rules. Separate trick-count prediction from expected score.
Check prior exposure, group observations by original deal, and propose a
practical effect margin and a sample size rationale before freezing anything.
```

For trick-count prediction, observed play is conditional on the continuation
policy. For bidding quality, a historical final score cannot tell you what
would have happened after a different bid. A paired simulation can compare
bids under a controlled policy. If the bid changes later behavior, replaying
the exact same sequence of later actions may answer the wrong question.

Use a strong simple baseline, equivalent access to information, independent
training seeds, shared evaluation deals, rotated seats and held-out opponent
families. Reserve tuning for validation. Define which strategies and rulesets
the claim covers. Save generator, rule, opponent and split identities.

## 4. When the implementation is missing

The experiment designer may discover that deterministic replay is absent.
A good engineering handoff states what must become observable.

```text
$feature "Deterministic Whist replay and alternative-bid evaluation"
Support seeded legal deals, stable IDs, bidder-visible observations,
seat rotation and replay under named policies. Expose a command that
writes paired scores with deal, seat, policy and seed identifiers.
```

Follow Blueprint's normal scope and approval rules. Use its manual development
flow, or explicitly delegate an already planned phase to `$run-phase`.
A research request does not activate that runner. Keep research files out of
the implementation commit. The Blueprint archive may be cited by path and
revision once verified.

| Check | Owner | Example |
| --- | --- | --- |
| Behavior | `$check` | Replaying a known deal reproduces legal observations |
| Code review | `$audit` | The observation builder cannot expose hidden cards through a shared object |
| Readiness | `$train` | The verified command, dataset and checkpoint settings are available here |
| Scientific validity | `$evaluate` | No future information entered the predictors and the comparison was fair |

When the implementation is ready, revisit the draft and bind the actual command
and inputs before freezing. In a project without Blueprint, give the same
requirements to the normal engineering process. No research skill needs a
Blueprint file to perform its own role.

## 5. Delegate a finite budget

### Estimate the cost before launching

Suppose an authorized development pilot measures 40 steps per second and the
study requires 12,000 steps per run. Training alone would take about 300
seconds per run. Six runs need 30 minutes at that rate. Adding 20% for
validation and checkpointing gives 36 minutes before setup and retries.
This is an illustrative estimate. Thermal throttling, longer sequences and
memory pressure can change it. Report the measured rate and uncertainty.

On a laptop with 16 GB system RAM and 6 GB nominal VRAM, inspect actual WSL
limits, free host memory, accelerator availability and disk first. One serial
job is a sensible starting point. For small tabular data, measure a CPU
baseline before paying GPU startup and memory costs. Check representative
peak memory including gradients, optimizer state, activations and input queues.

```text
$train Preflight EXP-0002-bidding v001. Inspect the implementation, verify
dataset and split fingerprints and estimate time, host RAM, VRAM and disk.
Use no test outcomes. Report which constraints can actually be enforced.
Do not start a job.
```

After reviewing the actual plan, an example delegation is:

```text
$train Execute only EXP-0002-bidding v001 RUN-0001 through RUN-0006
from the reviewed plan, sequentially, locally. Maximum 45 minutes total
including smoke checks, one technical retry per run, no extra seeds,
no paid services. Stop on leakage, incompatible recovery or unbounded
resource use. Preserve failures and hand off to evaluation.
```

Make sure the frozen plan fits the request. The helper charges job time
across one revision. Codex must also account for other work and the overall
deadline. Where a tighter hard limit is necessary, require an effective
project control before starting. The supervisor cannot automatically enforce
GPU allocation or prevent network access. Review the program and runtime.

### What changes need a new identity?

| Proposed action | Treatment |
| --- | --- |
| Continue from an equivalent complete checkpoint | New attempt, same run |
| Retry a confirmed transient launcher error | New attempt if authorized and equivalent |
| Change training seed | Separate planned run |
| Switch precision, effective batch or hardware materially | Separate run and review comparability |
| Add a configuration outside the plan | New version and bounded decision |
| Change the primary criterion after seeing results | Preserve original, label new analysis exploratory |
| Ask a different scientific question | Linked experiment |

No additional software orchestrator is involved. Each invocation has a finite
boundary. A handoff suggests what to do next without silently acting on it.

## 6. Resume without losing evidence

A single experiment can have multiple protocol revisions. One revision can
specify several runs. One run can have several attempts. For example:

```text
EXP-0002-bidding
  v001
    RUN-0001   logistic, seed 17     attempt 001 completed
    RUN-0002   neural, seed 17       attempt 001 interrupted
                                     attempt 002 completed
```

There are two runs here. Counting three observations would inflate the sample.

### Interrupted training

```text
$train Inspect EXP-0002-bidding v001 RUN-0002 after an interruption.
Check the actual process, latest safe checkpoint, code, inputs, RNG and
remaining budget. Resume only if the original authorization and scientific
conditions still hold. Otherwise report the precise gap.
```

Inspect the previous manifest and logs before launching anything. If the old
process is alive, monitor it. If the checkpoint contains only weights, missing
optimizer moments or the next data position may change the trajectory. Classify
a warm start explicitly. With a trusted compatible checkpoint, the supervisor's
recovery invocation adds `--resume CHECKPOINT_SHA256` to the original reviewed
execution command. A permitted restart instead adds `--retry`. Never use both.

A power loss can interrupt the supervisor itself. Treat a stale running state
as unresolved until process ownership, elapsed budget, checkpoint and actual
outputs can be reconstructed. See [the reconciliation procedure](.agents/skills/train/references/recovery.md).

### GPU out of memory

Save the error, execution configuration, last successful step, measured peak
and available headroom. Check for competing jobs and unexpected input sizes.
Never kill an unrelated process. If the intended model genuinely exceeds
available memory, assess smaller batches, gradient accumulation, shorter
sequences, mixed precision, CPU execution or a smaller pilot.

For example, reducing a batch of 64 to four microbatches of 16 can preserve
the nominal number of samples per update. It can still alter batch-dependent
layers or numerical behavior. Record the change and use a separate run where
comparability changes. An exhausted technical allowance ends the attempt loop.

### Other common stops

| Symptom | First action |
| --- | --- |
| Loss becomes NaN | Retain curves and inputs. Investigate instability versus a technical defect |
| Validation worsens | Apply the advance stopping rule. Keep the learning curve |
| Test leakage | Stop the affected inference. Preserve the flawed version and design a clean comparison |
| Deadline reached | Finalize partial evidence and report remaining questions |
| Slow heartbeat | Compare with expected workload and actual process activity before diagnosing a stall |
| Checkpoint retired | Mark reproducibility limits. Do not silently substitute another model |

## 7. Read results skeptically

```text
$evaluate Review every planned and attempted run in EXP-0002-bidding v001.
Recover the original criteria before reading the previous interpretation.
Check split leakage, excluded runs, pairing, seed variation, inference cost
and practical significance. Record your independent assessment.
```

Start with validity. If examples from the same original deal appear in training
and test through different seat rotations, the comparison may fail its intended
generalization test. Retain the measurements as diagnostics. A contaminated
benchmark does not establish that the candidate is bad.

Next ask how precise the contrast is. Suppose the prespecified claim requires a
gain **above two points** and the complete interval must clear that threshold.
Assuming a valid design and appropriate intervals, these hypothetical examples
illustrate different outcomes.

| Estimated interval in points | Interpretation for that claim |
| --- | --- |
| +2.4 to +3.6 | Supported for the tested population |
| −1 to +4 | Inconclusive, both loss and useful gain remain plausible |
| +0.2 to +0.8 | Unsupported for a gain above two, despite a small positive effect |
| −6 to −3 | Evidence against the claim and toward harm under these conditions |

Use partial support for distinct prespecified claims with different outcomes.
Keep experimental validity, hypothesis support, model quality, engineering
suitability and deployment readiness separate. Good offline results alone do
not establish production reliability.

For a consequential assessment, start a fresh conversation with the original
records and omit your preferred conclusion. Ask for the strongest rival
explanation and the cheapest experiment that could distinguish it.

## 8. Return after months away

```text
$research-log Resume whist-bidding as of today. Search beyond the index,
trace corrections and missing evidence, and separate what we observed from
what we inferred. Give one next action. Do not start new computation.
```

Imagine the January report showed a 4% gain, an April audit found overlapping
deals and a clean May study estimated −1% with an interval from −7% to +5%.
A useful summary preserves January, explains April's correction and states
that May leaves the direction unresolved. Averaging the two estimates would
hide the invalid comparison.

When recording new evidence, request explicit relationships.

```text
$research-log Add a dated correction linking the original evaluation to the
split audit and the clean replication. Preserve the earlier finding. Separate
observations, interpretation, conjecture, literature and unresolved questions.
Rebuild the navigation index after checking links.
```

Use stable topic tags such as whist-bidding, opponent-modelling and transfer.
Link exact protocol revisions and attempt IDs. Cite outside literature with
the relevant section and scope. Store raw tensors and output logs under
artifacts, never paste them into the narrative. Use the generated index as
a shortcut. When a report is missing, search primary records and state gaps.

## 9. Learn from the study

In collaborative mode discuss choices that change the science. In educational
mode ask for one genuine opportunity to reason independently.

```text
$evaluate In educational mode, show me the paired deal outcomes first.
Ask me to predict what happens to uncertainty if we treat rotated seats as
independent. Wait for my answer before explaining the analysis.
```

For a deeper lesson:

```text
$mastery-tutor Teach me paired experimental comparisons using a synthetic
version of our Whist example. Give me an independent exercise interpreting
an interval. Keep this lesson untracked.
```

For a tracked course switch to your own learning studio and explicitly request
tracking. A generated implementation shows that a program exists. Demonstrating
understanding might require explaining the assumptions, deriving a contrast or
designing a fresh comparison independently. Only the tutor manages that evidence.

In autonomous research leave optional lesson ideas at handoff. No unsolicited
course enrollment, journal entry or interruption of an approved job.

## 10. Adapt the workflow

| Direction | Small first comparison | Trap worth checking |
| --- | --- | --- |
| RL and self-play | Frozen policy vs historical and held-out strategy families on common deals | Familiar strategy with a new seed |
| Poker and CFR | Compare convergence and resources on a tractable ruleset | Inferring equilibrium from wins against one bot |
| Rummy optimization | Heuristic vs exact solution on small seeded hands | Timing only easy cases |
| Cross-game transfer | Pretrained vs scratch target performance at matched budgets | Source-target overlap and extra pretraining cost |
| SQL Detective | Evaluate on unseen schema and generator families | Repeated templates crossing splits |
| Economic simulation | Vary a behavioral assumption with shared random shocks | Treating calibration as independent validation |
| Small transformers | Remove one architectural component at controlled compute | Unequal tuning and sequence lengths |
| Reasoning and knowledge | Vary access to facts while holding the reasoning task fixed | Memorized answers or retrieval cues changing difficulty |

The executable toy agent in [games.py](tests/fixtures/games.py) learns one-step
action values against a constant opponent. Its frozen policy matched 100% of
training-strategy actions, 50% against alternation and 13% against a previously
unseen biased random opponent in one seeded example. This demonstrates why
opponent diversity matters. It cannot characterize full multi-round self-play.

## 11. Reference card

| Need | Prompt |
| --- | --- |
| Critique | `$experiment What would falsify this idea and what is the cheapest informative pilot?` |
| Confirm | `$experiment Draft a prospective protocol with an independent holdout. Show changes before freezing.` |
| Preflight | `$train Inspect the named protocol and report readiness without launching.` |
| Execute | `$train Run only these approved IDs under the recorded time, resource and retry limits.` |
| Recover | `$train Reconcile the interrupted attempt and verify continuation eligibility.` |
| Review | `$evaluate What does the original evidence support, and what remains unknown?` |
| Record | `$research-log Preserve the finding, limitations, links and changes in our understanding.` |
| Resume | `$research-log Reconstruct this direction, including contradictory evidence and the next useful comparison.` |

When in doubt, start with a read-only question. The most useful outcome may be
discovering that an expensive experiment would answer the wrong question.
