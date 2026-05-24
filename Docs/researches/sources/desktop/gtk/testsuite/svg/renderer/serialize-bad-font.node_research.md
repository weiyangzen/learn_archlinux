# Research: sources/desktop/gtk/testsuite/svg/renderer/serialize-bad-font.node

Source group: `group-010796-f7ccc0c09e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient2.node`
- **Purpose:** Expected GTK render tree for a rectangle filled with a radial gradient using `userSpaceOnUse`.
- **Important symbols/config:** `radial-gradient` (`bounds`, `start`, `end`, duplicate `stops`, `premultiplied:false`) + `stroke` path for rectangle border.
- **Dependencies:** GTK scene graph node serialization format; radial gradient stop handling.
- **Integration role:** Golden reference for parser/renderer correctness on overlapping stop offsets (0 and 0.5 repeated).
- **Risks / study notes:** Duplicate stop offsets are edge cases; verify stable ordering and color transition discontinuities.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient2.svg`
- **Purpose:** Source SVG that should produce `radial-gradient2.node`.
- **Important symbols/config:** `<radialGradient gradientUnits='userSpaceOnUse' cx/cy/r/fr>` and repeated `<stop offset>` values; stroked `<rect>`.
- **Dependencies:** SVG gradient semantics (`spreadMethod='pad'`, stop precedence at same offsets).
- **Integration role:** Input fixture for node-generation test.
- **Risks / study notes:** Comment says “linear-gradient” but content is radial; likely harmless, but misleading.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient3.node`
- **Purpose:** Expected render tree for object-bounding-box radial gradient with focal point and aspect ratio scaling.
- **Important symbols/config:** `start: 170 110 40`, `end: 150 100 100`, `aspect-ratio:2`, repeated stops.
- **Dependencies:** Correct mapping from `objectBoundingBox` units into absolute geometry.
- **Integration role:** Golden file for non-circular radial gradient mapping.
- **Risks / study notes:** Aspect-ratio handling is easy to regress in gradient transforms.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient3.svg`
- **Purpose:** SVG input for `radial-gradient3.node`.
- **Important symbols/config:** `<radialGradient gradientUnits='objectBoundingBox' cx/cy/r fx/fy/fr>`.
- **Dependencies:** SVG bbox-relative coordinate conversion.
- **Integration role:** Exercises focal gradient offset inside rectangle.
- **Risks / study notes:** Repeated stop-offset behavior again tested; compare with test 2 for unit-system differences.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient4.node`
- **Purpose:** Expected node tree for gradient used as **stroke paint** on a circle-like path.
- **Important symbols/config:** `stroke.child` is `radial-gradient`; stops duplicated at 0 and 1; path uses arc commands (`o`).
- **Dependencies:** Stroke shader application and arc path rasterization.
- **Integration role:** Verifies gradient sampling on stroke geometry (not fill).
- **Risks / study notes:** Endpoint duplicate stops test abrupt stroke color transitions.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient4.svg`
- **Purpose:** SVG source for stroke radial gradient case.
- **Important symbols/config:** `<circle fill='none' stroke='url(#MyGradient)' stroke-width='10'>`.
- **Dependencies:** SVG stroke paint server behavior.
- **Integration role:** Input fixture for stroke-gradient pipeline.
- **Risks / study notes:** `objectBoundingBox` with implicit center can differ across engines; good interoperability check.

### `sources/desktop/gtk/testsuite/svg/renderer/rect.node`
- **Purpose:** Baseline expected nodes for simple filled+stroked rect.
- **Important symbols/config:** `color` fill node + `stroke` node with rectangle path and width 1.
- **Dependencies:** Basic shape conversion to path + stroke bounds expansion.
- **Integration role:** Foundational sanity test.
- **Risks / study notes:** Border bounds (9.5/51) confirm half-stroke expansion.

### `sources/desktop/gtk/testsuite/svg/renderer/rect.svg`
- **Purpose:** Minimal SVG rect input.
- **Important symbols/config:** `<rect x y width height stroke='red'>` (default black fill implied).
- **Dependencies:** Default fill/stroke semantics.
- **Integration role:** Source for baseline render-tree validation.
- **Risks / study notes:** No explicit `fill` means engine defaults are under test.

### `sources/desktop/gtk/testsuite/svg/renderer/rect2.node`
- **Purpose:** Expected nodes for rotated rectangle with clipping and grouped fill/stroke.
- **Important symbols/config:** Outer `clip`, `transform: rotate(30)`, nested `container` with fill + stroke path.
- **Dependencies:** Transform stack composition and clip correctness.
- **Integration role:** Tests transformed geometry serialization.
- **Risks / study notes:** Rotation origin defaults matter (`rotate(30)` around origin).

### `sources/desktop/gtk/testsuite/svg/renderer/rect2.svg`
- **Purpose:** SVG input for rotated rect case.
- **Important symbols/config:** `<rect ... transform="rotate(30)">`.
- **Dependencies:** SVG transform parsing.
- **Integration role:** Fixture for transform+stroke bounds test.
- **Risks / study notes:** Bounding behavior after rotation is implementation-sensitive.

### `sources/desktop/gtk/testsuite/svg/renderer/regenerate`
- **Purpose:** Utility script to regenerate `.node` goldens from `.svg`.
- **Important symbols/config:** Iterates `testsuite/svg/renderer/*.svg`; runs `test-svg-renderer --generate`.
- **Dependencies:** Built test binary at `./build/testsuite/svg/renderer/test-svg-renderer`.
- **Integration role:** Maintainer workflow for updating expected outputs.
- **Risks / study notes:** Regeneration may bake renderer changes into goldens; review diffs carefully.

### `sources/desktop/gtk/testsuite/svg/renderer/render-after-use.node`
- **Purpose:** Expected output for `<use>` resolution order/styling.
- **Important symbols/config:** Two `rounded-clip` color nodes: blue at x=60 and red at x=40.
- **Dependencies:** Correct cloning/inheritance from referenced element.
- **Integration role:** Regression test for rendering after `use` and source declaration order.
- **Risks / study notes:** Subtle CSS inheritance and DOM order bugs likely.

### `sources/desktop/gtk/testsuite/svg/renderer/render-after-use.svg`
- **Purpose:** Input SVG where `<use>` references a later-defined `<circle>` inside `<g fill='red'>`.
- **Important symbols/config:** `<use href='#circle' fill='blue'>` precedes definition.
- **Dependencies:** SVG reference resolution across document order.
- **Integration role:** Exercises late reference resolution + fill override.
- **Risks / study notes:** Engines can mishandle precedence between `<use>` fill and referenced group fill.

### `sources/desktop/gtk/testsuite/svg/renderer/rotated-pattern.node`
- **Purpose:** Expected nodes for 3x3 grid of rotated clipped color-quadrant patterns (from filter+feImage case).
- **Important symbols/config:** Repeated `transform(translate-rotate-translate)`, `clip`, nested `container` of 4 `color` quadrants.
- **Dependencies:** Filter result sampling mapped to each rotated rect.
- **Integration role:** Stress test for filter coordinate mapping under transforms.
- **Risks / study notes:** High repetition suggests sensitivity to copy/paste or rounding drift across tiles.

### `sources/desktop/gtk/testsuite/svg/renderer/rotated-pattern.svg`
- **Purpose:** SVG source defining reusable colored quadrant group + 9 filters with varying `feImage` offsets.
- **Important symbols/config:** Filters `topleft/top/.../bottomright`; each rect rotated 45° and filtered.
- **Dependencies:** SVG filter pipeline and `feImage` subregion behavior.
- **Integration role:** Source for spatial filter correctness.
- **Risks / study notes:** `feImage` percent region interpretation is a known compatibility hotspot.

### `sources/desktop/gtk/testsuite/svg/renderer/rotated-pattern2.node`
- **Purpose:** Expected nodes for 3x3 rotated rectangles filtered by `feFlood`+`feMerge` quadrants.
- **Important symbols/config:** Many `container` placeholders plus partial `color` blocks per clipped tile.
- **Dependencies:** Filter compositing + clipping + rotation.
- **Integration role:** Companion to `rotated-pattern` but with generated colors from floods.
- **Risks / study notes:** Empty containers represent clipped-away channels; regressions may fill them incorrectly.

### `sources/desktop/gtk/testsuite/svg/renderer/rotated-pattern2.svg`
- **Purpose:** Input SVG for flood/merge-based rotated pattern.
- **Important symbols/config:** Single filter `f` combining 4 `feFlood` results via `feMerge`.
- **Dependencies:** Filter primitive region handling.
- **Integration role:** Validates compositing quadrants independent of external `<feImage href>`.
- **Risks / study notes:** Precise 50% splits and rotation create pixel-boundary edge cases.

### `sources/desktop/gtk/testsuite/svg/renderer/rounded-rect.node`
- **Purpose:** Expected render tree for rounded rect fill + stroke.
- **Important symbols/config:** `rounded-clip` fill and explicit stroked rounded path with arc segments.
- **Dependencies:** Rectangle corner radii to path conversion.
- **Integration role:** Golden for `rx/ry` handling.
- **Risks / study notes:** Node uses equal-radius arc approximation constants; SVG had `rx!=ry` (10 vs 15), so mapping behavior should be reviewed.

### `sources/desktop/gtk/testsuite/svg/renderer/rounded-rect.svg`
- **Purpose:** Source rounded-rectangle SVG.
- **Important symbols/config:** `<rect ... rx="10" ry="15" stroke="red">`.
- **Dependencies:** Elliptical corner radii semantics.
- **Integration role:** Input for corner-radius conversion test.
- **Risks / study notes:** Mismatch vs node (appears circularized) might encode known renderer limitation or normalization.

### `sources/desktop/gtk/testsuite/svg/renderer/serialize-bad-font.node`
- **Purpose:** Expected text serialization for unusual font-weight/font-size cascades.
- **Important symbols/config:** `text` nodes with resolved font strings like `Cantarell Bold 31.999px`; glyph runs include index tuple (`268435488 8`).
- **Dependencies:** Font/style resolution and glyph serialization.
- **Integration role:** Regression fixture for “bad”/non-standard font values.
- **Risks / study notes:** Numeric weight `666` and relative sizes may normalize unexpectedly across platforms.

### `sources/desktop/gtk/testsuite/svg/renderer/serialize-bad-font.svg`
- **Purpose:** SVG embedding a base64 font and nested groups with `font-weight='bolder'`, `font-size='larger'`, then `666`/`88%`.
- **Important symbols/config:** Inline `<font-face-uri data:font/ttf;base64,...>` plus nested `<text>` elements.
- **Dependencies:** Data-URI font loading and CSS relative font resolution.
- **Integration role:** Forces deterministic serialization regardless of host fonts.
- **Risks / study notes:** Very large inline font data increases fixture size and parsing cost.

### `sources/desktop/gtk/testsuite/svg/renderer/simple-shapes.node`
- **Purpose:** Expected nodes for simple path fill and curved closed path fill.
- **Important symbols/config:** One rectangular `color`; one `rounded-clip` with detailed radii/bounds.
- **Dependencies:** Path-to-shape simplification into primitive nodes.
- **Integration role:** Checks optimization from arbitrary path to simpler node types.
- **Risks / study notes:** Precision-heavy decimals can drift with parser changes.

### `sources/desktop/gtk/testsuite/svg/renderer/simple-shapes.svg`
- **Purpose:** SVG input with a rectangular path and a rounded capsule-like cubic path.
- **Important symbols/config:** Two `<path>` fills (red and green).
- **Dependencies:** Cubic path tessellation and shape recognition.
- **Integration role:** Source for simplification/regression testing.
- **Risks / study notes:** Equivalent geometry recognition may differ if tolerance changes.

### `sources/desktop/gtk/testsuite/svg/renderer/simple-shapes2.test`
- **Purpose:** Test metadata linking input and reference.
- **Important symbols/config:** `[test] input=simple-shapes.svg reference=simple-shapes.node animations=false`.
- **Dependencies:** Test runner’s `.test` parser.
- **Integration role:** Enables deterministic non-animated compare.
- **Risks / study notes:** Explicit `animations=false` prevents timing nondeterminism.

### `sources/desktop/gtk/testsuite/svg/renderer/size-units.node`
- **Purpose:** Expected node for viewport/unit conversion test.
- **Important symbols/config:** Single black `color` bounds `302.4 x 302.4`.
- **Dependencies:** Physical unit (`cm`) to px conversion.
- **Integration role:** Golden for size-unit scaling behavior.
- **Risks / study notes:** 40cm→302.4 suggests a specific DPI assumption path in rendering pipeline.

### `sources/desktop/gtk/testsuite/svg/renderer/size-units.svg`
- **Purpose:** Input with `width="40cm" height="20cm"` and `viewBox`.
- **Important symbols/config:** Small `<rect width="20" height="20"/>`.
- **Dependencies:** Unit conversion + viewBox mapping.
- **Integration role:** Tests viewport scaling and clipping interaction.
- **Risks / study notes:** DPI policy differences can break this test first.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-ellipse.node`
- **Purpose:** Expected render tree for SVG spec ellipse example.
- **Important symbols/config:** Global `clip` + `scale(0.1)`, stroked viewport rect, filled ellipse via arc path, rotated stroked ellipse.
- **Dependencies:** Arc approximation, transform composition, stroke width scaling.
- **Integration role:** Conformance-like reference fixture.
- **Risks / study notes:** Rotation sign/angle conventions (`rotate(330)` vs SVG `-30`) are critical.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-ellipse.svg`
- **Purpose:** Source SVG from spec-style ellipse demo.
- **Important symbols/config:** ViewBox 1200x400, two ellipses (filled and rotated stroked).
- **Dependencies:** SVG ellipse primitive conversion.
- **Integration role:** Input for conformance check.
- **Risks / study notes:** Explicit viewport outline aids pixel-diff diagnostics.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-opacity.node`
- **Purpose:** Expected nodes for complex opacity interactions (shape opacity + group opacity + overlap order).
- **Important symbols/config:** Multiple `opacity` wrappers and `rounded-clip` circles over blue bar.
- **Dependencies:** Alpha compositing order and premultiplication logic.
- **Integration role:** Strong regression guard for blending semantics.
- **Risks / study notes:** Nested opacity with overlapping red/green is highly sensitive to render order bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-opacity.svg`
- **Purpose:** Source SVG for opacity spec behavior.
- **Important symbols/config:** Blue background rect; rows of circles with varying `opacity` on element/group.
- **Dependencies:** SVG opacity inheritance/composition.
- **Integration role:** Input fixture for alpha-composite validation.
- **Risks / study notes:** Small ordering differences produce major visible diff.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-rect.node`
- **Purpose:** Expected nodes for rounded-rect spec example (fill + rotated thick stroke).
- **Important symbols/config:** `rounded-clip` fill, rotated `stroke` with rounded-corner path, global scaled clip.
- **Dependencies:** Rounded rect path synthesis under transform and stroke.
- **Integration role:** Conformance-like regression baseline.
- **Risks / study notes:** Thick stroke around rounded corners often reveals join/cap regressions.

### `sources/desktop/gtk/testsuite/svg/renderer/spec-rect.svg`
- **Purpose:** Source spec-style rounded rectangle example.
- **Important symbols/config:** Viewport stroke outline, green rounded rect, rotated purple rounded-rect stroke.
- **Dependencies:** SVG `rx` on fill and stroke geometry.
- **Integration role:** Input for shape + transform + stroke tests.
- **Risks / study notes:** Uses negative rotation equivalent via `rotate(-30)`.

### `sources/desktop/gtk/testsuite/svg/renderer/specificity.node`
- **Purpose:** Expected final fill color after CSS specificity resolution.
- **Important symbols/config:** Single green `color` covering full rect.
- **Dependencies:** CSS selector specificity engine.
- **Integration role:** Minimal proof that `#id` beats class/type/universal selectors.
- **Risks / study notes:** If stylesheet cascade order logic changes, this test should fail immediately.

### `sources/desktop/gtk/testsuite/svg/renderer/specificity.svg`
- **Purpose:** CSS specificity source fixture.
- **Important symbols/config:** Inline `<style>` with `#id`, `rect`, `.cls`, `*`; rect has both id and class.
- **Dependencies:** Selector parsing and cascade.
- **Integration role:** Input for deterministic color outcome.
- **Risks / study notes:** Good targeted test with low noise.

### `sources/desktop/gtk/testsuite/svg/renderer/stroke-width.node`
- **Purpose:** Expected strokes for custom `gpa:` stroke width ranges.
- **Important symbols/config:** Two stroked rectangles with resolved `line-width` 3 and 2.
- **Dependencies:** Nonstandard GPA extension handling.
- **Integration role:** Verifies extension-based width clamping/selection.
- **Risks / study notes:** Uses custom namespace attributes not in standard SVG; portability limited.

### `sources/desktop/gtk/testsuite/svg/renderer/stroke-width.svg`
- **Purpose:** Input SVG using `gpa:stroke-minwidth/maxwidth`.
- **Important symbols/config:** Two rects with same `stroke-width='2'` but different GPA min/max ranges.
- **Dependencies:** GPA parser in renderer.
- **Integration role:** Extension regression fixture.
- **Risks / study notes:** No namespace declaration shown for `gpa`; parser tolerance assumed.

### `sources/desktop/gtk/testsuite/svg/renderer/stroke-width.test`
- **Purpose:** Test metadata for stroke-width case.
- **Important symbols/config:** `weight=1000` raises test importance/priority.
- **Dependencies:** Test harness weighting support.
- **Integration role:** Marks this regression as high-value.
- **Risks / study notes:** High weight may impact triage ordering.

### `sources/desktop/gtk/testsuite/svg/renderer/style-priority.css`
- **Purpose:** External stylesheet for cascade priority test.
- **Important symbols/config:** `rect.c2..c7 { fill: blue }`, `rect.c7 { fill: gold !important }`.
- **Dependencies:** External stylesheet loading + `!important`.
- **Integration role:** Combined with inline styles to test origin/importance precedence.
- **Risks / study notes:** Requires reliable stylesheet fixture resolution from `.test`.

### `sources/desktop/gtk/testsuite/svg/renderer/style-priority.node`
- **Purpose:** Expected final colors for cascade/importance matrix.
- **Important symbols/config:** Seven regions resolved to black/blue/red/magenta/orange/green/gold.
- **Dependencies:** Correct CSS origin precedence (presentation attr, inline style, inline stylesheet, external stylesheet, `!important`).
- **Integration role:** Golden reference for priority rules.
- **Risks / study notes:** Encodes nuanced decisions; great for catching subtle cascade regressions.

### `sources/desktop/gtk/testsuite/svg/renderer/style-priority.svg`
- **Purpose:** Input with conflicting fill declarations across all CSS channels.
- **Important symbols/config:** Inline `<style>`, presentation `fill`, inline `style`, classes `c1..c7`.
- **Dependencies:** Full cascade engine.
- **Integration role:** Stress fixture for precedence correctness.
- **Risks / study notes:** Combined with external CSS introduces multi-origin conflict complexity.

### `sources/desktop/gtk/testsuite/svg/renderer/style-priority.test`
- **Purpose:** Test metadata linking SVG, node, and external stylesheet.
- **Important symbols/config:** `stylesheet=style-priority.css`.
- **Dependencies:** Harness must inject stylesheet during render.
- **Integration role:** Enables external+inline cascade test scenario.
- **Risks / study notes:** Broken relative-path resolution would invalidate case silently.

### `sources/desktop/gtk/testsuite/svg/renderer/style.node`
- **Purpose:** Expected nodes for style selector behavior, dash arrays, and GPA stroke-width variant.
- **Important symbols/config:** Red filled circle with black dashed stroke, blue rect from descendant selector, green circle from child selector.
- **Dependencies:** CSS selector matching (`g .blue`, `g > circle`) and stroke dash parsing.
- **Integration role:** Multi-feature style regression baseline.
- **Risks / study notes:** Interplay of inline style vs stylesheet + GPA extension should be preserved.

### `sources/desktop/gtk/testsuite/svg/renderer/style.svg`
- **Purpose:** Source for style behavior test.
- **Important symbols/config:** Inline styles + nested `<g>`; `gpa:stroke-width='2 3 4'`; dash array via `#circle1`.
- **Dependencies:** CSS + custom GPA semantics.
- **Integration role:** Input fixture for styling/stroke computation.
- **Risks / study notes:** Nonstandard GPA attrs again imply engine-specific behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/symbol.node`
- **Purpose:** Expected render tree for symbol/texture-heavy case, including embedded rasterized texture and quadrant overlays.
- **Important symbols/config:** Massive `texture` node with gzip/base64 memory RGBA payload plus four colored quadrant blocks.
- **Dependencies:** Texture decoding (`data:application/gzip;base64`), memory texture upload, compositing with solid color nodes.
- **Integration role:** High-complexity golden for image/symbol rendering stability.
- **Risks / study notes:** Very large inline binary makes diffs noisy and brittle; decoding/stride/format assumptions (`RGBA8`, `stride:960`) are critical.

