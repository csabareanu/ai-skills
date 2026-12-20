# Reconcile before resuming

Read the exact spec, plan, manifest, attempts, raw progress, checkpoint and
remaining delegation. Match a process by command, start time, output directory
and host together. A PID can be reused. A stale lock file alone means nothing.
Never kill an unrelated process or start a duplicate.

| Evidence | Action |
| --- | --- |
| Live matching job | Monitor it. On a confirmed stall request a safe stop within scope |
| Completed with result | Verify hashes and metrics, skip recomputation |
| Interrupted, complete compatible checkpoint | Resume in a fresh attempt of the same run |
| Transient technical failure, no usable checkpoint | Only retry from scratch if authorized and scientifically equivalent |
| NaN, divergence or poor validation | Preserve curves and conditions. Check numeric faults versus genuine instability or overfit. Follow declared stops only |
| Out of memory | Preserve peak, error and configuration. Stop unless a specific alternative was budgeted |
| Changed effective inputs, architecture, split, precision or batch semantics | New run within plan or revised experiment and renewed scope |
| Exhausted limits or ambiguous ownership | Stop with a precise handoff |

For a real continuation validate trusted checkpoint format and completeness,
step, model, optimizer, scheduler, precision scaler, RNG, sampler, replay buffer,
environment or simulation state as applicable. Avoid loading untrusted serialized
objects. Weights alone generally imply a warm start. Never count retries as seeds.

For the local helper repeat the approved command with `--resume CHECKPOINT_SHA256`
for the last attempt's checkpoint.bin or `--retry` for a permitted restart.
Both consume one technical retry and preserve earlier evidence. Do not retry
negative results. Do not rewrite an old manifest to bypass an integrity check.

If the supervisor itself dies, running/unknown records block further launches.
First locate any surviving job. Once absence is proven, retain a copy of the
original record, reconcile actual output, hashes, timestamps and consumption
against logs. Under explicit repair authority record the evidence and correct
only the affected attempt and manifest status, elapsed seconds and checkpoint
digest if verified. Verify the corrected record before continuing. Missing cost
or ambiguous completion requires a stop and a new bounded decision. Never infer
completion from a stray result or erase an attempt to regain time.
