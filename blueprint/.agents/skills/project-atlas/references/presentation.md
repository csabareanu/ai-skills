# Local web reading edition

Build a technical book that remains usable without a hosting service or new
application framework. Default to static HTML and local assets that open through
`file://`. A preview server is optional when available, not a reading requirement.
Do not publish, add analytics, or require external fonts/CDNs.

## Information design

Start `site/index.html` with a project orientation, source snapshot, honest
coverage status, chapter navigation, and links to coverage and findings pages.
Provide reading paths by need: understand the system, follow a request, inspect
code, investigate protections, or review evidence. Preserve access to all detail.

Use the [build contract](building.md) and bundled renderer, which fills
[the chapter shell](../assets/chapter-shell.html) from the manuscript and uses
[the stylesheet](../assets/atlas.css). The shell provides typography,
navigation, code, tables, and responsive layout. Never hand-fill a second
manuscript into HTML. Preserve an existing atlas's reading design when updating
it; if it uses another build system, keep that reproducible system and verify
equivalent fidelity instead of overwriting its output with the bundled builder.

Give every page a descriptive title, global chapter links, a local contents list
when useful, stable heading anchors, source snapshot, and previous/next links
where applicable. Use a persistent desktop chapter rail, a readable central
column, mobile navigation, and horizontally scrollable code/tables. Keep prose
at comfortable reading width; allow diagrams and comparisons more space.

Use high contrast, keyboard-visible focus, semantic headings/navigation, and a
skip link. Make code legible without relying on syntax color. Label diagrams
and provide a text equivalent. Render diagrams as inline SVG/HTML or local
static assets; a raw Mermaid fence is not a rendered diagram in static HTML.
For SVG diagrams, use accessible names and descriptions.

Prefer linked chapters and local anchor navigation over extra UI. Add search,
filters, or interactive diagrams only when they materially improve the project
explanation and available tools support them. Core content and navigation must
remain usable without JavaScript. Do not hide essential detail behind hover.

## Manuscript and HTML fidelity

Markdown chapters are the source of explanatory content. Run the documented
builder from [building.md](building.md); do not improvise Markdown conversion
or independently rewrite chapters into HTML. It renders complete parsed content,
escapes code, rewrites chapter links, and validates their anchors before writing.
Follow its supported format and actionable errors. An unavailable renderer is
a reported tooling limitation, never permission to publish an abbreviated HTML
edition. For an existing alternate build system, record its exact command and
verify the same content, code, and link guarantees.

Maintain consistent chapter names and anchors in both editions. Keep coverage
and findings available in the web edition too, not just as raw Markdown links.
Use the manifest/coverage documents as the source for those pages, rather than
maintaining a conflicting count in the index. Source excerpts with secrets
must be redacted before rendering, not merely hidden with CSS.

## Verification

Use tools already available; do not install a browser or test runner just for
this skill. Verify at least:

- Every local page, asset, chapter link, and fragment exists with the correct
  relative path. Source-file links are distinguishable from site navigation.
- Every substantive manuscript section, example, annotation, finding, and
  coverage entry has a counterpart in the reading edition.
- No scaffold text, pending sections presented as finished, broken images,
  raw diagram source, or external rendering dependencies remain.
- Output HTML escapes source snippets and does not execute application code
  included for explanation. Never open untrusted source as executable HTML.
- The output stays inside the consuming project's documentation directory and
  does not mutate linked skill assets or application files.

When browser tooling is available, inspect the index and representative long
code, table, diagram, and findings pages at desktop and mobile widths. Check
keyboard navigation and JavaScript-disabled reading. Record what was actually
checked; structural link checks do not establish visual or accessibility quality.
If a browser is unavailable, report that limit explicitly.

Keep verification proportional to the artifact. These checks validate the
documentation site, not the application's correctness or security.
