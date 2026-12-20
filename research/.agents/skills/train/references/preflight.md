# Before consuming compute

Check the target implementation, documented checks and relevant Blueprint
archive when present. A checkbox cannot verify a working entry point. Inspect
the actual program, cwd, wrappers, environment, writes, network use, transient
workers, signal handling, checkpoint support and output contract. Confirm no
other process owns this run. Use non-sensitive synthetic smoke inputs when
authorized. Include the smoke test in the budget. Never touch final test data
for debugging or model selection.

Check the actual revision, relevant staged/unstaged/untracked sources, packages,
lock consistency, interpreter, drivers, precision, seed sources and nondeterminism.
Record a sanitized environment inventory including actual dependency versions,
CPU/GPU models, accelerator runtime, memory and storage, data/split identities,
generator version, pretrained weights and parent runs. Include this inventory and
all effective code/config/data files in inputs, or verify a stable external file
inventory before and after each job. Avoid hashing an entire large corpus on
every step when a verified immutable snapshot exists. Fingerprints cannot restore
uncommitted source. Preserve a safe copy when authorized or state the limitation.

Check dataset permissions, expected counts, schema, missing values, corruption,
class coverage and group/time overlap. Confirm training-only preprocessing,
model selection inputs and previously exposed evaluation sets. Validate exact
hyperparameters and seeds against the plan, including differing baseline needs.
Stop on material leakage or drift.

Use available OS, runtime or device telemetry. In WSL inspect usable memory,
CPU quota, disk and accelerator visibility from inside the environment. Probe
CUDA in the project's actual environment when applicable. Never assume GPU
access because a binary exists. Measure a representative pilot if needed.
Estimate time from warm throughput × work including validation and checkpoint
overhead, report a range. Include parameters, gradients, optimizer, activations,
buffers, host workers and device headroom. Start serially on constrained hardware.
Prefer an informative CPU baseline when appropriate. Treat mixed precision,
accumulation, smaller batches, CPU fallback, data reduction and offloading as
explicit design choices. Never substitute them silently after failure.

Monitor logs and heartbeat against expected step times, non-finite loss/gradients,
validation gap, throughput, reward collapse, invariants, RAM, disk, CPU and GPU
use. Sample with project or OS tools and preserve measurements in the attempt.
Missing telemetry is unknown. A required hard limit needs an effective runtime
or OS control. Polling alone cannot enforce a memory ceiling.
