# Reproducible atlas build

The bundled builder uses Python 3 and an already available `markdown-it-py`
installation. It installs nothing and makes no network calls. Check the chosen
interpreter with `python3 -c 'from markdown_it import MarkdownIt'`. If unavailable,
use an existing interpreter with that dependency, retain a suitable existing
atlas build system, or report the missing prerequisite and request a separate
tooling installation when needed. Do not silently replace conversion with
model-authored HTML. Parser behavior follows the
[markdown-it-py API](https://markdown-it-py.readthedocs.io/en/latest/using.html).

## Manuscript layout

Inside the consuming project's atlas directory, maintain:

```text
atlas.json
index.md
manifest.md
coverage.md
findings.md
chapters/
  architecture.md
  data-flows.md
assets/                  # optional local diagram/image files
site/                    # generated output only
```

`index.md` contains the reading guide and current coverage summary. Keep the
source snapshot and exclusions in `manifest.md`, substantive coverage entries
in `coverage.md`, and full audit findings in `findings.md`. These documents are
rendered in full alongside the chapters. Each page starts with one H1 title.

Create `atlas.json` with exactly these keys, adapting titles and page names:

```json
{
  "title": "Example Project Atlas",
  "snapshot": "Commit abc123 plus recorded local changes",
  "pages": [
    "index.md",
    "chapters/architecture.md",
    "chapters/data-flows.md",
    "manifest.md",
    "coverage.md",
    "findings.md"
  ]
}
```

`pages` defines reading order and global navigation. It must start with
`index.md`, include all four root manuscript files, and list every Markdown
file under `chapters/`, including nested chapters. An unlisted chapter fails
the build. Use an explicit partial-status page if a chapter is still pending;
successful rendering never establishes that the atlas investigation is complete.

## Supported content

Use CommonMark paragraphs, headings, emphasis, strong text, ordered/unordered
and nested lists, blockquotes, thematic breaks, inline code, indented/fenced
code, links, and local images. Pipe tables and strikethrough are also enabled.
Use ordinary bold labels or blockquotes for evidence and uncertainty.

Use fenced code for source excerpts, including HTML: it is escaped and remains
text. Render diagrams beforehand as local SVG or raster images in `assets/`,
then reference them with descriptive alt text and an adjacent textual explanation.
Remote images are rejected to keep reading offline. External HTTP(S) citations
and mail links remain ordinary links; their availability is not checked.

Link chapters using relative Markdown paths, such as
`[Data flow](data-flows.md#request-lifecycle)`. Heading anchors lowercase the
visible text, remove punctuation, replace whitespace/underscores with hyphens,
and suffix duplicate headings with `-2`, `-3`, etc. Use a unique stable heading
when other pages link to it. The builder checks every local link and fragment,
including reference-style Markdown links. Source paths that are not manuscript
pages should be code text beside an excerpt or an immutable remote source link.

Raw HTML, custom heading attributes, footnotes, display math, colon directives,
and Mermaid/math fences are rejected with errors. Other Markdown extensions
(including task-list widgets and inline math rendering) are unsupported; use
the supported structures or a separately validated existing renderer. Do not
remove substantive material to satisfy the syntax contract.

## Build and update

Resolve the installed skill directory, then run its helper against the atlas:

```bash
python3 /absolute/path/to/project-atlas/scripts/build_site.py /absolute/path/to/project/blueprint/docs/project-atlas
```

Record the exact command, interpreter/parser version, and result in the atlas
manifest. Open `site/index.html` locally. No server or JavaScript is required.
Edit Markdown and rebuild to update it; never edit the generated HTML directly.

The builder parses and validates all pages before writing. It copies referenced
images, adds the shared stylesheet, and generates navigation automatically.
`site/.atlas-build.json` records input and output hashes. Rebuilding identical
inputs with the same builder/parser produces identical files. The build record
identifies documentation inputs, not the application's source snapshot.

On rebuild, the helper refuses modified or colliding unowned output files.
It removes only obsolete files recorded as generated and still matching their
hashes; unrelated files are preserved. It refuses symlink traversal in input
and output paths. A populated site without its ownership record is not adopted
automatically. If a hand edit is detected, preserve it and reconcile its content
into the manuscript or choose a new destination before rebuilding. Never delete
the ownership record to bypass a collision. Avoid simultaneous builds or edits;
validation failures preserve the previous edition, but filesystem failures
during writing can require rerunning the build.

## Verification

Run the bundled behavior tests when changing the builder:

```bash
python3 -m unittest discover -s /absolute/path/to/project-atlas/tests -v
```

They exercise code fidelity/escaping, links and anchors, tables, local images,
unsupported input, reproducibility, output ownership, stale-page removal, and
source preservation. Separately apply the presentation guide's content and
browser checks to the actual generated atlas. Build success does not prove
explanatory quality, source coverage, application correctness, or visual quality.
