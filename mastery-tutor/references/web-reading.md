# Web Reading Editions

Read for chapter reading, HTML generation, or gradual presentation adoption.
Use [visual lessons](visual-lessons.md) for focused simulations and interactive
demonstrations, and [lesson and assessment](lesson-and-assessment.md) for the
shared teaching and evidence standards.

## Reading And Tutoring

Choose delivery separately for each course. In guided conversation, explain
the theory and examples in Codex and preserve the reference chapter. In chapter
reading with tutoring, author a substantial chapter, specify exactly what to
read, pause for reading and questions, then use Codex for discussion, guided
practice, critique, feedback, assessment, and adaptation. Full duplication of
the chapter in chat is unnecessary.

Keep the complete approved first-pass syllabus visible and author chapters
progressively. Each major concept still needs motivation, intuition, a precise
model or interpretation, worked material, meaningful connections, and relevant
limits. Typography and callouts cannot substitute for developed explanation.
Check that the selected material develops the concepts before independent
practice; establish what was actually read or discussed rather than equating
an assignment or an opened browser with delivered teaching.

Maintain learner-authored code, essays, papers, proofs, projects, and other
work in suitable files. Conduct interaction and review in Codex. Keep progress,
misconceptions, support conditions, retrieval, and next steps in the existing
Markdown state files. Reading position is a convenience, never mastery evidence.

## One Chapter Source

Markdown is authoritative. Generate HTML from the selected Markdown chapter
content and rebuild it after corrections; never maintain a second hand-written
HTML manuscript. Record substantial later additions with dates and distinguish
them from originally assigned or taught material. Prior evidence keeps its
original meaning.

The bundled `assets/studio-template/courses/_template/lessons/_template.md`
separates a reader block between `<!-- reading:start -->` and
`<!-- reading:end -->` from tutor preparation and internal links. Keep the
exposition map and theory gate available to the tutor outside that block.
When using this convention, extract only the selected block before Markdown
rendering. Do not export the entire file, private comments, or internal records.
Existing chapters can instead use an explicit reviewed section selection;
adding these markers does not require rewriting their history.

Use `assets/reading-chapter-template.html` as the starting point for a new web
reading edition. Its approved book layout combines a strong chapter opening,
serif reading text, compact navigation, labeled code panels, restrained
callouts, and clearly framed exercises. Adapt it to the learner and subject;
the design does not select a delivery mode or academic destination.

The shell has no content loader and is not a book generator. Before integrating
it with an available renderer, read [reading template](reading-template.md)
for the slot contract, component markup, and subject adaptations. Consume it
as follows:

1. Explicitly select approved chapter sources, sections, exercise prompts, and
   public supporting assets. Verify the selection contains no private material
   or unreleased solutions. Extract the reader content, omitting tutor blocks.
2. Render that Markdown using an available renderer. Configure stable explicit
   heading anchors or deterministic IDs; preserve chapter, section, and exercise
   IDs when editing. Use an appropriate math renderer if needed. Wrap wide tables
   in a labeled, keyboard-focusable `.table-scroll` region; make overflowing code
   blocks keyboard reachable too. Check narrow-screen output after rendering.
3. Insert the resulting HTML into `{{RENDERED_CHAPTER_CONTENT}}`. Generate the
   section navigation from those same rendered headings. Escape plain-text
   metadata; insert only reviewed generated markup into the HTML slots.
4. Fill course-outline and previous/next slots with valid local links, or omit
   unavailable links. Use the same source selection for any search index.
   Replace all placeholders, rebuild after source corrections, and verify links.

The template embeds its styles and small optional navigation enhancement, with
no required browser library, remote font, framework, or syntax highlighter.
Use available highlighting when helpful; preserve copyable source and render
plain code correctly when highlighting is unavailable. Active-section emphasis
is transient reading navigation, never a completion indicator or mastery log.

Choose available tools proportionally when a prototype is requested. There is
no selected framework or dependency installation in this contract. Quarto is a
possible scholarly generator, not a requirement. A shell is sufficient for one
chapter; a multi-chapter edition should add outline navigation, previous/next
links, and search without requiring a full application framework.

## Reader Experience

The learner-supplied [Manning chapter](https://livebook.manning.com/book/exploring-data-science/chapter-1#112)
is inspiration for a readable book experience, not content or a design to copy.
Select features proportionally:

- Comfortable reading column, responsive layout, clear heading hierarchy,
  accessible course outline and section navigation.
- Stable chapter, section, and exercise identifiers; useful previous/next
  navigation and search for multi-chapter editions.
- Restrained labeled emphasis for central ideas, assumptions, misconceptions,
  examples, and open debates. Labels and structure carry meaning along with
  color. Optional deeper explanations may use disclosure controls only when
  they contain no unreleased assessment material.
- Appropriate notation, diagrams with text equivalents, annotations, footnotes,
  citations, bibliography, and precise source locations when needed.
- Keyboard access, visible focus, sufficient contrast, usable browser zoom,
  reduced motion, core content without JavaScript, and practical print styling.

Keep the common reading structure across any subject or interdisciplinary
combination, and choose or extend supporting components for the material.
The following are illustrative examples. Philosophy may use arguments, objections, and
counterexamples; art may need larger images and comparisons; history may need
timelines and attributed sources; programming and LLM engineering may need
code, notation, experiments, and assumptions. Do not impose a programming
chapter's component mix on every subject. See [reading template](reading-template.md).

Tutor preparation checklists belong outside the reader content. Reader-facing
chapters may state outcomes and exercise criteria without exposing authoring
gates, learner-specific evidence, or session records.

## Exercise Handoff

Every exercise identifies its stable ID, deliverable, conditions (references,
tools, time, and assistance), and visible success criteria or rubric. Name the
learner file when there is a file deliverable. For example:

> Exercise `ch02-ex03`: write your implementation in
> `artifacts/ch02-ex03/main.go`, then tell Codex the exercise ID and file path
> for review. Use the standard library and your notes; request hints in Codex.
> Success requires the stated behavior, tests for the specified failure cases,
> and an explanation of the design tradeoff.

Use ordinary copyable instructions, not invented links that claim to launch
or write into Codex. Pause for the learner's response. Progressive hints and
feedback belong in tutoring; record actual assistance, preserve authorship,
and require independent evidence and delayed retrieval as appropriate.

## Private Generation And Assessment Integrity

Follow studio local/private policy. Generate from an explicit allowlist of
reading sources and approved exercise prompts, never a recursive export of the
studio or course tree. Exclude learner profiles, progress ledgers, private
sessions, internal assessment records, unreleased solutions, and unapproved
artifacts from pages, metadata, search assets, and linked resources by default.
Do not copy a directory of solutions beside the published reading files.

Disclose criteria and rubrics before the assessment. Withhold model answers,
solution-specific marking keys, and decisive hints until an attempt or an
explicit request to end it. Remove unreleased answers from generated output
entirely, including comments, hidden DOM, collapsed `details`, scripts, indexes,
and linked release assets. Client-side hiding does not protect an answer.
After authorized release, regenerate only the selected material; distinguish
post-feedback learning from the original attempt.

## Adoption And Verification

Introduce a web edition one chapter at a time. Preserve existing goals,
completion criteria, artifacts, evidence, statuses, identifiers, and current
position. Do not infer a depth upgrade from a format choice. Follow
[academic depth](academic-depth.md) for separately authorized goal changes.

Render a representative selected chapter, inspect source-to-HTML corrections,
anchors, local links, semantics, exercise handoffs, and output selection. Check
that tutor-only and solution material is absent, not merely invisible. Use
available browser tools to inspect narrow screens, zoom, keyboard navigation,
reduced motion, no-JavaScript content, and print. Report unavailable checks
accurately; do not install a new runner merely for a template edit.
