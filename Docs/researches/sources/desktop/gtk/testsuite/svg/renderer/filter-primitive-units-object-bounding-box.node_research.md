# Research: sources/desktop/gtk/testsuite/svg/renderer/filter-primitive-units-object-bounding-box.node

Source group: `group-010794-a192534d95d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/svg/renderer/attach-to-pattern.errors`
- **Purpose:** Expected parser diagnostics for invalid Grappa attachment usage.
- **Important symbols/config:** `GTK_SVG_ERROR_INVALID_ATTRIBUTE` on `pattern/d` and `pattern/gpa:states`; `GTK_SVG_ERROR_INVALID_REFERENCE`.
- **Dependencies / integration role:** Paired with `attach-to-pattern.svg` and `.node` to assert error reporting and fallback rendering.
- **Risks / study notes:** Confirms engine rejects unsupported attributes on `<pattern>` and unresolved `attach-to` target flow.

### `sources/desktop/gtk/testsuite/svg/renderer/attach-to-pattern.node`
- **Purpose:** Expected fallback render tree after invalid attachment input.
- **Important symbols/config:** `clip`, `rounded-clip`, red `color` at `(-5,0,10,10)`.
- **Dependencies / integration role:** Golden output for `attach-to-pattern.svg` under error conditions.
- **Risks / study notes:** Useful for verifying deterministic fallback placement despite attachment failure.

### `sources/desktop/gtk/testsuite/svg/renderer/attach-to-pattern.svg`
- **Purpose:** Negative test for Grappa attachment to an invalid pattern definition.
- **Important symbols/config:** `gpa:*` attrs, `<pattern id='line' d='...'>`, `<circle gpa:attach-to='line'>`.
- **Dependencies / integration role:** Input fixture driving `.errors` + `.node`.
- **Risks / study notes:** Uses nonstandard namespace/value combinations to stress validator paths.

### `sources/desktop/gtk/testsuite/svg/renderer/bad-filter.errors`
- **Purpose:** Expected diagnostics for malformed filter content.
- **Important symbols/config:** invalid `feFlood/flo` attribute and invalid `rect/width`.
- **Dependencies / integration role:** Assertion file for `bad-filter.svg` recovery behavior.
- **Risks / study notes:** Confirms parser survives corrupted tokens and emits location-aware errors.

### `sources/desktop/gtk/testsuite/svg/renderer/bad-filter.node`
- **Purpose:** Golden fallback render tree for severely malformed filter SVG.
- **Important symbols/config:** Multiple rotated `transform` blocks, many empty `container` nodes, partial color quads.
- **Dependencies / integration role:** Output expectation after parser recovery from `bad-filter.svg`.
- **Risks / study notes:** Good probe for “keep rendering after partial filter parse failure”.

### `sources/desktop/gtk/testsuite/svg/renderer/bad-filter.svg`
- **Purpose:** Corruption/fuzz-style SVG for filter parsing robustness.
- **Important symbols/config:** Broken XML/attributes (`flo...`, malformed `feMerge`, bad `transform`, `width="SgA"`).
- **Dependencies / integration role:** Drives `.errors` and fallback `.node`.
- **Risks / study notes:** High-value crash/regression corpus for tokenizer + attribute parser.

### `sources/desktop/gtk/testsuite/svg/renderer/bad-gradient.node`
- **Purpose:** Golden render tree for complex gradient-heavy scene with malformed gradient references in source.
- **Important symbols/config:** Extensive `linear-gradient`, `radial-gradient`, `opacity`, transformed sub-shapes.
- **Dependencies / integration role:** Expected output for `bad-gradient.svg` after gradient-reference recovery.
- **Risks / study notes:** Large fixture covering gradient inheritance, transforms, stroke/fill interplay.

### `sources/desktop/gtk/testsuite/svg/renderer/bad-gradient.svg`
- **Purpose:** Stress test for gradient templates/links with injected syntax breakage.
- **Important symbols/config:** Massive `<defs>` chain, many `href`-based gradients, malformed `linearGradient` block.
- **Dependencies / integration role:** Input for `bad-gradient.node` equivalence and parser resilience.
- **Risks / study notes:** Tests graceful degradation when one gradient definition is syntactically damaged.

### `sources/desktop/gtk/testsuite/svg/renderer/blend-mode-no-animation.test`
- **Purpose:** Test harness metadata for non-animated blend-mode case.
- **Important symbols/config:** `input=blend-mode.svg`, `reference=blend-mode.node`, `animation=false`.
- **Dependencies / integration role:** Connects fixture and golden tree in test runner.
- **Risks / study notes:** Guards against animation subsystem affecting static compositing output.

### `sources/desktop/gtk/testsuite/svg/renderer/blend-mode.node`
- **Purpose:** Expected render/compositing graph for `mix-blend-mode:multiply`.
- **Important symbols/config:** `isolation`, `blend mode:multiply`, `copy/paste`, overlapping circular clips.
- **Dependencies / integration role:** Golden node graph for `blend-mode.svg`.
- **Risks / study notes:** Isolation scope is critical; regressions often appear as wrong backdrop blending.

### `sources/desktop/gtk/testsuite/svg/renderer/blend-mode.svg`
- **Purpose:** Source fixture for circle overlap with CSS blend mode.
- **Important symbols/config:** Two circles, second has `style='mix-blend-mode: multiply'`.
- **Dependencies / integration role:** Parsed into blend graph checked by `.node`.
- **Risks / study notes:** Exercises CSS style-property mapping into renderer compositing ops.

### `sources/desktop/gtk/testsuite/svg/renderer/circle.node`
- **Purpose:** Golden output for basic circle fill/stroke behavior.
- **Important symbols/config:** `rounded-clip` black fill + red `stroke` path with arc shorthand conversion.
- **Dependencies / integration role:** Reference for `circle.svg`.
- **Risks / study notes:** Verifies default fill and stroke-path expansion for circles.

### `sources/desktop/gtk/testsuite/svg/renderer/circle.svg`
- **Purpose:** Minimal circle rendering fixture.
- **Important symbols/config:** `<circle cx=50 cy=50 r=20 stroke='red'/>` with implicit fill defaults.
- **Dependencies / integration role:** Input for `circle.node`.
- **Risks / study notes:** Useful sanity test for shape primitive conversion.

### `sources/desktop/gtk/testsuite/svg/renderer/circular.errors`
- **Purpose:** Expected errors for circular clip-path self-reference.
- **Important symbols/config:** `FAILED_UPDATE`, `FAILED_RENDERING`.
- **Dependencies / integration role:** Paired with `circular.svg`; `.node` intentionally empty.
- **Risks / study notes:** Critical cycle detection path.

### `sources/desktop/gtk/testsuite/svg/renderer/circular.node`
- **Purpose:** Empty expected render tree due fatal update/render failure.
- **Important symbols/config:** No nodes.
- **Dependencies / integration role:** Indicates test should not produce drawable output.
- **Risks / study notes:** Prevents accidental fallback drawing during cycle failures.

### `sources/desktop/gtk/testsuite/svg/renderer/circular.svg`
- **Purpose:** Circular `clipPath` dependency crash/regression fixture.
- **Important symbols/config:** `<rect clip-path='url(#clip)'>` inside `<clipPath id='clip'>`.
- **Dependencies / integration role:** Drives `circular.errors`.
- **Risks / study notes:** Validates recursion guard in reference resolver.

### `sources/desktop/gtk/testsuite/svg/renderer/clip.node`
- **Purpose:** Golden nested clip intersection behavior.
- **Important symbols/config:** Outer and inner `rounded-clip` circles with final black fill.
- **Dependencies / integration role:** Reference for `clip.svg`.
- **Risks / study notes:** Ensures correct clip stack composition.

### `sources/desktop/gtk/testsuite/svg/renderer/clip.svg`
- **Purpose:** Source for clip-path with two circles.
- **Important symbols/config:** `<clipPath>` circle at (40,40), clipped target circle at (60,60).
- **Dependencies / integration role:** Parses to nested clip nodes.
- **Risks / study notes:** Checks relative geometry and clip-space behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/clip2.node`
- **Purpose:** Golden for multi-shape clipPath interpreted as mask union.
- **Important symbols/config:** `mask` with source red circle and two black rect mask shapes.
- **Dependencies / integration role:** Reference for `clip2.svg`.
- **Risks / study notes:** Verifies multiple clip children combine as expected.

### `sources/desktop/gtk/testsuite/svg/renderer/clip2.svg`
- **Purpose:** Fixture for clip path containing two rectangles.
- **Important symbols/config:** `<clipPath>` with two `<rect>`, clipped red circle.
- **Dependencies / integration role:** Input for `clip2.node`.
- **Risks / study notes:** Distinguishes union-of-clip-shapes semantics.

### `sources/desktop/gtk/testsuite/svg/renderer/clip3.node`
- **Purpose:** Golden for `clip-rule` even-odd vs nonzero with transformed uses.
- **Important symbols/config:** Two masked circle regions + comparison geometries with stroke outlines.
- **Dependencies / integration role:** Reference for `clip3.svg`.
- **Risks / study notes:** Exercises fill-rule propagation through `clipPath` and `<use>`.

### `sources/desktop/gtk/testsuite/svg/renderer/clip3.svg`
- **Purpose:** Source fixture for clip-rule differences.
- **Important symbols/config:** `clip-rule='evenodd'` vs `nonzero`, reused path with inner hole.
- **Dependencies / integration role:** Converted to `mask/clip` graph in `.node`.
- **Risks / study notes:** Sensitive to winding implementation correctness.

### `sources/desktop/gtk/testsuite/svg/renderer/clip4.node`
- **Purpose:** Golden for clipPath referencing another clipPath through `<use>`.
- **Important symbols/config:** Red source color masked by transformed clipped rect.
- **Dependencies / integration role:** Reference for `clip4.svg`.
- **Risks / study notes:** Tests clip-on-use composition and nested reference resolution.

### `sources/desktop/gtk/testsuite/svg/renderer/clip4.svg`
- **Purpose:** Fixture for chained clip paths (`clip` uses `clip0`).
- **Important symbols/config:** `<use href='#rect' clip-path='url(#clip0)'>`.
- **Dependencies / integration role:** Input for clip nesting conversion.
- **Risks / study notes:** Guards against lost clip inheritance on `<use>` elements.

### `sources/desktop/gtk/testsuite/svg/renderer/clip5.node`
- **Purpose:** Large integration golden for clip-path variants, nested clips, masks, strokes.
- **Important symbols/config:** Many `rounded-clip`, `mask`, `transform`, even-odd path, frame stroke.
- **Dependencies / integration role:** Expected output for extensive `clip5.svg` conformance scene.
- **Risks / study notes:** High regression value for clip/mask ordering and coordinate-space transforms.

### `sources/desktop/gtk/testsuite/svg/renderer/clip5.svg`
- **Purpose:** Comprehensive clip-path conformance fixture.
- **Important symbols/config:** `clipCircle*`, `clipInClip1`, `clipOnClip1`, nested `<use>`, combined stroke/fill.
- **Dependencies / integration role:** Drives complex comparison against `clip5.node`.
- **Risks / study notes:** Broadly covers SVG clip inheritance and compositional edge cases.

### `sources/desktop/gtk/testsuite/svg/renderer/clip6.node`
- **Purpose:** Golden for `clipPathUnits` objectBoundingBox vs userSpaceOnUse.
- **Important symbols/config:** First clip converted via scaled transform; second via rotated user-space clip.
- **Dependencies / integration role:** Reference for `clip6.svg`.
- **Risks / study notes:** Validates unit conversion math and transform ordering.

### `sources/desktop/gtk/testsuite/svg/renderer/clip6.svg`
- **Purpose:** Source fixture targeting clipPathUnits behavior.
- **Important symbols/config:** `clip1` with `objectBoundingBox`, `clip2` with `userSpaceOnUse`.
- **Dependencies / integration role:** Input producing `clip6.node` geometry.
- **Risks / study notes:** Common source of off-by-scale/translation bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/clip7.errors`
- **Purpose:** Expected warning/error for invalid clip reference.
- **Important symbols/config:** `GTK_SVG_ERROR_INVALID_REFERENCE`.
- **Dependencies / integration role:** Paired with `clip7.svg` (unknown clip id usage).
- **Risks / study notes:** Ensures invalid refs are reported but scene still renders partially.

### `sources/desktop/gtk/testsuite/svg/renderer/clip7.node`
- **Purpose:** Golden for visibility/display/opacity/stroke cases within clip paths.
- **Important symbols/config:** Grid of clipped green/red cells, nested clips, frame strokes.
- **Dependencies / integration role:** Reference for `clip7.svg`.
- **Risks / study notes:** Encodes subtle rules: hidden/display-none clip children, stroke-only clipping influence.

### `sources/desktop/gtk/testsuite/svg/renderer/clip7.svg`
- **Purpose:** Detailed semantics fixture for clipPath content styling and invalid refs.
- **Important symbols/config:** `emptyclip`, `hiddenclip`, `displayclip`, `opacityclip`, `strokewidthclip`, unknown id.
- **Dependencies / integration role:** Drives `.errors` + `.node` behavior.
- **Risks / study notes:** High-value for standards edge semantics and compatibility behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/color-matrix.node`
- **Purpose:** Optimized expected color result of hue rotation filter.
- **Important symbols/config:** Final color `color(srgb -0.364963 0.443342 -0.362062)`.
- **Dependencies / integration role:** Reference for `color-matrix.svg`.
- **Risks / study notes:** Tests optimization path collapsing filter to direct color transform.

### `sources/desktop/gtk/testsuite/svg/renderer/color-matrix.svg`
- **Purpose:** Minimal `feColorMatrix type='hueRotate'` fixture.
- **Important symbols/config:** `values='120'`, `color-interpolation-filters='sRGB'`.
- **Dependencies / integration role:** Input mapped to optimized color node.
- **Risks / study notes:** Precision and color-space handling are key.

### `sources/desktop/gtk/testsuite/svg/renderer/color.node`
- **Purpose:** Golden for `currentColor` inheritance/override.
- **Important symbols/config:** Red block at top-left, blue block at bottom-right.
- **Dependencies / integration role:** Reference for `color.svg`.
- **Risks / study notes:** Confirms local `color` attribute overrides inherited group color.

### `sources/desktop/gtk/testsuite/svg/renderer/color.svg`
- **Purpose:** Fixture for `fill='currentColor'`.
- **Important symbols/config:** Parent `<g color='red'>`, second rect `color='blue'`.
- **Dependencies / integration role:** Input for `color.node`.
- **Risks / study notes:** Validates inheritance chain and property resolution precedence.

### `sources/desktop/gtk/testsuite/svg/renderer/conditional.node`
- **Purpose:** Expected result of `systemLanguage` conditional rendering and `<switch>`.
- **Important symbols/config:** Red rect (`en`), blue rect (`ru, en`), blue circle from switch.
- **Dependencies / integration role:** Reference for `conditional.svg`.
- **Risks / study notes:** Locale-dependent logic; ensures deterministic language selection in test environment.

### `sources/desktop/gtk/testsuite/svg/renderer/conditional.svg`
- **Purpose:** Condition-processing fixture.
- **Important symbols/config:** `systemLanguage` on rects and switch children.
- **Dependencies / integration role:** Input for conditional selection behavior.
- **Risks / study notes:** Tests parser’s language matching and switch first-valid-child semantics.

### `sources/desktop/gtk/testsuite/svg/renderer/crash-circular-use.errors`
- **Purpose:** Expected failure diagnostics for circular `<use>` graph.
- **Important symbols/config:** `FAILED_UPDATE`, `FAILED_RENDERING`.
- **Dependencies / integration role:** Paired with `crash-circular-use.svg`.
- **Risks / study notes:** Crash prevention for recursive symbol resolution.

### `sources/desktop/gtk/testsuite/svg/renderer/crash-circular-use.node`
- **Purpose:** Empty output expectation on fatal circular-use failure.
- **Important symbols/config:** No rendered nodes.
- **Dependencies / integration role:** Confirms no unsafe partial rendering.
- **Risks / study notes:** Ensures cycle detection short-circuits draw graph construction.

### `sources/desktop/gtk/testsuite/svg/renderer/crash-circular-use.svg`
- **Purpose:** Recursive `<use>` cycle fixture.
- **Important symbols/config:** `a->b->c->a` in `<defs>`.
- **Dependencies / integration role:** Input for cycle detection + error reporting.
- **Risks / study notes:** Canonical recursion crash test.

### `sources/desktop/gtk/testsuite/svg/renderer/crash1.errors`
- **Purpose:** Expected errors from malformed animation/reference usage.
- **Important symbols/config:** invalid reference plus two failed updates.
- **Dependencies / integration role:** With `crash1.svg` and fallback `crash1.node`.
- **Risks / study notes:** Ensures animation parse errors don’t crash render.

### `sources/desktop/gtk/testsuite/svg/renderer/crash1.node`
- **Purpose:** Fallback render tree from partially valid static geometry in crash input.
- **Important symbols/config:** clipped transformed line fill (red).
- **Dependencies / integration role:** Expected partial output despite animation errors.
- **Risks / study notes:** Verifies resilient recovery from bad animation elements.

### `sources/desktop/gtk/testsuite/svg/renderer/crash1.svg`
- **Purpose:** Mixed valid path with malformed animation references/options.
- **Important symbols/config:** bad `href='#$ath0'`, complex animate/transform/motion tags.
- **Dependencies / integration role:** Drives crash-handling path.
- **Risks / study notes:** Tests unsupported/invalid animation attribute handling breadth.

### `sources/desktop/gtk/testsuite/svg/renderer/crash2.errors`
- **Purpose:** Detailed expected parse diagnostics for heavily corrupted XML.
- **Important symbols/config:** invalid `svg/height`, `svg/pathLength`, invalid element, invalid syntax.
- **Dependencies / integration role:** Pair with empty `.node` for non-renderable input.
- **Risks / study notes:** Fuzz corpus coverage for parser hardening.

### `sources/desktop/gtk/testsuite/svg/renderer/crash2.node`
- **Purpose:** Empty expected render tree for unrecoverable malformed source.
- **Important symbols/config:** none.
- **Dependencies / integration role:** Confirms parser abort path produces no draw output.
- **Risks / study notes:** Prevents undefined behavior on garbage input.

### `sources/desktop/gtk/testsuite/svg/renderer/crash2.svg`
- **Purpose:** Deliberately corrupted SVG/animation syntax fuzz case.
- **Important symbols/config:** binary garbage fragments, malformed tags/attrs/values.
- **Dependencies / integration role:** Input for robust error recovery expectations.
- **Risks / study notes:** Essential for tokenizer/parser memory-safety regressions.

### `sources/desktop/gtk/testsuite/svg/renderer/crash3.errors`
- **Purpose:** Expected errors from invalid filter matrix values and bad references.
- **Important symbols/config:** `feColorMatrix/values` invalid, invalid reference, failed rendering.
- **Dependencies / integration role:** Paired with `crash3.svg` and fallback `.node`.
- **Risks / study notes:** Captures filter graph validation + failure propagation.

### `sources/desktop/gtk/testsuite/svg/renderer/crash3.node`
- **Purpose:** Partial/fallback node graph for complex filter operations.
- **Important symbols/config:** `component-transfer`, reused `"node1"`, clip+container.
- **Dependencies / integration role:** Expected fallback if parts of filter chain fail.
- **Risks / study notes:** Checks node aliasing/reuse and color-state handling under error paths.

### `sources/desktop/gtk/testsuite/svg/renderer/crash3.svg`
- **Purpose:** Complex filter stack with mixed valid/invalid primitives.
- **Important symbols/config:** many `fe*` nodes including invalid attrs (`no-composite`, bad table/function combos).
- **Dependencies / integration role:** Stress input for filter parser and execution graph.
- **Risks / study notes:** High combinatorial coverage for filter primitive compatibility.

### `sources/desktop/gtk/testsuite/svg/renderer/dashes.node`
- **Purpose:** Golden for dashed stroke and dash-offset rendering.
- **Important symbols/config:** blue dashed path (`dash 10 10`), black dashed with `dash-offset 10`.
- **Dependencies / integration role:** Reference for `dashes.svg`.
- **Risks / study notes:** Useful for phase alignment regressions in stroker.

### `sources/desktop/gtk/testsuite/svg/renderer/dashes.svg`
- **Purpose:** Simple stroke-dasharray fixture.
- **Important symbols/config:** two horizontal paths with distinct dash offsets.
- **Dependencies / integration role:** Input mapped to `dashes.node`.
- **Risks / study notes:** Checks color parsing (`black` keyword vs rgb) and dash semantics.

### `sources/desktop/gtk/testsuite/svg/renderer/ellipse.node`
- **Purpose:** Golden for filled ellipse path conversion.
- **Important symbols/config:** red horizontal ellipse + blue vertical ellipse as path arcs.
- **Dependencies / integration role:** Reference for `ellipse.svg`.
- **Risks / study notes:** Verifies arc approximation and fill overlap ordering.

### `sources/desktop/gtk/testsuite/svg/renderer/ellipse.svg`
- **Purpose:** Basic ellipse primitive fixture.
- **Important symbols/config:** two ellipses with swapped radii.
- **Dependencies / integration role:** Input for shape-to-path conversion test.
- **Risks / study notes:** Helps catch radii axis mixups.

### `sources/desktop/gtk/testsuite/svg/renderer/ellipse2.node`
- **Purpose:** Golden for large ellipse clipped to viewport.
- **Important symbols/config:** outer clip (290x250), black filled ellipse path.
- **Dependencies / integration role:** Reference for `ellipse2.svg`.
- **Risks / study notes:** Tests clipping with geometry extending outside viewBox.

### `sources/desktop/gtk/testsuite/svg/renderer/ellipse2.svg`
- **Purpose:** Single black ellipse fixture at edge cases of viewport coverage.
- **Important symbols/config:** `cx=246`, `cy=122`, `rx=96`, `ry=96`.
- **Dependencies / integration role:** Input for `ellipse2.node`.
- **Risks / study notes:** Confirms bounds and clip interaction precision.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-blend.node`
- **Purpose:** Golden for `feBlend mode='multiply'`.
- **Important symbols/config:** `blend` op with red bottom flood and blue top rect, `color-state: srgb-linear`.
- **Dependencies / integration role:** Reference for `filter-blend.svg`.
- **Risks / study notes:** Color-space choice can shift expected multiplied color.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-blend.svg`
- **Purpose:** Filter blend fixture combining source and flood.
- **Important symbols/config:** `feFlood result='red'`, `feBlend in=SourceGraphic`.
- **Dependencies / integration role:** Input for blend filter mapping.
- **Risks / study notes:** Validates primitive result naming and default input wiring.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-blur-edgemode.node`
- **Purpose:** Golden for Gaussian blur edge modes (`duplicate`, `wrap`, default).
- **Important symbols/config:** `repeat: pad` for duplicate, absent repeat for others, transformed comparison blocks.
- **Dependencies / integration role:** Reference for `filter-blur-edgemode.svg`.
- **Risks / study notes:** Edge behavior and clip bounds are frequent backend differences.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-blur-edgemode.svg`
- **Purpose:** Comparative blur edgeMode fixture.
- **Important symbols/config:** three filters: `edgeMode=duplicate`, `wrap`, none.
- **Dependencies / integration role:** Input for blur boundary handling tests.
- **Risks / study notes:** Detects implementation gaps for `wrap`.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-color-matrix.node`
- **Purpose:** Golden for multiple `feColorMatrix` modes.
- **Important symbols/config:** explicit 4 matrix3d transforms (matrix/saturate/hueRotate/luminanceToAlpha).
- **Dependencies / integration role:** Reference for `filter-color-matrix.svg`.
- **Risks / study notes:** Precision and matrix construction correctness critical.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-color-matrix.svg`
- **Purpose:** Source fixture for matrix/saturate/hueRotate/luminanceToAlpha.
- **Important symbols/config:** four separate filters applied to red rects.
- **Dependencies / integration role:** Input for color-matrix conversion verification.
- **Risks / study notes:** Cross-checks all color-matrix type handlers.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-combined.node`
- **Purpose:** Golden for multi-stage shadow-like filter (blur+offset+flood+composite+merge).
- **Important symbols/config:** `mask` of offset blurred node and direct `"node1"` overlay.
- **Dependencies / integration role:** Reference for `filter-combined.svg`.
- **Risks / study notes:** Integration of multiple primitives and result chaining semantics.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-combined.svg`
- **Purpose:** Combined filter pipeline fixture.
- **Important symbols/config:** `feGaussianBlur`, `feOffset`, `feFlood`, `feComposite operator='in'`, `feMerge`.
- **Dependencies / integration role:** Input for merged shadow + source behavior.
- **Risks / study notes:** Result naming and ordering dependencies are easy to regress.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-component-transfer.node`
- **Purpose:** Golden for `feComponentTransfer` variants.
- **Important symbols/config:** `table`, `gamma`, `linear`, `discrete` channel functions.
- **Dependencies / integration role:** Reference for `filter-component-transfer.svg`.
- **Risks / study notes:** Channel-specific transforms and interpolation correctness.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-component-transfer.svg`
- **Purpose:** Source fixture for component-transfer function modes.
- **Important symbols/config:** four filter defs each targeting red channel or RGB.
- **Dependencies / integration role:** Input for component transfer mapping.
- **Risks / study notes:** Confirms defaults for unspecified channels.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-composite.node`
- **Purpose:** Golden for `feComposite` operators (`over`, `in`, `out`, `atop`, `xor`).
- **Important symbols/config:** mask/composite nodes, explicit isolation for operators needing backdrop semantics.
- **Dependencies / integration role:** Reference for `filter-composite.svg`.
- **Risks / study notes:** Operator mapping and alpha inversion behaviors are subtle.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-composite.svg`
- **Purpose:** Composite operator comparison fixture.
- **Important symbols/config:** five filters with different `operator` values.
- **Dependencies / integration role:** Input for composite-operator conformance.
- **Risks / study notes:** Good for validating Porter-Duff logic.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-dropshadow.node`
- **Purpose:** Golden for `feDropShadow` on circle and rounded rect.
- **Important symbols/config:** `shadow` node with `rgba(255,0,0,0.5) 8 8 16`, clipped regions.
- **Dependencies / integration role:** Reference for `filter-dropshadow.svg`.
- **Risks / study notes:** Blur radius/stdDeviation mapping and filter region clipping.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-dropshadow.svg`
- **Purpose:** Drop-shadow filter fixture.
- **Important symbols/config:** `feDropShadow` with flood color/opac, stdDeviation, dx/dy.
- **Dependencies / integration role:** Input for shadow primitive implementation.
- **Risks / study notes:** Tests both curved and rounded-corner geometry.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-empty.errors`
- **Purpose:** Expected warning for nonexistent filter reference in scene.
- **Important symbols/config:** `GTK_SVG_ERROR_INVALID_REFERENCE`.
- **Dependencies / integration role:** Linked to `filter-empty.svg` where one element references `#notthere`.
- **Risks / study notes:** Confirms unknown filter fallback to unfiltered rendering.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-empty.node`
- **Purpose:** Golden for empty/no-op filters and missing filter fallback.
- **Important symbols/config:** Circles, text glyph runs (embedded font), comparison labels, frame.
- **Dependencies / integration role:** Reference for `filter-empty.svg`.
- **Risks / study notes:** Also validates embedded font decode/text path in same fixture.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-empty.svg`
- **Purpose:** Comprehensive fixture for null filters, tiny filter regions, missing filter IDs.
- **Important symbols/config:** `<filter id='null'>`, `<filter id='nullreg' ...>`, missing `#notthere`.
- **Dependencies / integration role:** Drives `.errors` and complex visual comparison.
- **Risks / study notes:** Tests filter fallback plus text/font embedding robustness.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-fill-paint.node`
- **Purpose:** Golden for using `FillPaint` as filter input with blur/merge.
- **Important symbols/config:** Blurred blue/red/gradient regions + source shapes overlaid.
- **Dependencies / integration role:** Reference for `filter-fill-paint.svg`.
- **Risks / study notes:** Validates paint-server sampling as filter input, not just SourceGraphic.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-fill-paint.svg`
- **Purpose:** `feGaussianBlur in="FillPaint"` fixture.
- **Important symbols/config:** Three rects (solid/gradient) each filtered by same pipeline.
- **Dependencies / integration role:** Input for fill-paint filter semantics.
- **Risks / study notes:** Gradient fill handling through FillPaint often backend-specific.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-flood.node`
- **Purpose:** Golden for `feFlood` overriding source appearance.
- **Important symbols/config:** single semi-transparent red color bounds.
- **Dependencies / integration role:** Reference for `filter-flood.svg`.
- **Risks / study notes:** Confirms default flood region and alpha application.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-flood.svg`
- **Purpose:** Minimal flood filter fixture.
- **Important symbols/config:** `flood-color="red"` + `flood-opacity="0.5"`.
- **Dependencies / integration role:** Input for flood primitive handling.
- **Risks / study notes:** Verifies source is replaced if no merge/composite reintroduces it.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-gaussian-blur.node`
- **Purpose:** Golden for standard Gaussian blur.
- **Important symbols/config:** clip region + blur radius 6 around blue square with transparent pad.
- **Dependencies / integration role:** Reference for `filter-gaussian-blur.svg`.
- **Risks / study notes:** Transparent padding prevents clip-edge artifacts; tests kernel spread.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-gaussian-blur.svg`
- **Purpose:** Basic blur filter fixture.
- **Important symbols/config:** `stdDeviation=3` on blue rect.
- **Dependencies / integration role:** Input for blur conversion.
- **Risks / study notes:** Checks stdDeviation-to-node blur scaling.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-image-shenanigans.node`
- **Purpose:** Golden for `feImage` cropping/positioning at 9 grid positions.
- **Important symbols/config:** 3x3 clipped/transformed copies of a 4-color quadrant texture.
- **Dependencies / integration role:** Reference for `filter-image-shenanigans.svg`.
- **Risks / study notes:** Strong coverage for percentage x/y/width/height interpretation in filter image sampling.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-image-shenanigans.svg`
- **Purpose:** Source for `feImage href='#foo'` region extraction tests.
- **Important symbols/config:** 9 filters (`topleft..bottomright`) with varying percentage windows.
- **Dependencies / integration role:** Input for feImage coordinate-space validation.
- **Risks / study notes:** Detects off-by-one and bbox normalization bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-image.node`
- **Purpose:** Golden for data-URI image loading via `feImage`.
- **Important symbols/config:** `texture` memory blob (decoded 32x32 RGBA) scaled by `3.125`.
- **Dependencies / integration role:** Reference for `filter-image.svg`.
- **Risks / study notes:** Tests image decode pipeline + texture upload path.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-image.svg`
- **Purpose:** `feImage` with embedded PNG data URI fixture.
- **Important symbols/config:** `<feImage href='data:image/png;base64,...'>`.
- **Dependencies / integration role:** Input for image decoding inside filters.
- **Risks / study notes:** Validates large data URI handling and filter result application.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-merge.node`
- **Purpose:** Golden for `feMerge` ordering (flood + offset + source).
- **Important symbols/config:** base red block, offset clipped blue `"node1"`, direct `"node1"` on top.
- **Dependencies / integration role:** Reference for `filter-merge.svg`.
- **Risks / study notes:** Merge node order is visually critical; regression-prone.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-merge.svg`
- **Purpose:** Merge primitive fixture.
- **Important symbols/config:** `feOffset`, `feFlood`, three `feMergeNode`s.
- **Dependencies / integration role:** Input for merge semantics.
- **Risks / study notes:** Exercises `in` chain and implicit SourceGraphic naming.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-offset.node`
- **Purpose:** Golden for offset + hueRotate with default primitive units.
- **Important symbols/config:** blue source `"node1"` plus color-matrix transformed translated copy.
- **Dependencies / integration role:** Reference for `filter-offset.svg`.
- **Risks / study notes:** Validates offset coordinates in user-space default primitive units.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-offset.svg`
- **Purpose:** Offset + color matrix merge fixture.
- **Important symbols/config:** `feOffset dx=10 dy=10`, `feColorMatrix hueRotate 45`, merge with source.
- **Dependencies / integration role:** Input for offset composition.
- **Risks / study notes:** Tests primitive result chaining and merge overlays.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-offset2.node`
- **Purpose:** Golden for offset with `primitiveUnits='objectBoundingBox'`.
- **Important symbols/config:** translated copy by ~12 units from normalized `dx=0.3 dy=0.3`.
- **Dependencies / integration role:** Reference for `filter-offset2.svg`.
- **Risks / study notes:** Key unit conversion test (bbox-scaled offsets).

### `sources/desktop/gtk/testsuite/svg/renderer/filter-offset2.svg`
- **Purpose:** Offset fixture using objectBoundingBox primitive units.
- **Important symbols/config:** `feOffset dx='0.3' dy='0.3'`.
- **Dependencies / integration role:** Input for normalized-offset math.
- **Risks / study notes:** Common mismatch across engines; high-value conformance case.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-primitive-units-object-bounding-box.node`
- **Purpose:** Golden for flood region expressed in objectBoundingBox units.
- **Important symbols/config:** red color bounds `26..74` equivalent.
- **Dependencies / integration role:** Reference for paired SVG.
- **Risks / study notes:** Confirms primitive units scale by target bbox.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-primitive-units-object-bounding-box.svg`
- **Purpose:** Primitive units objectBoundingBox flood fixture.
- **Important symbols/config:** `primitiveUnits="objectBoundingBox"`, `x/y/width/height` in [0..1].
- **Dependencies / integration role:** Input for unit conversion test.
- **Risks / study notes:** Tests normalized coordinate interpretation.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-primitive-units-user-space-on-use.node`
- **Purpose:** Golden for flood region in user-space units.
- **Important symbols/config:** red bounds exactly `30,30,40,40`.
- **Dependencies / integration role:** Reference for paired SVG.
- **Risks / study notes:** Contrast case against objectBoundingBox behavior.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-primitive-units-user-space-on-use.svg`
- **Purpose:** Primitive units userSpaceOnUse flood fixture.
- **Important symbols/config:** absolute numeric flood region.
- **Dependencies / integration role:** Input for primitive unit selector logic.
- **Risks / study notes:** Ensures no bbox scaling when user-space selected.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-tile.node`
- **Purpose:** Golden for `feTile` repetition.
- **Important symbols/config:** `repeat` bounds 4..16 around 10x10 blue source.
- **Dependencies / integration role:** Reference for `filter-tile.svg`.
- **Risks / study notes:** Tests tile extents and source region reuse.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-tile.svg`
- **Purpose:** Tile filter primitive fixture.
- **Important symbols/config:** `feTile` with region `x=0 y=0 width=20 height=20`.
- **Dependencies / integration role:** Input for tile behavior.
- **Risks / study notes:** Good for checking repeated sampling boundaries.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-combined.node`
- **Purpose:** Golden covering all combinations of `filterUnits` and `primitiveUnits`.
- **Important symbols/config:** four clipped translated blocks with different offset magnitudes.
- **Dependencies / integration role:** Reference for `filter-units-combined.svg`.
- **Risks / study notes:** Consolidated unit-math regression detector.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-combined.svg`
- **Purpose:** Multi-case units fixture.
- **Important symbols/config:** `filter1..filter4` varying `filterUnits`/`primitiveUnits`.
- **Dependencies / integration role:** Input for combined unit transformation logic.
- **Risks / study notes:** Useful for quickly pinpointing which units path regressed.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-object-bounding-box.node`
- **Purpose:** Golden for blur with objectBoundingBox filter region scaling.
- **Important symbols/config:** nested clip to `20..110`, blur radius `20`.
- **Dependencies / integration role:** Reference for paired SVG.
- **Risks / study notes:** Verifies expanded filter region from bbox percentages.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-object-bounding-box.svg`
- **Purpose:** ObjectBoundingBox filterUnits blur fixture.
- **Important symbols/config:** `x=0 y=0 width=1.5 height=1.5`, `stdDeviation=10`.
- **Dependencies / integration role:** Input for filter region mapping.
- **Risks / study notes:** Sensitive to bbox origin/size mapping.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-user-space-on-use.node`
- **Purpose:** Golden for blur with user-space filter region.
- **Important symbols/config:** clip `10..110`, blur `10`.
- **Dependencies / integration role:** Reference for paired SVG.
- **Risks / study notes:** Distinguishes absolute-region clipping from bbox-relative region.

### `sources/desktop/gtk/testsuite/svg/renderer/filter-units-user-space-on-use.svg`
- **Purpose:** UserSpaceOnUse filterUnits blur fixture.
- **Important symbols/config:** `x=10 y=10 width=100 height=100`.
- **Dependencies / integration role:** Input for region clipping semantics.
- **Risks / study notes:** Checks consistent absolute units handling.

### `sources/desktop/gtk/testsuite/svg/renderer/filter.node`
- **Purpose:** Golden for CSS shorthand `filter='blur(2)'`.
- **Important symbols/config:** `blur:4` wrapping red circle with green stroke + semi-transparent green dot.
- **Dependencies / integration role:** Reference for `filter.svg`.
- **Risks / study notes:** Confirms CSS filter shorthand conversion and blur scaling.

### `sources/desktop/gtk/testsuite/svg/renderer/filter.svg`
- **Purpose:** Minimal CSS blur filter fixture.
- **Important symbols/config:** group-level `filter='blur(2)'`.
- **Dependencies / integration role:** Input for simple CSS-to-renderer filter path.
- **Risks / study notes:** Distinct from SVG `<filter>` element pipeline.

### `sources/desktop/gtk/testsuite/svg/renderer/font-size-units.node`
- **Purpose:** Golden for `em`, relative keyword sizes (`smaller`, `large`) in reused symbol.
- **Important symbols/config:** pink rectangles at expected heights: 20,30,40,33.333,15.9996.
- **Dependencies / integration role:** Reference for `font-size-units.svg`.
- **Risks / study notes:** Validates inherited font-size cascade and relative scaling factors.

### `sources/desktop/gtk/testsuite/svg/renderer/font-size-units.svg`
- **Purpose:** Source fixture for font-size unit semantics.
- **Important symbols/config:** `<use>` with varying `font-size` (`px`, `smaller`, `large`), `1em` rect height.
- **Dependencies / integration role:** Input for text/layout sizing conversion.
- **Risks / study notes:** Emphasizes symbol reuse with context-dependent font metrics.

### `sources/desktop/gtk/testsuite/svg/renderer/fonts.node`
- **Purpose:** Golden text output using embedded Cantarell font and weight/size variants.
- **Important symbols/config:** `text` nodes with explicit glyph indices, embedded font data URI.
- **Dependencies / integration role:** Reference for `fonts.svg`.
- **Risks / study notes:** Exercises font embedding, glyph selection, weight/size resolution.

### `sources/desktop/gtk/testsuite/svg/renderer/fonts.svg`
- **Purpose:** Font rendering fixture with embedded font-face and nested weight/size changes.
- **Important symbols/config:** `font-family='Cantarell'`, `font-weight='bolder'`, numeric weight `666`, relative sizes.
- **Dependencies / integration role:** Input for text shaping and CSS font property mapping.
- **Risks / study notes:** Useful for style inheritance and computed font selection regression detection.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment1.node`
- **Purpose:** Golden for Grappa attachment at start of path (`attach-pos=0`).
- **Important symbols/config:** red circle transformed to line start with `rotate(45)`.
- **Dependencies / integration role:** Reference for `gpa-attachment1.svg`.
- **Risks / study notes:** Validates path tangent alignment and attach-position interpolation.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment1.svg`
- **Purpose:** Grappa extension fixture for attachment at path start.
- **Important symbols/config:** `gpa:attach-to='line'`, `gpa:attach-pos='0'`.
- **Dependencies / integration role:** Input for extension-specific attach transform.
- **Risks / study notes:** Nonstandard namespace behavior; extension compatibility specific.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment2.node`
- **Purpose:** Golden for mid-path attachment (`attach-pos=0.5`).
- **Important symbols/config:** red marker transformed to around `(50,50)` with 45° orientation.
- **Dependencies / integration role:** Reference for `gpa-attachment2.svg`.
- **Risks / study notes:** Confirms interpolation continuity and orientation.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment2.svg`
- **Purpose:** Grappa attachment midpoint fixture.
- **Important symbols/config:** `gpa:attach-pos='0.5'`.
- **Dependencies / integration role:** Input for positional interpolation test.
- **Risks / study notes:** Checks normalized path-length handling.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment3.node`
- **Purpose:** Golden for endpoint attachment (`attach-pos=1`).
- **Important symbols/config:** red marker placed near `(90,90)` rotated with path direction.
- **Dependencies / integration role:** Reference for `gpa-attachment3.svg`.
- **Risks / study notes:** Endpoint tangent behavior can differ if path closure/degenerate logic regresses.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-attachment3.svg`
- **Purpose:** Grappa attachment endpoint fixture.
- **Important symbols/config:** `gpa:attach-pos='1'`.
- **Dependencies / integration role:** Input for path-end attachment test.
- **Risks / study notes:** Completes start/mid/end coverage triad.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color1.node`
- **Purpose:** Golden for Grappa foreground color substitution.
- **Important symbols/config:** full red fill.
- **Dependencies / integration role:** Reference for `gpa-color1.svg` with test-supplied color.
- **Risks / study notes:** Extension attribute should map to external `colors=` harness value.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color1.svg`
- **Purpose:** Basic Grappa color attribute fixture.
- **Important symbols/config:** `gpa:fill='foreground'`.
- **Dependencies / integration role:** Input for color injection test.
- **Risks / study notes:** Verifies custom namespace parsing even without full SVG namespace declaration complexity.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color1.test`
- **Purpose:** Harness metadata for GPA color substitution test.
- **Important symbols/config:** `colors=red`.
- **Dependencies / integration role:** Supplies external color context to resolve `gpa:foreground`.
- **Risks / study notes:** Confirms runtime-provided palette integration.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color2.node`
- **Purpose:** Golden showing style precedence over CSS/presentation when foreground URL fallback involved.
- **Important symbols/config:** final green fill.
- **Dependencies / integration role:** Reference for precedence test in `gpa-color2.svg`.
- **Risks / study notes:** Encodes property precedence rules with custom paint server URL syntax.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color2.svg`
- **Purpose:** Precedence fixture: style attr vs class CSS vs presentation (`fill`).
- **Important symbols/config:** `style="fill: green"`, class `.ocean{fill:blue}`, `fill='url(#gpa:foreground) black'`.
- **Dependencies / integration role:** Input for precedence resolution under GPA extensions.
- **Risks / study notes:** Complex fallback chain can hide parser precedence bugs.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color2.test`
- **Purpose:** Harness metadata documenting expected precedence order.
- **Important symbols/config:** comment `style > css > presentation`, `colors=red`.
- **Dependencies / integration role:** Confirms foreground input does not override higher-precedence style value.
- **Risks / study notes:** Useful spec note embedded as executable expectation.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color3.node`
- **Purpose:** Golden where explicit `gpa:fill` should override style/CSS.
- **Important symbols/config:** final red fill.
- **Dependencies / integration role:** Reference for `gpa-color3.svg`.
- **Risks / study notes:** Complements previous precedence test by elevating GPA attribute priority.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color3.svg`
- **Purpose:** Fixture with competing fill declarations plus explicit `gpa:fill='red'`.
- **Important symbols/config:** class/style plus custom GPA attribute.
- **Dependencies / integration role:** Input for extension-priority resolution.
- **Risks / study notes:** Detects precedence regressions in custom attribute handling.

### `sources/desktop/gtk/testsuite/svg/renderer/gpa-color3.test`
- **Purpose:** Harness metadata for GPA precedence override case.
- **Important symbols/config:** comment `gpa attr > style > CSS`.
- **Dependencies / integration role:** Encodes expected resolution order for test runner.
- **Risks / study notes:** Documents intended behavior for future implementers.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-templates1.node`
- **Purpose:** Golden for gradient template inheritance (`href`) and transforms.
- **Important symbols/config:** linear/radial gradients with many stops, transformed paths, translated lower facets.
- **Dependencies / integration role:** Reference for `gradient-templates1.svg`.
- **Risks / study notes:** Exercises templated gradient definitions and user-space gradientUnits.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-templates1.svg`
- **Purpose:** Source fixture for gradient templates and reuse chains.
- **Important symbols/config:** `linearGradient`/`radialGradient` with `href='#d/#e/#f'`, transformed fills.
- **Dependencies / integration role:** Input for gradient inheritance and transform resolution.
- **Risks / study notes:** Good coverage for template fallback and linked-stop propagation.

### `sources/desktop/gtk/testsuite/svg/renderer/gradient-templates2.node`
- **Purpose:** Large golden render tree for another gradient-template-heavy icon scene.
- **Important symbols/config:** many linked gradients, opacities, strokes, nested transforms, radial shadow.
- **Dependencies / integration role:** Likely reference for a paired gradient-template SVG chunk in suite.
- **Risks / study notes:** High-complexity fixture; ideal for regression bisecting in gradient/stroke pipeline.

