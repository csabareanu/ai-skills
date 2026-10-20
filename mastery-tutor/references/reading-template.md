# Reading Template And Subject Adaptations

Read when generating or adapting `assets/reading-chapter-template.html`.
Follow [web reading](web-reading.md) for canonical Markdown selection, private
generation, evidence boundaries, and exercise handoffs. This reference covers
presentation and renderer integration, not a new teaching or state workflow.

## Common Design, Subject-Appropriate Material

The shared design provides typography, reading width, navigation, source
annotations, labeled emphasis, dark mode, focus styling, and print output.
Use it across subjects without turning each chapter into the same component
sequence. Substantial exposition still carries the explanation.

Courses may cover any subject or interdisciplinary combination. The table
below gives illustrative examples, not an exhaustive subject list. Choose or
extend components according to what the actual subject requires; the bundled
component set does not limit the curriculum. Developed prose and appropriate
practice may be sufficient when no specialized component helps.

| Illustrative subject | Useful supporting forms | Preserve these distinctions |
| --- | --- | --- |
| Philosophy | Developed arguments, premises and conclusions, objections, replies, counterexamples, text interpretation | An objection or contested position is not automatically a misconception. Label tutor interpretation and source boundaries. |
| Art and design | Large figures, side-by-side studies, detail views, captions, critique, making exercises | Preserve original image colors and proportions; record attribution and license where needed. Let close looking lead to explanation and practice. |
| Programming | File-labeled code, execution traces, diagrams, failures, design comparisons | Separate worked examples from learner target implementations. Highlight syntax without changing copyable code. |
| LLM engineering | Notation, architecture diagrams, code, controlled experiments, assumptions and evidence | Distinguish observed results, model assumptions, and interpretation; include theory and evaluation appropriate to the lesson. |
| History | Attributed source excerpts, timelines, maps, comparisons, competing explanations | A chronology is not a causal argument. Separate source evidence from interpretation and include relevant context. |

Use components only where they help. Long-form prose, proofs, close readings,
essays, or studio work may need a simpler page or wider selected figures.
Adapt the CSS variables and composition proportionally; recheck contrast and
reflow after changes. Do not recolor artworks to match the interface theme.

## Rendering Contract

The shell is self-contained presentation HTML. It does not load Markdown,
install tools, compile mathematics, highlight code, or track course state.
Use an available renderer or book generator; no particular dependency is
required. Fill these existing slots:

| Slot | Value |
| --- | --- |
| `LANGUAGE` | Escaped language tag for the chapter. |
| `CHAPTER_TITLE`, `COURSE_TITLE`, `EDITION_LABEL` | Escaped plain text; the edition label can identify the version or date. |
| `CHAPTER_ID` | Escaped stable chapter identifier, distinct from heading and exercise IDs. |
| `RENDERED_CHAPTER_CONTENT` | Reviewed HTML rendered from the explicitly selected Markdown reader content. |
| `COURSE_OUTLINE_HTML` | Reviewed outline markup with the approved first-pass syllabus visible; stable local links for generated chapters and plain titles for unavailable ones. |
| `SECTION_NAVIGATION_HTML` | Links generated from the same heading IDs as the content. |
| `PREVIOUS_NEXT_LINKS_HTML` | Valid selected local links, or empty markup when no adjacent chapter exists. |

Extract the selected reader block before rendering. Keep tutor preparation,
internal records, unreleased answers, and unapproved assets out of all output.
Do not export a studio tree or create an independent HTML manuscript. Rebuild
from Markdown after content corrections.

Preserve semantic headings and stable IDs. For the complete visual treatment,
wrap the chapter opening in `header.chapter-opening` and coherent sections in
`section.chapter-section` with `aria-labelledby` pointing to their headings.
An optional `span.section-number` inside a heading should be `aria-hidden`
when its number is decorative. Use `p.annotation` for edition/reading-time
metadata and `p.prerequisite-note` for an actual prerequisite note. Do not
automatically restyle the last prose paragraph as metadata.

For the sidebar, use `a.current-lesson` with `aria-current="page"` and an
optional `span.lesson-number`. A native `details` outline keeps the complete
syllabus available without crowding the reading column; nested course lesson
lists can use `ul.course-lessons`. The section navigation can use
`details.section-outline`, a summary, and a list of fragment links. Optional
`span.nav-number` labels should be hidden from assistive technology when they
repeat the section number. Plain semantic navigation also works.

The script enhances `.section-outline` when present: it expands on wide
screens and marks the currently visible section with `aria-current="location"`.
Without JavaScript, native disclosures and the full chapter still work. The
script does not persist position, record evidence, or mark anything complete.

## Optional Content Components

Use these classes on semantic content generated from the selected Markdown;
the renderer must preserve the markup or provide an equivalent extension.
Classes affect presentation, not the teaching meaning of their contents.

- **Labeled emphasis:** use `aside.concept`, `.assumption`, `.misconception`,
  `.example`, or `.debate` with `strong.callout-label` and developed prose.
  `.argument`, `.objection`, `.source-note`, and `.experiment` provide distinct
  subject-appropriate labels. Color supplements the text label.
- **Sources:** use `blockquote` for an actual excerpt and `.source-credit`
  for attribution/location. Use `.source-note` for context or interpretation.
  Verify source details and keep quotations within permitted use.
- **Images:** use `figure.artwork`, meaningful alternative text, and
  `figcaption`; place multiple figures in `.image-comparison` when comparison
  serves the lesson. Include attribution. Keep source image colors intact in
  both themes and support larger detail views when necessary.
- **Diagrams:** `.diagram-scroll` is a keyboard-focusable, labeled overflow
  region. Set `--diagram-min-width` on it only when the authored diagram needs
  a minimum width. Optional SVG classes `.diagram-frame`, `.diagram-primary`,
  `.diagram-secondary`, and `.diagram-arrow` use the shared palette. Keep labels
  and a text equivalent; do not encode the relationship only through color.
- **Mathematics:** `.equation` provides a labeled, focusable overflow region
  around rendered notation. Select an available accessible math renderer or
  semantic MathML as appropriate, retaining a meaningful textual explanation.
  Check actual Greek letters, subscripts, and operators in the target browser.
  For simple MathML whose math font lacks identifier glyphs, the optional
  `math-text-fallback` class on `math` renders identifiers with the reading
  font; mark upright function names with `mathvariant="normal"`. Use a suitable
  math font/renderer for specialized alphabets and complex notation. The CSS
  itself does not typeset LaTeX.
- **Chronology:** use `ol.timeline` with `time` elements for applicable dates or
  `.timeline-label` for period labels. Follow the subject's dating conventions;
  preserve explanations of causes, uncertainty, and contested interpretation.
- **Exercises:** use `section.exercise-card` labeled by a stable heading ID.
  Include deliverable, conditions, disclosed criteria, and Codex/file handoff;
  do not embed unreleased solutions. This works for code, essays, proofs,
  source analysis, critique, and creative work alike.

For code, preserve the source exactly in a keyboard-reachable `pre > code`.
The optional panel is `figure.code-example` containing
`figcaption.code-header` (file/example label and optional `.code-language`)
followed by the `pre`. Move an existing filename caption into the panel rather
than repeating it. Plain `pre` blocks also receive readable styling.
The template supports Pygments-style `tok-` classes when highlighting is
already available; other renderers can map their token styles to the palette.
Do not require or install a highlighter just to use the layout.

## Verification

Render representative material for the components actually used. Check the
chapter and sidebar at desktop and narrow widths and on both sides of layout
breakpoints, including after a section jump. Check keyboard paths, image
captions and proportions, notation, source links, code copy fidelity, dark
mode, no-JavaScript access, zoom/reflow, and print. Check that emphasis retains
its meaning without color and that solutions/private material are absent from
output bytes. Report the limits of the tools used; template validation alone
does not establish instructional quality or accessibility conformance.

For a repeatable shell check, use Node 22+ and an already available Chromium:

```bash
node tests/check_reading_layout.mjs --browser /absolute/path/to/chromium
```

Run from the skill directory. Add `--no-sandbox` only when the local test
environment requires it. The check uses a temporary browser profile and a
bundled reader fixture; it verifies fragment visibility around the 62rem
transition, disclosure behavior, page reflow, fragment links, code copy
fidelity, and core content without JavaScript. It installs nothing and does
not read or write a learning studio.

This fixture checks the shell, not a course's Markdown renderer or source
selection. For an actual edition, compare selected Markdown and rendered code,
verify local links, and inspect every generated asset for private material and
unreleased answers. A disposable source with distinctive tutor-only and answer
markers outside its reader block can verify that those markers never enter
output bytes or search assets; use the actual rendering pipeline for that
check. Keep these checks local and do not copy real private records into test
fixtures.
