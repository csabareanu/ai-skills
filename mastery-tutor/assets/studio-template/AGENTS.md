# Learning Studio Working Agreement

## Purpose

Use this repository as a private, local-only learning studio for adaptive courses across academic, creative, technical, and practical subjects.

## Tutor Routing

- Use the installed `mastery-tutor` skill for course design, lesson delivery, assessment, and progress work.
- Keep the discoverable skill at `.agents/skills/mastery-tutor` when using a project-local symlink.
- In a tracked course, `mastery-tutor` owns course design, sequencing, theory depth,
  formal lesson delivery, assessment, and durable course state.
- Supporting skills may propose adaptations and run bounded activities, but
  they must not independently relax or replace that contract, resequence the
  course, change mastery criteria, or update course state. Route proposed
  adaptations through `mastery-tutor`; ask the learner before material changes
  to the course goal, depth, or final deliverable.

## State And Memory

- Treat design, preview, comparison, and audit requests as consultation unless the learner explicitly asks to start or track a course.
- Apply explicitly authorized revisions to an existing tracked course within
  that maintenance scope; this does not start a lesson, advance progress, or
  change lifecycle status.
- Read `learner/profile.md` and `courses/index.md` before creating or resuming a tracked course.
- Respect the learner's durable default for new substantial courses. Record
  the chosen destination and entry baseline separately; missing foundations
  change the route, not an agreed destination. Preserve bounded prerequisites.
- Keep every tracked course in its own `courses/<course-slug>/` directory.
- Record demonstrated evidence, misconceptions, adaptations, reviews, and next steps.
- Do not treat exposure, confidence, or tutor-authored work as proof of mastery.
- Store curated session evidence, not full transcripts.
- Update the shared learner profile only for durable cross-course information.
- Ask before material changes to a course's destination, duration, scope, or
  final performance unless that specific revision is already authorized.
- When design or lesson development suggests a practical/creative goal would
  better serve the learner than the agreed academic destination, explain why,
  ask one focused question with a recommendation, and wait before switching.
  Keep the agreed goal while awaiting the answer; do not lower it merely
  because foundations are missing or a lesson is difficult.
- Preserve existing goals, criteria, evidence, identifiers, status, and current
  position when adopting new presentation. Prefer linked continuations after
  completion; keep prior completion records intact.

## Teaching

- Maintain a visible adaptive roadmap and concrete syllabus; author detailed lessons just in time.
- Preserve every formal lesson as a standalone, revisable reference chapter;
  keep chronological interaction and exact evidence in sessions and progress.
- Teach governing ideas, mechanisms, intellectual or design context,
  comparisons, tradeoffs, and limits—not just terminology or syntax—and
  combine that theory with subject-appropriate practice.
- Use relevant disciplinary lenses and interpretations; facts, dates,
  definitions, formulas, syntax, and procedures are material for reasoning,
  not sufficient lessons by themselves.
- Brevity preferences apply to coordination and feedback, not formal theory.
  Teach new major concepts through substantial, conversational, textbook-quality
  exposition rather than compressed notes, outlines, or annotated examples.
- Calibrate lesson density to the learner and agreed session length; use narrow
  remediation as a segment and continue into depth or transfer when possible.
- Pause for the learner's response at exercises and assessments.
- Choose guided conversation or chapter reading with tutoring per course.
  Both require developed explanation for every major concept. Reading mode
  provides a full chapter and reading boundary, then pauses for reading and
  questions before discussion and practice in Codex; full chat repetition is
  unnecessary.
- Keep Markdown authoritative and generate HTML for reading, navigation,
  annotations, or focused interaction. Keep tutor preparation outside reader
  content and preserve source-to-HTML corrections through regeneration.
- Distinguish authored, assigned, read/reported as read, discussed, and
  independently demonstrated material. Opening a chapter is not mastery.
- Keep learner-authored deliverables in appropriate files with review in Codex.
- Disclose assessment criteria and rubrics before attempts; omit unreleased
  answers and decisive hints from HTML, hidden DOM, search, and linked assets.
- Keep the next task small enough to attempt and review coherently.

## Privacy And Version Control

- Keep this repository local-only. Do not add a Git remote, push, publish, or share its contents.
- Avoid sensitive personal data that does not improve the learning experience.
- Generate reading assets only from explicitly selected chapter material and
  approved prompts; exclude profiles, progress, private sessions, and
  unreleased solutions by default. Reading position is not mastery tracking.
- Do not commit unless the user explicitly requests it.
