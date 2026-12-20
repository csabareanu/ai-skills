# Reconstruction and curation

Use an existing project archive directly for consultation. For a standalone new
log choose an unused project research/ directory, create research.json with
`{"type":"research","schema":1}` and a .gitignore containing `*` for local work
only when asked to record. For shared metadata agree on visibility first and
ignore /artifacts/ and /.lock. Keep unsupported markers or unowned layouts
read-only and never write through symlinked state. An existing native archive
may receive new entries in its agreed format instead. Do not initialize over it.

## Resume after a long break

1. Locate the latest relevant question, earlier evidence, superseding entries
   and unresolved evaluations. Check for newer records even if the index looks current.
2. Recover the exact protocol versions and actual implementations, holdout
   history, data availability, missing checkpoints, remaining limits and open
   decisions. Explain how circumstances changed. A planned trial is not an observation.
3. Give a dated answer, what changed since the previous answer, competing
   explanations, recoverable evidence and one precise next investigation.
   No file or remembered conversation authorizes new work.

## Compare or report

Use rows per protocol with population, intervention, baseline, unit, metric,
effect, uncertainty, cost, validity, source and limitations. Separate estimates
from different rulesets, populations, hardware or incompatible metrics. Avoid
vote counting or averaging incomparable studies. Trace repeated use of the same
data or checkpoints. Repeated reports of one study are one evidence source.

Check contradictions against preprocessing, seeds, exposure, implementation,
sample size and target definitions. Preserve both records, describe the specific
claim that changed and propose a discriminating comparison. Rank next work by
the uncertainty it resolves, likelihood of changing a decision, cost and feasibility.
For mistakes, distinguish transient failures from recurring design errors and
cite each instance before inferring a pattern.

## Navigation

The helper enumerates log/*/*.md, experiments/*/protocols/*/spec.md,
experiments/*/runs/*/manifest.json and experiments/*/evaluations/*.md.
Use simple relative Markdown links inside research/ with no spaces or parentheses.
It checks file existence for those links, skips external URLs and does not
validate anchors, semantic relationships or other Markdown syntax. Cite outside
code by revision and path in backticks. Use inline IDs and an availability note
for retired artifacts. When a link breaks, report the gap. Do not rewrite
historical claims to make an index build pass. Keep handwritten navigation
separate. Rebuild under a single writer.
