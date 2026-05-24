# Research: sources/desktop/gtk/testsuite/svg/renderer/zero-length-path-stroke.node

Source group: `group-010798-bd5aa1c81e69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/renderer/text-text-03-b.svg`
- **Purpose:** Regression test for SVG text styling and basic multiline text layout behavior in Gtk SVG renderer.
- **Important symbols/config:** Large `<defs>` embeds multiple `FreeSerif` faces (regular/italic/bold/bold-italic) plus `SvgFreeSansASCII`; text exercises `font-style`, `font-weight`, `text-decoration` (`underline`, `line-through`), mixed styling, explicit `x/y`, and a framed 3-line text block.
- **Dependencies:** Depends on embedded `data:font/ttf;base64,...` fonts for deterministic glyph metrics across systems; uses standard SVG text and rect primitives.
- **Integration role:** Serves as a source fixture for renderer output comparison (likely against `.node` dumps in this testsuite family).
- **Risks/study notes:** Very large embedded font payload can hide semantic changes in diffs; line-wrapping here is manually split into separate `<text>` nodes (not auto-flow), so it tests placement more than true text flow.

### `sources/desktop/gtk/testsuite/svg/renderer/text-text-10-t.node`
- **Purpose:** Expected render-node output for rotated text test (`text-text-10-t.svg`), validating transform decomposition and glyph placement.
- **Important symbols/config:** `clip` root; many `transform` nodes using `rotate(...) translate(...)`; `text` nodes contain explicit `glyphs` advances and `offset`; first text includes inline font URL, others reuse font by family.
- **Dependencies:** Depends on renderer internals that convert text to glyph runs with per-glyph advances; uses `SVGFreeSansASCII`.
- **Integration role:** Golden output for renderer test harness; verifies parser + layout + transform stack behavior.
- **Risks/study notes:** Fragile to font metric changes and text shaping differences; serialized float/advance values can cause churn across backend updates.

### `sources/desktop/gtk/testsuite/svg/renderer/text-text-10-t.svg`
- **Purpose:** Input SVG exercising text rotation angles (90, -90, 180, 360, and dense ±5..±85 sequence).
- **Important symbols/config:** Embedded ASCII font; repeated `<text>` with `transform='translate(...) rotate(...)'`; `text-anchor='middle'` on key labels; revision marker and frame rectangle.
- **Dependencies:** Standard SVG text + transform semantics; deterministic embedded font.
- **Integration role:** Source paired with `text-text-10-t.node` for expected renderer graph generation.
- **Risks/study notes:** Many similar rotated strings make visual regressions subtle; relies on transform order correctness (translate then rotate).

### `sources/desktop/gtk/testsuite/svg/renderer/transform-rotate.node`
- **Purpose:** Expected render-node output for rotation around a non-origin pivot.
- **Important symbols/config:** Grey circular clip/background, red stroked circle outline/path, base horizontal segment, then three rotated clones via `translate(pivot) rotate(angle) translate(-pivot)`.
- **Dependencies:** Renderer support for path strokes, transform concatenation, and rounded clipping.
- **Integration role:** Golden graph for `transform-rotate.svg`.
- **Risks/study notes:** Pivot math is easy to regress; tiny scale (`1.00036`) and float bounds indicate precision-sensitive output.

### `sources/desktop/gtk/testsuite/svg/renderer/transform-rotate.svg`
- **Purpose:** Minimal rotation fixture showing lines rotated around circle center at `(0, -503)`.
- **Important symbols/config:** One `<circle>` + four `<path>` lines with `transform="rotate(angle, 0, -503)"`.
- **Dependencies:** Core SVG transform semantics with explicit rotate center.
- **Integration role:** Input for rotate transform renderer tests.
- **Risks/study notes:** Nontrivial viewBox coordinates (large, negative origin) also stress viewport math.

### `sources/desktop/gtk/testsuite/svg/renderer/transform-skew.node`
- **Purpose:** Expected node output for skew transforms on stroked rectangles.
- **Important symbols/config:** Two transform branches: `skewX(45)` black rect and `skewY(30)` red rect; identical source path and stroke settings.
- **Dependencies:** Renderer skew matrix handling and stroke bounds calculation.
- **Integration role:** Golden output for `transform-skew.svg`.
- **Risks/study notes:** Bounds shown are pre-transform-like extents; any backend change in stroke extents may affect comparison.

### `sources/desktop/gtk/testsuite/svg/renderer/transform-skew.svg`
- **Purpose:** Input fixture for skewX/skewY transform correctness.
- **Important symbols/config:** Two identical `<rect>` outlines, one `transform='skewX(45)'`, one `transform='skewY(30)'`.
- **Dependencies:** SVG transform functions and stroke rendering.
- **Integration role:** Source used to verify skew behavior in renderer.
- **Risks/study notes:** Pure-outline geometry helps isolate transform issues from fill rasterization.

### `sources/desktop/gtk/testsuite/svg/renderer/use-shadow-tree.node`
- **Purpose:** Expected rendering for `<use>` shadow-tree paint-server resolution.
- **Important symbols/config:** Four `linear-gradient` nodes at expected target bounds (two original + two from `<use>` clone).
- **Dependencies:** Correct handling of `url(#external-gradient)` references inside reused content.
- **Integration role:** Golden for `use-shadow-tree.svg`; validates paint server lookup across use-instantiated trees.
- **Risks/study notes:** Test is about reference scope semantics; implementation differences vs spec wording are explicitly documented in SVG desc.

### `sources/desktop/gtk/testsuite/svg/renderer/use-shadow-tree.svg`
- **Purpose:** Verifies gradients defined outside a reused group still resolve inside `<use>` shadow content.
- **Important symbols/config:** `<defs><linearGradient id='external-gradient'>`; `<g id='group-for-use'>` with two gradient-filled rects; `<use href='#group-for-use' y='40'/>`.
- **Dependencies:** SVG `<use>` cloning + paint server resolution rules.
- **Integration role:** Source fixture for shadow-tree/use paint inheritance behavior.
- **Risks/study notes:** Includes fallback colors in `fill='url(...) color'`; renderer may differ on fallback if URL fails.

### `sources/desktop/gtk/testsuite/svg/renderer/use.node`
- **Purpose:** Expected output for simple `<use>` of a circle symbol with different positions/fills.
- **Important symbols/config:** Two `rounded-clip` circles at translated positions, one red and one blue.
- **Dependencies:** `<use>` geometry cloning and positional attributes (`x`,`y`).
- **Integration role:** Golden for `use.svg`.
- **Risks/study notes:** Simple case isolates cloning/positioning without context paint complexity.

### `sources/desktop/gtk/testsuite/svg/renderer/use.svg`
- **Purpose:** Basic `<use>` test with one predefined circle reused twice.
- **Important symbols/config:** `<defs><circle id='circle1' .../>`; two `<use>` instances with distinct `x/y/fill`.
- **Dependencies:** SVG symbol reuse and local styling override.
- **Integration role:** Baseline `<use>` behavior input.
- **Risks/study notes:** Good sanity test for id lookup and per-instance paint.

### `sources/desktop/gtk/testsuite/svg/renderer/use2.node`
- **Purpose:** Expected output for advanced `<use>` with `context-fill`/`context-stroke` propagation through nested references.
- **Important symbols/config:** Sequence of filled `rounded-clip` circles and stroked circle paths under transforms; color alternation demonstrates context paint resolution.
- **Dependencies:** SVG2 context paint semantics, nested `<use>` indirection (`circle3 -> circle2`), stroke-width inheritance.
- **Integration role:** Golden for `use2.svg`, covering harder reuse semantics.
- **Risks/study notes:** High regression risk area; context paint resolution order is subtle and implementation-dependent.

### `sources/desktop/gtk/testsuite/svg/renderer/use2.svg`
- **Purpose:** Input fixture for context paint in reused elements.
- **Important symbols/config:** `circle1` uses `stroke='context-stroke'`; `circle2` uses `stroke='context-fill'`; `circle3` is a `<use>` of `circle2` with `fill='context-stroke'`; instances apply varying fill/stroke.
- **Dependencies:** `<defs>`, nested `<use>`, context paint, group `stroke-width='5'`.
- **Integration role:** Drives renderer behavior for modern SVG paint-context features.
- **Risks/study notes:** Nested context paint (`context-stroke` feeding `context-fill`) is easy to mis-handle.

### `sources/desktop/gtk/testsuite/svg/renderer/viewbox.node`
- **Purpose:** Expected output for viewBox-centered circle rendering.
- **Important symbols/config:** Single `rounded-clip` black circle bounds at `(64,64,128,128 / r64)`.
- **Dependencies:** Correct mapping from SVG `viewBox="-128 -128 256 256"` to target viewport.
- **Integration role:** Golden for `viewbox.svg`.
- **Risks/study notes:** Tests coordinate normalization around non-zero/non-positive viewBox origin.

### `sources/desktop/gtk/testsuite/svg/renderer/viewbox.svg`
- **Purpose:** Minimal viewBox transform test.
- **Important symbols/config:** 256x256 viewport, centered circle at `(0,0)` radius 64, negative-origin viewBox.
- **Dependencies:** SVG viewBox transform math.
- **Integration role:** Input for viewBox mapping correctness.
- **Risks/study notes:** Simple geometry isolates transform from styling complexity.

### `sources/desktop/gtk/testsuite/svg/renderer/viewport.node`
- **Purpose:** Expected output for viewport unit + preserveAspectRatio behavior.
- **Important symbols/config:** Root clip `100x100`; global transform `translate(0,25) scale(0.25)` mapping viewBox to viewport; black outer and red inner stroked rects.
- **Dependencies:** `preserveAspectRatio='xMidyMid'` and viewport units (`vw`,`vh`) resolution.
- **Integration role:** Golden for `viewport.svg`.
- **Risks/study notes:** Combines aspect-ratio alignment and unit resolution; both commonly regress.

### `sources/desktop/gtk/testsuite/svg/renderer/viewport.svg`
- **Purpose:** Tests viewBox-to-viewport scaling plus viewport-relative lengths.
- **Important symbols/config:** `viewBox='0 0 400 200'`, `preserveAspectRatio='xMidyMid'`; red rect uses `x/y/width/height` in `vw/vh`.
- **Dependencies:** SVG viewport units and preserveAspectRatio implementation.
- **Integration role:** Source fixture paired with `viewport.node`.
- **Risks/study notes:** `vw/vh` in SVG contexts can differ across engines; good compatibility checkpoint.

### `sources/desktop/gtk/testsuite/svg/renderer/viewports.node`
- **Purpose:** Expected output for nested `<svg>` viewports and clipping.
- **Important symbols/config:** Outer black frame; red child viewport at `(20,20,200,200)`; blue child with `viewBox='20 20 100 100'` represented by `translate(-40,-40) scale(2)` and clip.
- **Dependencies:** Nested viewport creation, local clipping, and child viewBox transforms.
- **Integration role:** Golden for `viewports.svg`.
- **Risks/study notes:** Nested clips + transforms are ordering-sensitive.

### `sources/desktop/gtk/testsuite/svg/renderer/viewports.svg`
- **Purpose:** Input test for nested `<svg>` viewport behavior.
- **Important symbols/config:** Outer 480x360 viewBox; inner `<svg>` with explicit x/y/width/height; second inner `<svg>` adds its own viewBox.
- **Dependencies:** SVG nested viewport semantics.
- **Integration role:** Source for verifying viewport stacking and coordinate remapping.
- **Risks/study notes:** Tests both plain nested viewport and nested viewport+viewBox in one file.

### `sources/desktop/gtk/testsuite/svg/renderer/zero-length-path-stroke.node`
- **Purpose:** Expected rendering for zero-length paths under different `stroke-linecap` values and path forms.
- **Important symbols/config:** Three rows (`M`, `M...Z`, `M...L same`) each with round/square/butt cap colors red/green/blue; square cap has expanded diagonal bounds.
- **Dependencies:** Stroke-cap behavior for degenerate subpaths; linejoin irrelevant but set to bevel.
- **Integration role:** Golden for `zero-length-path-stroke.svg`.
- **Risks/study notes:** Degenerate geometry is implementation-sensitive; this test locks expected cap visuals.

### `sources/desktop/gtk/testsuite/svg/renderer/zero-length-path-stroke.svg`
- **Purpose:** Input fixture for degenerate path stroke-cap rendering.
- **Important symbols/config:** Three translated groups; each contains `M`, `M...z`, and `M...L same` variants with `stroke-linecap` round/square/butt and `stroke-width='10'`.
- **Dependencies:** SVG path parser and stroke algorithm for zero-length segments.
- **Integration role:** Source for regression coverage of edge-case stroke rendering.
- **Risks/study notes:** Especially useful for preventing “missing dot” or incorrect cap extent regressions on zero-length commands.

