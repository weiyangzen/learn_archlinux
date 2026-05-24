# Research: sources/desktop/gtk/testsuite/svg/renderer/pattern-fallback-cycles.errors

Source group: `group-010795-9793109923d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-templates2.svg`
- **Purpose:** Stress test for gradient template inheritance/reuse (`href`) plus complex layered painting.
- **Key symbols/config:** Very large `<defs>` with many `linearGradient`/`radialGradient` IDs, chained template references, transforms, repeated stop sets, and mixed fill/stroke usage.
- **Integration/Risks/Study notes:** Exercises ID resolution, gradient inheritance, transform stacking, and paint server lookup under heavy reuse; high risk for cycle/alias bugs and precision drift.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-transform.node`
- **Purpose:** Expected render tree for transformed radial gradient test.
- **Key symbols/config:** `clip` + `transform` chain with `translate/scale/rotate` around normalized center; radial gradient with repeated stop offsets and hard transitions.
- **Integration/Risks/Study notes:** Validates SVG `gradientTransform` mapping into renderer node-space; sensitive to transform order and repeated-stop handling.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-transform.svg`
- **Purpose:** Source SVG for radial gradient transform behavior.
- **Key symbols/config:** `radialGradient` in `objectBoundingBox`, `gradientTransform='rotate(45 0.5 0.5)'`, duplicated offsets at `0`/`0.5`.
- **Integration/Risks/Study notes:** Includes a stray extra `>` after one `<stop>` (intentional parser robustness surface); compares parser output to `.node`.

### `sources/desktop/gtk/testsuite/svg/renderer/image.errors`
- **Purpose:** Declares expected parse/render failures for `image.svg`.
- **Key symbols/config:** `GTK_SVG_ERROR_INVALID_REFERENCE`, `GTK_SVG_ERROR_FAILED_RENDERING`.
- **Integration/Risks/Study notes:** Confirms renderer reports invalid external image refs while still processing test flow.

### `sources/desktop/gtk/testsuite/svg/renderer/image.node`
- **Purpose:** Expected node tree for valid embedded image path.
- **Key symbols/config:** `texture` node with inlined gzip/base64 RGBA8 memory payload and explicit stride/size metadata.
- **Integration/Risks/Study notes:** Validates data-URI decode + texture upload path; depends on correct binary decoding and stride interpretation.

### `sources/desktop/gtk/testsuite/svg/renderer/image.svg`
- **Purpose:** Image embedding and fallback/error behavior test.
- **Key symbols/config:** One valid data-URI PNG `<image>` and one invalid `nosuchimage.png`.
- **Integration/Risks/Study notes:** Should render first image and emit errors for second; tests partial failure handling.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state1.node`
- **Purpose:** Empty expected output for state-selection test.
- **Key symbols/config:** File intentionally blank.
- **Integration/Risks/Study notes:** Indicates current `gpa:*` state metadata is ignored/unsupported for this variant.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state1.svg`
- **Purpose:** Tests `gpa:version='1'` + `gpa:state='63'` state filtering extension.
- **Key symbols/config:** Two circles tagged with `gpa:states`.
- **Integration/Risks/Study notes:** Paired with empty `.node` suggests no rendered output expected for this input state.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state2.node`
- **Purpose:** Expected output where one state-selected circle is rendered.
- **Key symbols/config:** Root clip + single red `rounded-clip` at origin.
- **Integration/Risks/Study notes:** Confirms `gpa:state='0'` selects only first element.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state2.svg`
- **Purpose:** Same state extension test with initial state `0`.
- **Key symbols/config:** Same two state-tagged circles.
- **Integration/Risks/Study notes:** Should map to `initial-state2.node` single-circle output.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state3.errors`
- **Purpose:** Expected validation errors for unsupported GPA metadata.
- **Key symbols/config:** Invalid `gpa:version` and invalid `gpa:states` attributes.
- **Integration/Risks/Study notes:** Verifies schema gating and diagnostics for extension version mismatch.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state3.node`
- **Purpose:** Fallback rendered output despite attribute errors.
- **Key symbols/config:** Container with two colored rounded clips (red, yellow).
- **Integration/Risks/Study notes:** Demonstrates graceful degrade: unsupported GPA attrs ignored, normal shapes still render.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state3.svg`
- **Purpose:** Invalid GPA version test (`gpa:version='2'`).
- **Key symbols/config:** Same two circles with `gpa:states`.
- **Integration/Risks/Study notes:** Expected to trigger errors file and render both shapes.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state4.errors`
- **Purpose:** Same validation path as initial-state3 for another invalid version.
- **Key symbols/config:** Invalid version + state attributes.
- **Integration/Risks/Study notes:** Confirms behavior is stable across unsupported version values.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state4.node`
- **Purpose:** Same fallback render as initial-state3.
- **Key symbols/config:** Two rounded clips in container.
- **Integration/Risks/Study notes:** Ensures error path does not affect baseline geometry/color output.

### `sources/desktop/gtk/testsuite/svg/renderer/initial-state4.svg`
- **Purpose:** Invalid GPA version `3` variant.
- **Key symbols/config:** Same test scene.
- **Integration/Risks/Study notes:** Duplicate regression guard for version handling.

### `sources/desktop/gtk/testsuite/svg/renderer/isolation.errors`
- **Purpose:** No expected errors for isolation test.
- **Key symbols/config:** Empty file.
- **Integration/Risks/Study notes:** Confirms blend/isolation should be fully supported in this case.

### `sources/desktop/gtk/testsuite/svg/renderer/isolation.node`
- **Purpose:** Expected compositing tree for blend modes with and without isolated groups.
- **Key symbols/config:** `isolation`, `copy/paste`, `blend` (`multiply`, `screen`), nested translated isolated subscene.
- **Integration/Risks/Study notes:** Critical for backdrop semantics; bugs usually show as left/right halves matching when they should differ.

### `sources/desktop/gtk/testsuite/svg/renderer/isolation.svg`
- **Purpose:** Source for mix-blend-mode + isolation behavior.
- **Key symbols/config:** Two `<g>` groups: `isolation:auto` and `isolation:isolate`.
- **Integration/Risks/Study notes:** Visual diff should show different blending interaction with lightgray background.

### `sources/desktop/gtk/testsuite/svg/renderer/line.node`
- **Purpose:** Expected renderer tree for `<line>`.
- **Key symbols/config:** A no-op-ish `fill` on open path plus red `stroke` from `(10,10)` to `(90,90)`.
- **Integration/Risks/Study notes:** Ensures stroke path generation is correct for basic line primitives.

### `sources/desktop/gtk/testsuite/svg/renderer/line.svg`
- **Purpose:** Minimal line primitive test.
- **Key symbols/config:** Single `<line>` with red stroke.
- **Integration/Risks/Study notes:** Baseline for primitive-to-path conversion.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient1.node`
- **Purpose:** Expected fill gradient in user space with hard stop transition.
- **Key symbols/config:** `linear-gradient` bounds 50x50→250x150, repeated offset `0.5` split red/yellow; black stroke rect.
- **Integration/Risks/Study notes:** Verifies exact stop ordering and border stroke overlay.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient1.svg`
- **Purpose:** Source for pad linear gradient in `userSpaceOnUse`.
- **Key symbols/config:** `<linearGradient>` with duplicated middle offset.
- **Integration/Risks/Study notes:** Regression target for hard color edge at midpoint.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient10.node`
- **Purpose:** Compare color interpolation modes under repeated gradients.
- **Key symbols/config:** Two repeated black-white-black gradients; second sets `interpolation: srgb-linear`.
- **Integration/Risks/Study notes:** Detects gamma/interpolation mismatches between sRGB and linearRGB.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient10.svg`
- **Purpose:** Source for interpolation mode comparison.
- **Key symbols/config:** `lg1` (`color-interpolation='sRGB'`) vs `lg2` (`linearRGB`) over two rects.
- **Integration/Risks/Study notes:** Should produce visibly different mid-tones if interpolation handling is correct.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient11.node`
- **Purpose:** Gradient stroke test with object-bbox vertical axis and duplicated edge stops.
- **Key symbols/config:** `stroke` paint server is linear gradient; 10px outline rect.
- **Integration/Risks/Study notes:** Validates gradient mapping on stroke geometry instead of fill.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient11.svg`
- **Purpose:** Source for stroke gradient with hard stop overlaps.
- **Key symbols/config:** `gradientUnits='objectBoundingBox'`, red/yellow/blue overlapping offsets.
- **Integration/Risks/Study notes:** Ensures stroke paint uses bbox-normalized coordinates as expected.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient2.node`
- **Purpose:** Repeated user-space gradient with small tile vector.
- **Key symbols/config:** Start `(0,0)` end `(20,10)`, `repeat`.
- **Integration/Risks/Study notes:** Tests repeat tiling phase and clipping at filled rect.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient2.svg`
- **Purpose:** Source for repeated user-space linear gradient.
- **Key symbols/config:** `spreadMethod='repeat'`, user-space coordinates.
- **Integration/Risks/Study notes:** Good for aliasing/seam detection.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient3.node`
- **Purpose:** Repeated object-bbox gradient transformed to absolute coords.
- **Key symbols/config:** Start/end resolved to ~`(110,20)`→`(150,100)` over target rect.
- **Integration/Risks/Study notes:** Validates bbox percentage-to-user-space conversion.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient3.svg`
- **Purpose:** Source for objectBoundingBox repeat gradient.
- **Key symbols/config:** `x2='0.5' y2='0.5'`.
- **Integration/Risks/Study notes:** Catches bbox transform regressions.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient4.node`
- **Purpose:** Same geometry as gradient3 but with percentage stop notation and monochrome colors.
- **Key symbols/config:** Black/white split at 50%.
- **Integration/Risks/Study notes:** Tests parser normalization of percentage stop values.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient4.svg`
- **Purpose:** Percentage syntax variant of repeated object-bbox gradient.
- **Key symbols/config:** `50%`/`100%` in stops and `x2/y2`.
- **Integration/Risks/Study notes:** Confirms percentage lexing and numeric conversion.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient5.node`
- **Purpose:** Object-bbox gradient with `gradientTransform='rotate(45)'`.
- **Key symbols/config:** Derived vertical vector after rotation.
- **Integration/Risks/Study notes:** Verifies transform around gradient coordinate space, not shape space.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient5.svg`
- **Purpose:** Source for bbox gradient transform rotation.
- **Key symbols/config:** `gradientTransform='rotate(45)'`.
- **Integration/Risks/Study notes:** Rotation origin semantics are easy to mis-implement.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient6.node`
- **Purpose:** User-space gradient rotated around shape center.
- **Key symbols/config:** Rotated endpoints `(114.645,-6.066)`→`(185.355,206.066)`.
- **Integration/Risks/Study notes:** Checks rotate(cx,cy) matrix application.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient6.svg`
- **Purpose:** Source for user-space rotated gradient (`rotate(45,150,100)`).
- **Key symbols/config:** Base line `(50,50)`→`(250,150)` with repeat.
- **Integration/Risks/Study notes:** Sensitive to matrix multiplication order.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient7.node`
- **Purpose:** Gradient stroke in user space (no repeat).
- **Key symbols/config:** `stroke` child is linear gradient, 10px rect outline.
- **Integration/Risks/Study notes:** Ensures stroke sampling uses full user-space gradient span.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient7.svg`
- **Purpose:** Source for gradient-on-stroke baseline.
- **Key symbols/config:** `spreadMethod='pad'`, `userSpaceOnUse`.
- **Integration/Risks/Study notes:** Pair with node to validate stroke paint server resolution.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient8.node`
- **Purpose:** Repeated user-space gradient applied to stroke.
- **Key symbols/config:** Short vector `(0,0)`→`(20,10)` with repeat.
- **Integration/Risks/Study notes:** Tests repeated sampling along stroked perimeter.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient8.svg`
- **Purpose:** Source for repeated stroke gradient.
- **Key symbols/config:** Similar to `linear-gradient2.svg` but stroke-only.
- **Integration/Risks/Study notes:** Catches tiling seams on stroke joins/corners.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient9.node`
- **Purpose:** Object-bbox repeated gradient used for stroke paint.
- **Key symbols/config:** Resolved start/end absolute coords from bbox fractions.
- **Integration/Risks/Study notes:** Combines bbox mapping + stroke mode edge cases.

### `sources/desktop/gtk/testsuite/svg/renderer/linear-gradient9.svg`
- **Purpose:** Source for bbox-repeat stroke gradient.
- **Key symbols/config:** `x2='0.5' y2='0.5'` on marker rect stroke.
- **Integration/Risks/Study notes:** Good regression guard for bbox normalization on strokes.

### `sources/desktop/gtk/testsuite/svg/renderer/marker-cycles.errors`
- **Purpose:** Expected failure for self-referential marker cycle.
- **Key symbols/config:** `GTK_SVG_ERROR_INVALID_REFERENCE`.
- **Integration/Risks/Study notes:** Cycle detection in marker lookup is required to prevent recursion.

### `sources/desktop/gtk/testsuite/svg/renderer/marker-cycles.node`
- **Purpose:** Empty expected render due to invalid marker cycle.
- **Key symbols/config:** Blank.
- **Integration/Risks/Study notes:** Confirms renderer aborts problematic paint server cleanly.

### `sources/desktop/gtk/testsuite/svg/renderer/marker-cycles.svg`
- **Purpose:** Minimal marker self-reference cycle test.
- **Key symbols/config:** Polygon `id="a"` with `marker-start="url(#a)"`.
- **Integration/Risks/Study notes:** Direct recursion case for reference resolver.

### `sources/desktop/gtk/testsuite/svg/renderer/marker1.node`
- **Purpose:** Expected marker placement with `marker:url(...)` shorthand and `context-stroke`.
- **Key symbols/config:** Multiple transformed blue rounded-clips at rect corners + blue stroke.
- **Integration/Risks/Study notes:** Validates `orient="auto"`, marker placement on start/mid/end, and context paint inheritance.

### `sources/desktop/gtk/testsuite/svg/renderer/marker1.svg`
- **Purpose:** Source for userSpaceOnUse circular marker on rectangle.
- **Key symbols/config:** Marker circle with `fill='context-stroke'`; `paint-order='markers fill stroke'`.
- **Integration/Risks/Study notes:** Checks marker render order and context-stroke propagation.

### `sources/desktop/gtk/testsuite/svg/renderer/marker2.node`
- **Purpose:** Multi-stroke-width marker scaling test (`markerUnits='strokeWidth'`).
- **Key symbols/config:** Three nested rects (blue/purple/red) with differently scaled marker instances via transforms.
- **Integration/Risks/Study notes:** Ensures marker scale tracks stroke width and per-path marker-start/mid/end application.

### `sources/desktop/gtk/testsuite/svg/renderer/marker2.svg`
- **Purpose:** Source for strokeWidth marker units across multiple rectangles.
- **Key symbols/config:** Shared marker on three rects with stroke widths 3/2/1.
- **Integration/Risks/Study notes:** Good for proportional marker sizing regressions.

### `sources/desktop/gtk/testsuite/svg/renderer/marker3.node`
- **Purpose:** Marker test using polyline shape as marker content.
- **Key symbols/config:** Transformed tiny red vertical strokes at rectangle marker points.
- **Integration/Risks/Study notes:** Exercises marker path stroking (not just fills) and orientation.

### `sources/desktop/gtk/testsuite/svg/renderer/marker3.svg`
- **Purpose:** Source for stroked polyline marker.
- **Key symbols/config:** Marker contains `<polyline points='0 -5 0 5'>`.
- **Integration/Risks/Study notes:** Confirms marker children’s own stroke attrs are honored.

### `sources/desktop/gtk/testsuite/svg/renderer/marker4.node`
- **Purpose:** `auto-start-reverse` orientation test with filled/stroked polygon marker.
- **Key symbols/config:** Start/end marker transforms with opposite angles on line endpoints.
- **Integration/Risks/Study notes:** Tests start reversal semantics and marker `refX/refY` offset application.

### `sources/desktop/gtk/testsuite/svg/renderer/marker4.svg`
- **Purpose:** Source for reversed start marker orientation.
- **Key symbols/config:** Marker polygon, `orient='auto-start-reverse'`, user-space units.
- **Integration/Risks/Study notes:** Directional correctness is key; wrong sign causes mirrored arrowheads.

### `sources/desktop/gtk/testsuite/svg/renderer/marker5.node`
- **Purpose:** Marker viewport/viewBox clipping behavior test.
- **Key symbols/config:** Marker content rendered inside explicit `clip` region at each endpoint.
- **Integration/Risks/Study notes:** Verifies `viewBox` and marker viewport mapping with clipping.

### `sources/desktop/gtk/testsuite/svg/renderer/marker5.svg`
- **Purpose:** Source for marker `viewBox='0 5 10 10'` + `refY='0'`.
- **Key symbols/config:** Marker polygon y-centered around 0 with nontrivial viewBox.
- **Integration/Risks/Study notes:** Edge case for marker local coordinate normalization.

### `sources/desktop/gtk/testsuite/svg/renderer/marker6.node`
- **Purpose:** Marker overflow/AR-preservation test on polyline endpoints.
- **Key symbols/config:** `scale(3,1)` marker transforms, `clip` for overflow hidden behavior, included red center dot.
- **Integration/Risks/Study notes:** Combines `preserveAspectRatio='none'`, percentage refs, and overflow clipping.

### `sources/desktop/gtk/testsuite/svg/renderer/marker6.svg`
- **Purpose:** Source for complex marker viewport behavior.
- **Key symbols/config:** `overflow='hidden'`, `markerWidth/Height=30x10`, viewBox 10x10, red inner circle.
- **Integration/Risks/Study notes:** High risk area for marker clipping bounds and anisotropic scaling.

### `sources/desktop/gtk/testsuite/svg/renderer/marker7.node`
- **Purpose:** Marker scaling with `markerUnits='strokeWidth'` across multiple stroke widths.
- **Key symbols/config:** Three horizontal lines (2/3/4 px) and corresponding scaled triangular markers.
- **Integration/Risks/Study notes:** Confirms marker size increases with stroke width in predictable ratios.

### `sources/desktop/gtk/testsuite/svg/renderer/marker7.svg`
- **Purpose:** Source for strokeWidth marker scaling baseline.
- **Key symbols/config:** Tiny triangle marker with `refY=1`, reused on three polylines.
- **Integration/Risks/Study notes:** Reveals off-by-one scaling and ref-point bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/mask.node`
- **Purpose:** Luminance mask semantics test.
- **Key symbols/config:** `mask { mode:luminance; source: black circle; mask: rgba(255,0,128,0.5) circle }`.
- **Integration/Risks/Study notes:** Validates luminance conversion of colored semi-transparent mask.

### `sources/desktop/gtk/testsuite/svg/renderer/mask.svg`
- **Purpose:** Source for basic `<mask>` on circle.
- **Key symbols/config:** Masked black circle by pink 0.5-alpha circle.
- **Integration/Risks/Study notes:** Checks mask coordinate defaults and alpha/luminance interpretation.

### `sources/desktop/gtk/testsuite/svg/renderer/media.svg`
- **Purpose:** CSS media-query test for `prefers-color-scheme`.
- **Key symbols/config:** Two `@media` blocks selecting yellow for light and lightgreen otherwise.
- **Integration/Risks/Study notes:** Depends on test harness injecting color-scheme environment.

### `sources/desktop/gtk/testsuite/svg/renderer/media1.node`
- **Purpose:** Expected output for light scheme.
- **Key symbols/config:** Single yellow `color` node over top-left quarter.
- **Integration/Risks/Study notes:** Confirms media query evaluation path for light mode.

### `sources/desktop/gtk/testsuite/svg/renderer/media1.test`
- **Purpose:** Test manifest for light scheme run.
- **Key symbols/config:** `input=media.svg`, `reference=media1.node`, `color-scheme=light`.
- **Integration/Risks/Study notes:** Couples parser+style engine with test runner env injection.

### `sources/desktop/gtk/testsuite/svg/renderer/media2.node`
- **Purpose:** Expected output for dark scheme.
- **Key symbols/config:** Lightgreen `color` node.
- **Integration/Risks/Study notes:** Verifies negated media query branch.

### `sources/desktop/gtk/testsuite/svg/renderer/media2.test`
- **Purpose:** Test manifest for dark scheme run.
- **Key symbols/config:** `color-scheme=dark`, reference `media2.node`.
- **Integration/Risks/Study notes:** Ensures scheme switching produces deterministic render-tree change.

### `sources/desktop/gtk/testsuite/svg/renderer/meson.build`
- **Purpose:** Build/test registration for SVG renderer suite.
- **Key symbols/config:** Builds `test-svg-renderer`, enumerates large `test_data`, marks `nested-use` and `pattern-billion-laughs` as `slow`.
- **Integration/Risks/Study notes:** Core integration point with Meson TAP harness; missing/renamed files here silently skip coverage.

### `sources/desktop/gtk/testsuite/svg/renderer/more-filters.node`
- **Purpose:** Expected render tree for CSS-like `filter:` function chain.
- **Key symbols/config:** Uses `blur`, many `color-matrix` transforms, `opacity`, and deep nested composition equivalent to chained filters.
- **Integration/Risks/Study notes:** Good oracle for matrix coefficients and filter ordering; order mistakes produce large visual divergence.

### `sources/desktop/gtk/testsuite/svg/renderer/more-filters.svg`
- **Purpose:** Source using shorthand filter functions (`blur`, `brightness`, `contrast`, etc.).
- **Key symbols/config:** Ten circles plus one rect with full chained filter list.
- **Integration/Risks/Study notes:** Tests parser mapping from CSS filter syntax to internal node primitives.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-aspect-ratio.node`
- **Purpose:** Expected output for nested `<svg>` preserveAspectRatio modes.
- **Key symbols/config:** Direct color blocks and clipped/scaled shapes matching `meet`, `slice`, and `none`.
- **Integration/Risks/Study notes:** Verifies nested viewport transform derivation and clipping behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-aspect-ratio.svg`
- **Purpose:** Source with five nested SVGs using different preserveAspectRatio values.
- **Key symbols/config:** `xMinYMin meet`, `xMidYMid meet`, `xMaxYMax meet`, `none`, `xMidYMid slice`.
- **Integration/Risks/Study notes:** Major source of bugs in viewBox mapping.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-overflow.errors`
- **Purpose:** Expected parse warning for invalid overflow value.
- **Key symbols/config:** Invalid attribute error at `overflow`.
- **Integration/Risks/Study notes:** Confirms strict attribute validation while still rendering test scene.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-overflow.node`
- **Purpose:** Expected clipping behavior for nested SVG overflow variants.
- **Key symbols/config:** Mix of unclipped/`clip`-wrapped circles at five positions.
- **Integration/Risks/Study notes:** Distinguishes `visible` from hidden/scroll/auto/default clipping.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-overflow.svg`
- **Purpose:** Source for nested overflow handling.
- **Key symbols/config:** Child SVGs with `overflow=visible|hidden|scroll|auto|default`.
- **Integration/Risks/Study notes:** Includes intentionally invalid/ambiguous values to test fallback semantics.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-positioning.node`
- **Purpose:** Expected absolute placement of nested SVGs with mixed units.
- **Key symbols/config:** Colors/clip results at positions derived from percent and absolute lengths, including negatives.
- **Integration/Risks/Study notes:** Validates nested viewport origin computation and percentage resolution against outer viewport.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-positioning.svg`
- **Purpose:** Source covering nested SVG x/y/width/height positioning cases.
- **Key symbols/config:** Percent x/y, percent width/height, mixed units, zero and negative offsets.
- **Integration/Risks/Study notes:** Good coverage for coordinate resolver edge cases.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-viewbox.node`
- **Purpose:** Expected rendering for varied nested `viewBox` values.
- **Key symbols/config:** Scaled red rect, offset blue rect, negative-viewBox green circle, default-sized yellow rect.
- **Integration/Risks/Study notes:** Tests viewBox offset and implied viewport sizing defaults.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg-viewbox.svg`
- **Purpose:** Source for nested viewBox transform behavior.
- **Key symbols/config:** Multiple nested SVGs, including one lacking explicit width/height but having viewBox.
- **Integration/Risks/Study notes:** Default sizing rule handling is a common interoperability risk.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg.node`
- **Purpose:** Expected baseline nested SVG rendering with deep nesting and overflow interactions.
- **Key symbols/config:** Top-level clip, colored primitives, deep nested purple rect chain.
- **Integration/Risks/Study notes:** Integrates several nested-SVG semantics in one compact baseline.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-svg.svg`
- **Purpose:** Source for general nested SVG behavior.
- **Key symbols/config:** Nested viewBox, preserveAspectRatio none, overflow visible, deep nesting.
- **Integration/Risks/Study notes:** Useful catch-all regression scene.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-use.errors`
- **Purpose:** Expected repeated rendering failures under extreme recursive `<use>` expansion.
- **Key symbols/config:** Very long list of `GTK_SVG_ERROR_FAILED_RENDERING`.
- **Integration/Risks/Study notes:** Confirms robust failure reporting and bounded recursion/complexity handling.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-use.node.gz`
- **Purpose:** Compressed reference placeholder for nested-use test.
- **Key symbols/config:** Tiny gzip payload (effectively empty/minimal).
- **Integration/Risks/Study notes:** Paired with failure-heavy `.errors`; indicates non-render expectation rather than full image oracle.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-use.svg`
- **Purpose:** Pathological nested `<use>` explosion test.
- **Key symbols/config:** Levels `l0`…`l17`, each reusing prior level nine times with transforms.
- **Integration/Risks/Study notes:** Security/perf stress for recursion limits, cycle checks, and allocation caps.

### `sources/desktop/gtk/testsuite/svg/renderer/nested-use.test`
- **Purpose:** Harness entry for nested-use stress case.
- **Key symbols/config:** Input `nested-use.svg`, reference `nested-use.node.gz`.
- **Integration/Risks/Study notes:** Marked slow in Meson; likely for DoS-hardening regression checks.

### `sources/desktop/gtk/testsuite/svg/renderer/non-scaling-stroke.node`
- **Purpose:** Expected behavior for `vector-effect="non-scaling-stroke"`.
- **Key symbols/config:** Global non-uniform scale plus transformed sub-rectangles; one stroke compensates with inverse transform; gradient stroke fallback.
- **Integration/Risks/Study notes:** Complex transform compensation path; precision/order bugs are likely.

### `sources/desktop/gtk/testsuite/svg/renderer/non-scaling-stroke.svg`
- **Purpose:** Source comparing normal scaled stroke vs non-scaling stroke.
- **Key symbols/config:** Three rectangles; third uses `vector-effect="non-scaling-stroke"` and multi-paint `stroke="url(#gradient) green"`.
- **Integration/Risks/Study notes:** Also tests paint server fallback ordering for stroke paint.

### `sources/desktop/gtk/testsuite/svg/renderer/not-rendered.node`
- **Purpose:** Expected output for duplicate-ID/shadowing behavior.
- **Key symbols/config:** Only one visible green circle represented.
- **Integration/Risks/Study notes:** Confirms `<defs>` content with same ID does not render directly.

### `sources/desktop/gtk/testsuite/svg/renderer/not-rendered.svg`
- **Purpose:** Source with `<defs>` circle and visible circle sharing same `id`.
- **Key symbols/config:** `id='circle'` duplicated in defs and body.
- **Integration/Risks/Study notes:** Tests ID collision handling and “defs are non-rendered” rule.

### `sources/desktop/gtk/testsuite/svg/renderer/opacity.node`
- **Purpose:** Group opacity/fill-opacity propagation baseline.
- **Key symbols/config:** Three primitives with rgba alpha 0.75 (blue rect, red circle, green triangle).
- **Integration/Risks/Study notes:** Confirms inherited `fill-opacity` multiplies child fills.

### `sources/desktop/gtk/testsuite/svg/renderer/opacity.svg`
- **Purpose:** Source for inherited fill-opacity in `<g>`.
- **Key symbols/config:** `fill-opacity='0.75'` group containing rect/circle/path.
- **Integration/Risks/Study notes:** Verifies inheritance and compositing order.

### `sources/desktop/gtk/testsuite/svg/renderer/overflow.node`
- **Purpose:** Root SVG viewBox + overflow clipping test.
- **Key symbols/config:** Root `clip` to 100x100 with three circles; only center expected visible fully.
- **Integration/Risks/Study notes:** Exercises non-zero viewBox origin and overflow hidden clipping.

### `sources/desktop/gtk/testsuite/svg/renderer/overflow.svg`
- **Purpose:** Source for root overflow and shifted viewBox.
- **Key symbols/config:** `viewBox="100 0 100 100"` with circles at x≈49/149/249.
- **Integration/Risks/Study notes:** Good regression for viewport-to-user-space translation.

### `sources/desktop/gtk/testsuite/svg/renderer/paint-order.node`
- **Purpose:** Expected draw-order differences for `paint-order`.
- **Key symbols/config:** First circle default fill-over-stroke behavior; second circle with stroke-first then fill.
- **Integration/Risks/Study notes:** Confirms renderer honors paint-order per element.

### `sources/desktop/gtk/testsuite/svg/renderer/paint-order.svg`
- **Purpose:** Source for paint-order override.
- **Key symbols/config:** Two circles, second uses `paint-order='stroke fill'`.
- **Integration/Risks/Study notes:** Visual overlap at edges indicates correct order.

### `sources/desktop/gtk/testsuite/svg/renderer/paint-server-fallback.errors`
- **Purpose:** Expected invalid-reference diagnostics for missing paint servers.
- **Key symbols/config:** Three `GTK_SVG_ERROR_INVALID_REFERENCE`.
- **Integration/Risks/Study notes:** Confirms bad URLs are reported even when fallback color exists.

### `sources/desktop/gtk/testsuite/svg/renderer/paint-server-fallback.node`
- **Purpose:** Expected fallback fill results.
- **Key symbols/config:** First rect black (resolved `gpa:foreground`), second magenta fallback, third/fourth transparent none behavior.
- **Integration/Risks/Study notes:** Distinguishes explicit fallback color, fallback `none`, and missing fallback.

### `sources/desktop/gtk/testsuite/svg/renderer/paint-server-fallback.svg`
- **Purpose:** Source for `url(...) fallback` paint syntax.
- **Key symbols/config:** Rect fills with `url(...) magenta`, `url(...) none`, and no fallback.
- **Integration/Risks/Study notes:** Tests both reference resolution and fallback parser.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-billion-laughs.errors`
- **Purpose:** Expected repeated rendering failures for pathological pattern expansion.
- **Key symbols/config:** Many `GTK_SVG_ERROR_FAILED_RENDERING` entries.
- **Integration/Risks/Study notes:** DoS-hardening test for exponential pattern nesting.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-billion-laughs.svg`
- **Purpose:** Source generating extreme recursive pattern dependency graph.
- **Key symbols/config:** Pattern chain `z→i→h→...→a` with many internal rects each referencing previous.
- **Integration/Risks/Study notes:** Stresses recursion depth, memoization, and render budget controls.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-billion-laughs.test`
- **Purpose:** Harness registration for billion-laughs pattern stress.
- **Key symbols/config:** Input points to `.svg`; reference is compressed `.node.gz`.
- **Integration/Risks/Study notes:** Tagged slow in Meson; important security regression guard.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-fallback-cycles.errors`
- **Purpose:** Expected errors for cyclic pattern/gradient fallback references.
- **Key symbols/config:** `FAILED_UPDATE` plus repeated `FAILED_RENDERING`.
- **Integration/Risks/Study notes:** Tests cycle handling across mixed paint-server types.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-fallback-cycles.node`
- **Purpose:** Empty expected output due to unresolved cyclic paint servers.
- **Key symbols/config:** Blank file.
- **Integration/Risks/Study notes:** Confirms renderer fails safely without partial invalid paint output.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern-fallback-cycles.svg`
- **Purpose:** Source with self-referential pattern and mutual gradient/radial references.
- **Key symbols/config:** `pattern id="p" xlink:href="#p"`, `linearGradient l -> r`, `radialGradient r -> l`.
- **Integration/Risks/Study notes:** Validates cross-type cycle detection and fallback paint behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern1.node`
- **Purpose:** Baseline pattern tiling in user space.
- **Key symbols/config:** `repeat` over 100x100 with two tile colors at offsets.
- **Integration/Risks/Study notes:** Basic oracle for pattern tile composition.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern1.svg`
- **Purpose:** Source for simple userSpace pattern fill.
- **Key symbols/config:** 20x20 tile containing red and blue rects.
- **Integration/Risks/Study notes:** Entry-level pattern parsing/render test.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern2.node`
- **Purpose:** ObjectBoundingBox pattern-unit mapping baseline.
- **Key symbols/config:** Repeated 20% bbox tile; green rect + yellow circle proxy.
- **Integration/Risks/Study notes:** Verifies bbox-based tile sizing conversion.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern2.svg`
- **Purpose:** Source for patternUnits=`objectBoundingBox`.
- **Key symbols/config:** Width/height `0.2` with absolute child geometry.
- **Integration/Risks/Study notes:** Mix of normalized tile size and absolute pattern content coordinates.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern3.node`
- **Purpose:** Pattern transform rotation with clipped target.
- **Key symbols/config:** `clip` rect + rotated `repeat` bounds expanded to diagonal extent.
- **Integration/Risks/Study notes:** Tests patternTransform around specified pivot in world coordinates.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern3.svg`
- **Purpose:** Source for rotated stripe pattern fill.
- **Key symbols/config:** `patternTransform="rotate(45 100 100)"`.
- **Integration/Risks/Study notes:** Detects matrix origin handling bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern4.node`
- **Purpose:** Pattern with own `viewBox` scaling.
- **Key symbols/config:** 30x30 tile mapped from viewBox 10x10, yielding scaled sub-rect colors.
- **Integration/Risks/Study notes:** Validates pattern content viewport transforms.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern4.svg`
- **Purpose:** Source for pattern viewBox behavior.
- **Key symbols/config:** pattern tile 30x30 with `viewBox='0 0 10 10'`.
- **Integration/Risks/Study notes:** Coverage for pattern content scaling pipeline.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern5.node`
- **Purpose:** ObjectBoundingBox `patternContentUnits` test.
- **Key symbols/config:** `child-bounds` explicit mapping to 70x70 content area; cyan/magenta halves.
- **Integration/Risks/Study notes:** Checks content units normalization relative to paint target bbox.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern5.svg`
- **Purpose:** Source for objectBoundingBox pattern + objectBoundingBox content units.
- **Key symbols/config:** Pattern box at 0.1/0.1 size 0.7; children in 0..1 space.
- **Integration/Risks/Study notes:** High-value test for compounded normalized coordinate spaces.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern6.node`
- **Purpose:** Pattern fill clipped to ellipse path.
- **Key symbols/config:** `fill{ child:repeat{...circle tile...} path: ellipse }`.
- **Integration/Risks/Study notes:** Validates pattern sampling through non-rectangular fill paths.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern6.svg`
- **Purpose:** Source for circle-tile pattern on ellipse.
- **Key symbols/config:** 25x25 pattern with red circle+black stroke.
- **Integration/Risks/Study notes:** Tests path fill + pattern interplay and tile phase.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern7.node`
- **Purpose:** Rotated pattern clipped by circle.
- **Key symbols/config:** Root rounded-clip (circle), `transform: rotate(45)`, repeated green square tile.
- **Integration/Risks/Study notes:** Ensures rotation affects pattern coordinates, not clip geometry.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern7.svg`
- **Purpose:** Source for rotated square pattern in circle.
- **Key symbols/config:** `patternTransform='rotate(45)'`.
- **Integration/Risks/Study notes:** Catch regressions in pattern transform application order.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern8.node`
- **Purpose:** Pattern with tile `viewBox` and complex path tile content.
- **Key symbols/config:** Repeat over ellipse; each tile scales base triangle path with stroke and fill.
- **Integration/Risks/Study notes:** Tests pattern viewBox + tile scaling + stroked tile content.

### `sources/desktop/gtk/testsuite/svg/renderer/pattern8.svg`
- **Purpose:** Source for triangle pattern on ellipse with outer stroke.
- **Key symbols/config:** Pattern width/height `50px`, viewBox `0 0 10 10`, path triangle.
- **Integration/Risks/Study notes:** Exercises unit parsing (`px`) and pattern content scaling.

### `sources/desktop/gtk/testsuite/svg/renderer/percentage.node`
- **Purpose:** Percentage unit resolution baseline.
- **Key symbols/config:** Circle at 50%/50% radius 30%; rect at 0%/10% size 20%; inherited stroke opacity 75%.
- **Integration/Risks/Study notes:** Validates percent resolution against viewport and opacity percent parsing.

### `sources/desktop/gtk/testsuite/svg/renderer/percentage.svg`
- **Purpose:** Source for percentage coordinates/lengths/opacities.
- **Key symbols/config:** Group `stroke-opacity='75%'`, circle/rect with percentage geometry.
- **Integration/Risks/Study notes:** Catches percent-to-float conversion bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/polygon.node`
- **Purpose:** Polygon path closure baseline.
- **Key symbols/config:** Stroke path includes final `Z` close command.
- **Integration/Risks/Study notes:** Distinguishes polygon from polyline close behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/polygon.svg`
- **Purpose:** Source for polygon primitive.
- **Key symbols/config:** Four-point polygon, no fill, red stroke.
- **Integration/Risks/Study notes:** Simple primitive conversion check.

### `sources/desktop/gtk/testsuite/svg/renderer/polyline.node`
- **Purpose:** Polyline baseline.
- **Key symbols/config:** Same points as polygon but no `Z`.
- **Integration/Risks/Study notes:** Confirms open path behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/polyline.svg`
- **Purpose:** Source for polyline primitive.
- **Key symbols/config:** Four-point polyline, red stroke.
- **Integration/Risks/Study notes:** Companion to polygon closure test.

### `sources/desktop/gtk/testsuite/svg/renderer/pservers-grad-08-b.node`
- **Purpose:** Heavy paint-server test for linear gradients on text fill/stroke using embedded font.
- **Key symbols/config:** Gradient masks, embedded TTF data URI, explicit glyph index/advance arrays, stroke/fill text rendering, frame stroke.
- **Integration/Risks/Study notes:** High-complexity parser/render path: font decoding, glyph layout, gradient sampling, and text-as-mask/stroke.

### `sources/desktop/gtk/testsuite/svg/renderer/pservers-grad-08-b.svg`
- **Purpose:** Source testcase adapted from SVG 1.1 paint-server suite.
- **Key symbols/config:** Embedded `font-face`, scaled group, text with gradient fill and gradient stroke.
- **Integration/Risks/Study notes:** Validates compatibility with legacy conformance content and embedded font path.

### `sources/desktop/gtk/testsuite/svg/renderer/pservers-grad-11-b.node`
- **Purpose:** Heavy radial-gradient paint-server test for fills, strokes, and text.
- **Key symbols/config:** Multiple radial gradients (`Grad1..Grad4` equivalents), text glyph arrays with embedded font, masks for text gradient effects.
- **Integration/Risks/Study notes:** Broad integration surface across gradients + text shaping + stroke text.

### `sources/desktop/gtk/testsuite/svg/renderer/pservers-grad-11-b.svg`
- **Purpose:** Source testcase adapted from SVG paint-server radial gradient suite.
- **Key symbols/config:** Embedded font-face and four radial gradient scenarios (rect fill, rect stroke, text fill, text stroke).
- **Integration/Risks/Study notes:** Regression anchor for radial gradient mapping in several paint contexts.

### `sources/desktop/gtk/testsuite/svg/renderer/pseudo-classes.node`
- **Purpose:** CSS selector priority/pseudo-class matching baseline.
- **Key symbols/config:** First rect red, second yellow, linked circle blue.
- **Integration/Risks/Study notes:** Confirms `:first-child` specificity and `:link` application to `<a>` content.

### `sources/desktop/gtk/testsuite/svg/renderer/pseudo-classes.svg`
- **Purpose:** Source for pseudo-class style resolution.
- **Key symbols/config:** Style rules for `rect:first-child`, `rect`, and `:link`; two rects and one circle inside `<a>`.
- **Integration/Risks/Study notes:** Tests selector engine coverage beyond basic element selectors.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient1.node`
- **Purpose:** Baseline radial gradient fill in object bbox with aspect ratio scaling.
- **Key symbols/config:** `start` focal radius 40, `end` radius 100, `aspect-ratio:2`, duplicated stop offsets with hard boundaries.
- **Integration/Risks/Study notes:** Validates radial focal handling and elliptical gradient scaling.

### `sources/desktop/gtk/testsuite/svg/renderer/radial-gradient1.svg`
- **Purpose:** Source for objectBoundingBox radial gradient with focal radius (`fr`).
- **Key symbols/config:** `cx/cy/r=0.5`, `fr=0.2`, hard stop transitions at 0 and 0.5.
- **Integration/Risks/Study notes:** Core conformance test for focal point/radius mapping and stop edge handling.

