# Visual And Interactive Lessons

## Choose The Medium

This reference covers focused visual and interactive demonstrations. For
sustained chapter reading, typography, navigation, annotations, and conceptual
emphasis, read [web reading](web-reading.md); those are valid HTML uses even
without an interactive model. Keep Markdown authoritative for reference
chapters, and choose focused self-contained HTML when interaction or spatial
presentation improves understanding, for example:

- manipulable mathematical or scientific models
- animated processes and state transitions
- annotated art or design comparisons
- maps and layered timelines
- geometry, graphs, networks, and system diagrams
- simulations with adjustable parameters
- before-and-after critique or restoration views

Static figures, artwork comparisons, and timelines may live directly in a
reading chapter using the [reading template components](reading-template.md).
Use this interactive workflow when learner manipulation or simulation adds
instructional value; a reading chapter does not need demo controls.

Pair each focused visual with a learning objective and an activity requiring
observation, prediction, manipulation, explanation, or critique. It supplements
the developed explanation in the selected delivery mode.

## Build The Lesson

1. Copy `assets/interactive-lesson-template.html` into the active course's `lessons/` directory.
2. Replace all `{{...}}` placeholders and remove unused demo controls.
3. Use semantic HTML, responsive CSS, and code-native SVG or canvas where appropriate.
4. Keep the lesson self-contained unless external libraries or media provide clear value and the learner accepts the dependency.
5. Add instructions before interactive controls and a text explanation after them.
6. Include a stable exercise ID, deliverable, conditions, disclosed success
   criteria, and a handoff to Codex or a named learner file. Keep unreleased
   answers and decisive hints out of the file entirely; collapsed `details`,
   hidden DOM, scripts, and linked assets are not assessment secrecy. Provide
   feedback in Codex after an attempt or an explicit request to end assessment.
7. Add source and license information for external images, quotations, data, or artwork.
8. Link the artifact from the course lesson or session record.

For art and history, prefer learner-provided, public-domain, openly licensed, or otherwise authorized images. Preserve attribution and avoid downloading a collection when links or a smaller selected set are enough.

## Accessibility And Robustness

- Support keyboard navigation and visible focus.
- Label controls and announce dynamic values when useful.
- Use sufficient contrast and avoid relying on color alone.
- Respect reduced-motion preferences.
- Provide alt text or a nearby text equivalent for meaningful visuals.
- Make the core explanation usable when JavaScript is unavailable.
- Avoid autoplaying audio, flashing content, and unnecessary animation.
- Preserve layout on narrow screens and at browser zoom.

## Verify The Artifact

- Check that no template placeholders remain.
- Inspect source and linked resources for unreleased solutions or decisive
  hints, including any generated search data; do not rely on visual hiding.
- Parse or validate the HTML with available tools.
- Open it in a browser when browser tooling is available.
- Exercise every control and keyboard path.
- Confirm the visual behavior supports the stated concept.
- Capture a screenshot only when it helps review layout or visual accuracy.
- Record any unavailable checks in the session handoff.
