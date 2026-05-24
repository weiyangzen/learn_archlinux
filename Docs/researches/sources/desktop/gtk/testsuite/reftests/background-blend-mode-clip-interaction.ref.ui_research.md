# Research: sources/desktop/gtk/testsuite/reftests/background-blend-mode-clip-interaction.ref.ui

Source group: `group-010783-250e41b05f3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/reftests/721800-0px-dotted-border.css`
- Purpose & integration role: Styles the test case for bug 721800; verifies that a `0px` dotted border should render as no visible border.
- Key symbols/config & dependencies: Imports `reset-to-defaults.css`; `.broken { border: 0px dotted purple; }`.
- Risks & study notes: Any painted dotted artifact indicates border-width handling regression at zero width.

## `sources/desktop/gtk/testsuite/reftests/721800-0px-dotted-border.ref.ui`
- Purpose & integration role: Reference rendering (plain `GtkLabel`) for the 0px-border test.
- Key symbols/config & dependencies: Undecorated `GtkWindow`, single label “Hello World”, no style class.
- Risks & study notes: Baseline assumes default label visuals only.

## `sources/desktop/gtk/testsuite/reftests/721800-0px-dotted-border.ui`
- Purpose & integration role: Test UI that applies `.broken` class to the label and should match the reference.
- Key symbols/config & dependencies: Same structure as ref; label has style class `broken`.
- Risks & study notes: Mismatch vs ref means zero-width border still affects rendering.

## `sources/desktop/gtk/testsuite/reftests/README`
- Purpose & integration role: Defines reftest runner contract (`test.ui`, `test.ref.ui`, optional `test.css`) and image-diff workflow.
- Key symbols/config & dependencies: `gtk-reftest` snapshots first `GtkWindow` from each UI, bitwise compares outputs, writes `*.out/ref/diff.png`.
- Risks & study notes: Tests are strict bitwise comparisons; tiny rendering nondeterminism causes failures.

## `sources/desktop/gtk/testsuite/reftests/actionbar.css`
- Purpose & integration role: Neutral CSS for actionbar structural equivalence test.
- Key symbols/config & dependencies: Only imports `reset-to-defaults.css`.
- Risks & study notes: Keeps result focused on widget layout semantics, not theme noise.

## `sources/desktop/gtk/testsuite/reftests/actionbar.ref.ui`
- Purpose & integration role: Manual `GtkBox` layout that represents expected `GtkActionBar` visual arrangement.
- Key symbols/config & dependencies: Left group (1,2), centered button, right group (2,1).
- Risks & study notes: Encodes expected packing/order behavior of start/center/end slots.

## `sources/desktop/gtk/testsuite/reftests/actionbar.ui`
- Purpose & integration role: Uses real `GtkActionBar` with `child type="start|center|end"` and should match ref layout.
- Key symbols/config & dependencies: Five buttons distributed across action bar slots.
- Risks & study notes: Detects regressions in slot packing/alignment/order.

## `sources/desktop/gtk/testsuite/reftests/align-expand.sh`
- Purpose & integration role: Generator script for alignment/expand matrix reftests.
- Key symbols/config & dependencies: Emits GtkBuilder XML to stdout; supports methods `flags` and `alignment`; iterates `halign/valign` × `hexpand/vexpand`.
- Risks & study notes: Generated IDs and grid coordinates are systematic; script is canonical source for these test fixtures.

## `sources/desktop/gtk/testsuite/reftests/animation-direction.c`
- Purpose & integration role: Reftest helper callback for animation-direction tests when animations are disabled.
- Key symbols/config & dependencies: `strip_attributes_if_no_animation`, `reftest_inhibit_snapshot()`, clears label attributes, delayed `reftest_uninhibit_snapshot()`.
- Risks & study notes: Prevents false failures in no-animation environments; timing dependence (`500ms`) is intentional stabilization.

## `sources/desktop/gtk/testsuite/reftests/animation-direction.css`
- Purpose & integration role: Defines animation-direction/delay state space for labels.
- Key symbols/config & dependencies: `@keyframes anim` red→yellow midpoint flip; classes for `normal/reverse/alternate/alternate-reverse` and negative delays.
- Risks & study notes: Tiny `50.000001%` split is deliberate to force deterministic side of midpoint.

## `sources/desktop/gtk/testsuite/reftests/animation-direction.ref.ui`
- Purpose & integration role: Explicit expected color grid (via Pango foreground attributes) for animation-direction scenarios.
- Key symbols/config & dependencies: Many labels at fixed coordinates; map signal to `reftest:strip_attributes_if_no_animation`.
- Risks & study notes: Dense mapping ties each class/delay combo to expected static color.

## `sources/desktop/gtk/testsuite/reftests/animation-direction.ui`
- Purpose & integration role: Test grid assigning direction+delay classes to labels.
- Key symbols/config & dependencies: Class combinations mirror ref grid positions.
- Risks & study notes: Any wrong cell color reveals animation phase/direction computation regression.

## `sources/desktop/gtk/testsuite/reftests/animation-fill-mode-iteration-count.css`
- Purpose & integration role: Exercises `animation-fill-mode: both` with extreme positive/negative delays, direction, and fractional iteration counts.
- Key symbols/config & dependencies: Base `box` animation config; classes `.after/.before`, `.normal/.reverse/.alternate/.alternate-reverse`, `.x0/.x02/.x1/.x12/.x2/.x22`; reference color classes.
- Risks & study notes: Core risk area is fill-state resolution at non-integer iteration boundaries.

## `sources/desktop/gtk/testsuite/reftests/animation-fill-mode-iteration-count.ref.ui`
- Purpose & integration role: Hand-authored expected colors for full matrix of direction × delay-sign × iteration-count.
- Key symbols/config & dependencies: Labeled columns (`0x`, `⅕x`, `1x`, `1⅕x`, `2x`, `2⅕x`) and rows (directions); boxes use static color classes.
- Risks & study notes: Serves as oracle for complex timeline edge cases.

## `sources/desktop/gtk/testsuite/reftests/animation-fill-mode-iteration-count.ui`
- Purpose & integration role: Matrix test assigning dynamic animation classes for same coordinate system as ref.
- Key symbols/config & dependencies: Every box combines direction + before/after + iteration-count class.
- Risks & study notes: Regression surface is large; mismatches localize to specific timing math cases.

## `sources/desktop/gtk/testsuite/reftests/backdrop-opacity.css`
- Purpose & integration role: Compares equivalent opacity outcomes across `opacity`, `filter: opacity()`, and `backdrop-filter` compositions.
- Key symbols/config & dependencies: Global reset, striped window background, several named label styles, reference strip (`#reference`).
- Risks & study notes: Sensitive to filter composition order and whether widget opacity multiplies backdrop-filter opacity.

## `sources/desktop/gtk/testsuite/reftests/backdrop-opacity.ref.ui`
- Purpose & integration role: Single reference box (`name=reference`) representing expected combined output.
- Key symbols/config & dependencies: Undecorated window with one `GtkBox`.
- Risks & study notes: Baseline is synthetic; test UI must visually collapse to same strip.

## `sources/desktop/gtk/testsuite/reftests/backdrop-opacity.ui`
- Purpose & integration role: Five side-by-side labels using different opacity mechanisms expected to match reference aggregate look.
- Key symbols/config & dependencies: Names map directly to CSS selectors; one uses widget property `opacity=0.4`.
- Risks & study notes: Distinguishes CSS property semantics from Gtk widget property semantics.

## `sources/desktop/gtk/testsuite/reftests/background-area.css`
- Purpose & integration role: Tests `background-clip` behavior (`border-box`, `padding-box`, `content-box`) on buttons.
- Key symbols/config & dependencies: Colored window/button layers; `#reference1/2/3` emulate expected blends; `#reference3inner` simulates content-box fill.
- Risks & study notes: Alpha border blending and transparent content assumptions can regress easily.

## `sources/desktop/gtk/testsuite/reftests/background-area.ref.ui`
- Purpose & integration role: Constructed reference using special-named buttons and nested inner button for content-box case.
- Key symbols/config & dependencies: Vertical box of three fixed-size buttons; third contains inner child.
- Risks & study notes: Reference is compositional, not feature-under-test driven.

## `sources/desktop/gtk/testsuite/reftests/background-area.ui`
- Purpose & integration role: Direct test of three `background-clip` variants via button names.
- Key symbols/config & dependencies: Same sizing/stacking as ref; names `button1/2/3`.
- Risks & study notes: Must match reference’s manually composed border/background result.

## `sources/desktop/gtk/testsuite/reftests/background-blend-mode-clip-interaction.css`
- Purpose & integration role: Verifies interaction of multi-layer `background-clip` with `background-blend-mode`.
- Key symbols/config & dependencies: Test uses red base + yellow/white layers with multiply; reference window overrides to equivalent non-blended composition.
- Risks & study notes: Detects clip-per-layer ordering bugs in blending pipeline.

## `sources/desktop/gtk/testsuite/reftests/background-blend-mode-clip-interaction.ref.ui`
- Purpose & integration role: Reference window tagged `name=reference` to trigger alternate CSS path.
- Key symbols/config & dependencies: 50x50 undecorated window with one `GtkBox`.
- Risks & study notes: Relies entirely on selector `window#reference box`.

## `sources/desktop/gtk/testsuite/reftests/background-blend-mode-clip-interaction.ui`
- Purpose & integration role: Test window without reference name uses blended style path.
- Key symbols/config & dependencies: Same structure/size as ref.
- Risks & study notes: Pure style-engine equivalence check.

## `sources/desktop/gtk/testsuite/reftests/background-color-transparent.css`
- Purpose & integration role: Checks that `background-color: transparent` reveals underlying window color.
- Key symbols/config & dependencies: Purple window, blue default button, `.transparent` vs `.reference` class behavior.
- Risks & study notes: Transparent handling vs default fallback is historically error-prone.

## `sources/desktop/gtk/testsuite/reftests/background-color-transparent.ref.ui`
- Purpose & integration role: Baseline with second button forced to purple via `.reference`.
- Key symbols/config & dependencies: Two-row grid, opaque then “transparent” label text.
- Risks & study notes: Encodes intended visual of transparency as parent background.

## `sources/desktop/gtk/testsuite/reftests/background-color-transparent.ui`
- Purpose & integration role: Uses `.transparent` on second button; should equal ref.
- Key symbols/config & dependencies: Same grid structure and labels as ref.
- Risks & study notes: Difference indicates transparent incorrectly treated as blue/default fill.

## `sources/desktop/gtk/testsuite/reftests/background-image-multiple.css`
- Purpose & integration role: Tests multi-background layering, clip interactions, and transparent layer fallback.
- Key symbols/config & dependencies: `button1..5` define layered gradients; `ref*` selectors build equivalent flattened visuals.
- Risks & study notes: Layer order and clip list alignment are key failure points.

## `sources/desktop/gtk/testsuite/reftests/background-image-multiple.ref.ui`
- Purpose & integration role: Reference constructions including `GtkFixed` overlays to mimic layered backgrounds.
- Key symbols/config & dependencies: Three direct buttons + two fixed composite stacks.
- Risks & study notes: Serves as explicit oracle for compositing semantics.

## `sources/desktop/gtk/testsuite/reftests/background-image-multiple.ui`
- Purpose & integration role: Straight test using five styled buttons.
- Key symbols/config & dependencies: Vertical list with fixed dimensions matching ref.
- Risks & study notes: Should match composited reference despite simpler widget tree.

## `sources/desktop/gtk/testsuite/reftests/background-origin.css`
- Purpose & integration role: Exhaustive matrix for `background-origin` × `background-clip` combinations.
- Key symbols/config & dependencies: Nine button IDs, each origin/clip pair; uses `green-20x20.png`; reference uses pre-rendered `reference-background-origin.png`.
- Risks & study notes: Positioning area math and clip area interactions are primary regression targets.

## `sources/desktop/gtk/testsuite/reftests/background-origin.ref.ui`
- Purpose & integration role: Single tall reference button showing all expected cases baked into one image.
- Key symbols/config & dependencies: Fixed window size 154x680, button name `reference`.
- Risks & study notes: Snapshot fidelity depends on external reference PNG.

## `sources/desktop/gtk/testsuite/reftests/background-origin.ui`
- Purpose & integration role: Nine vertically stacked test buttons for each origin/clip case.
- Key symbols/config & dependencies: Uniform size, margins/spacings for deterministic geometry.
- Risks & study notes: Any spacing drift would misalign comparison with reference image strip.

## `sources/desktop/gtk/testsuite/reftests/background-position-repeat-bg.png`
- Purpose & integration role: Golden image asset used in repeat/no-repeat background-position test.
- Key symbols/config & dependencies: Small PNG generated by GIMP (metadata present).
- Risks & study notes: Binary fixture; accidental recompression/metadata changes can alter rendering comparisons.

## `sources/desktop/gtk/testsuite/reftests/background-position-repeat.css`
- Purpose & integration role: Tests `background-repeat: repeat no-repeat` and `background-position: left`.
- Key symbols/config & dependencies: `#button1` draws 1px red vertical line pattern; `#button1_ref` loads PNG fixture.
- Risks & study notes: Verifies repeat axis interpretation and left alignment behavior.

## `sources/desktop/gtk/testsuite/reftests/background-position-repeat.ref.ui`
- Purpose & integration role: Reference button using pre-rendered background PNG.
- Key symbols/config & dependencies: 40x41 button named `button1_ref`.
- Risks & study notes: Strictly depends on fixture accuracy.

## `sources/desktop/gtk/testsuite/reftests/background-position-repeat.ui`
- Purpose & integration role: Procedural CSS-generated equivalent of the reference image.
- Key symbols/config & dependencies: Same button geometry, name `button1`.
- Risks & study notes: Fails if repeat parsing or background-size precision is off.

## `sources/desktop/gtk/testsuite/reftests/background-position-simple.css`
- Purpose & integration role: Basic check for percentage `background-position` defaults on all widgets.
- Key symbols/config & dependencies: Global 20x20 gradient at `50%`; `#reference` overrides to explicit equivalent pattern.
- Risks & study notes: Ensures shorthand/default normalization yields expected centering.

## `sources/desktop/gtk/testsuite/reftests/background-position-simple.ref.ui`
- Purpose & integration role: Reference window named `reference` to activate alternate style.
- Key symbols/config & dependencies: 40x40 undecorated empty window.
- Risks & study notes: Minimal tree isolates window background behavior.

## `sources/desktop/gtk/testsuite/reftests/background-position-simple.ui`
- Purpose & integration role: Test window without reference name uses generic `*` rule.
- Key symbols/config & dependencies: Same dimensions as ref.
- Risks & study notes: Any difference points to percent-position handling on root.

## `sources/desktop/gtk/testsuite/reftests/background-position.css`
- Purpose & integration role: Tests multiple `background-position` syntaxes (percent, keywords, lengths incl. negatives).
- Key symbols/config & dependencies: Base red button + 20x20 green image; IDs `a..i` assign positions; reference uses lime buttons placed in fixed coordinates.
- Risks & study notes: Parses both two-value and keyword forms; off-by-one or anchor errors are common.

## `sources/desktop/gtk/testsuite/reftests/background-position.ref.ui`
- Purpose & integration role: Manual placement of 20x20 lime markers on red canvas for expected image positions.
- Key symbols/config & dependencies: `GtkFixed` with transformed child buttons.
- Risks & study notes: Acts as geometric oracle for each position syntax.

## `sources/desktop/gtk/testsuite/reftests/background-position.ui`
- Purpose & integration role: 3x3 grid of 40x40 buttons exercising position IDs `a..i`.
- Key symbols/config & dependencies: Each button named to bind CSS case.
- Risks & study notes: Comparison detects per-case parsing/placement regressions.

## `sources/desktop/gtk/testsuite/reftests/background-positioning-area-empty.ref.ui`
- Purpose & integration role: Empty-reference for a test where no visual difference is expected.
- Key symbols/config & dependencies: Undecorated window with single button.
- Risks & study notes: Used to assert “no-op” behavior in background positioning area edge case.

## `sources/desktop/gtk/testsuite/reftests/background-positioning-area-empty.ui`
- Purpose & integration role: Test UI identical to reference, likely validating parser acceptance without rendering side effects.
- Key symbols/config & dependencies: Same minimal button window.
- Risks & study notes: Any mismatch implies unintended default/style leakage.

## `sources/desktop/gtk/testsuite/reftests/background-repeat-clip.css`
- Purpose & integration role: Validates repeat tiling with `background-origin: content-box` and `background-clip: border-box`.
- Key symbols/config & dependencies: Global unset; pink window; grid gets repeated 10px purple tile; reference `box` plain purple.
- Risks & study notes: Ensures clip expansion fills border/padding as expected despite content-box origin.

## `sources/desktop/gtk/testsuite/reftests/background-repeat-clip.ref.ui`
- Purpose & integration role: Reference with plain `GtkBox` filling 100x100 window.
- Key symbols/config & dependencies: Undecorated fixed-size window.
- Risks & study notes: Equivalent-color assertion for tiling/clip combo.

## `sources/desktop/gtk/testsuite/reftests/background-repeat-clip.ui`
- Purpose & integration role: Test uses `GtkGrid` styled with repeated background and padding.
- Key symbols/config & dependencies: Same window dimensions as ref.
- Risks & study notes: Detects wrong clip/origin handling around padding.

## `sources/desktop/gtk/testsuite/reftests/background-repeat.css`
- Purpose & integration role: Tests `background-repeat` values (`no-repeat`, `repeat`, default behavior).
- Key symbols/config & dependencies: Uses ball PNGs; `#default` image should equal lime fallback in ref.
- Risks & study notes: Default repeat semantics are explicitly tested via `#default-ref`.

## `sources/desktop/gtk/testsuite/reftests/background-repeat.ref.ui`
- Purpose & integration role: Reference uses `GtkImage` widgets for exact expected repeated/non-repeated outputs.
- Key symbols/config & dependencies: Grid with two image assets and one plain lime button.
- Risks & study notes: Encodes expected sampling and repeat count in explicit rasters.

## `sources/desktop/gtk/testsuite/reftests/background-repeat.ui`
- Purpose & integration role: Three buttons styled by `no-repeat`, `repeat`, and default image rules.
- Key symbols/config & dependencies: Similar geometry to ref (with width differences where needed).
- Risks & study notes: Mismatch pinpoints repeat algorithm or default property behavior.

## `sources/desktop/gtk/testsuite/reftests/background-size-keywords.css`
- Purpose & integration role: Exercises keyword sizes `cover`, `contain`, `auto` for different image aspect ratios.
- Key symbols/config & dependencies: IDs `a..l`; reference selector block remaps each to concrete pixel size.
- Risks & study notes: Includes mixed assets (square, narrow, wide); catches aspect-ratio math errors.

## `sources/desktop/gtk/testsuite/reftests/background-size-keywords.ref.ui`
- Purpose & integration role: Reference grid named `reference` so CSS uses concrete `background-size` values.
- Key symbols/config & dependencies: 12 labeled buttons (A–L), fixed 40x30.
- Risks & study notes: Oracle for keyword-to-size resolution.

## `sources/desktop/gtk/testsuite/reftests/background-size-keywords.ui`
- Purpose & integration role: Same 12-button grid without reference name; uses keyword-based sizing.
- Key symbols/config & dependencies: Names `a..l` map to CSS cases.
- Risks & study notes: Detects keyword evaluation regressions.

## `sources/desktop/gtk/testsuite/reftests/background-size-zero.css`
- Purpose & integration role: Verifies `background-size: 0%` suppresses background image rendering.
- Key symbols/config & dependencies: `.background` has red base + blue image at zero size; `#reference` resets image/size.
- Risks & study notes: Confirms zero size behaves like no image contribution.

## `sources/desktop/gtk/testsuite/reftests/background-size-zero.ref.ui`
- Purpose & integration role: Reference window named `reference`.
- Key symbols/config & dependencies: Empty undecorated window.
- Risks & study notes: Baseline expects only non-image background effect.

## `sources/desktop/gtk/testsuite/reftests/background-size-zero.ui`
- Purpose & integration role: Test window (unnamed) using background class defaults.
- Key symbols/config & dependencies: Same minimal window shape.
- Risks & study notes: Any visible image indicates zero-size handling bug.

## `sources/desktop/gtk/testsuite/reftests/background-size.css`
- Purpose & integration role: Broad matrix of explicit `background-size` forms plus keyword cases.
- Key symbols/config & dependencies: Buttons `a..l`; reference block forces `auto` + `repeat: round`.
- Risks & study notes: Captures normalization across one-value/two-value and auto dimensions.

## `sources/desktop/gtk/testsuite/reftests/background-size.ref.ui`
- Purpose & integration role: Reference grid named `reference`; CSS remaps to expected baseline behavior.
- Key symbols/config & dependencies: 12 square buttons A–L.
- Risks & study notes: Ensures final visuals align with intended interpretation per case.

## `sources/desktop/gtk/testsuite/reftests/background-size.ui`
- Purpose & integration role: Test grid for IDs `a..l` under direct size rules.
- Key symbols/config & dependencies: Same geometry/labels as ref.
- Risks & study notes: Differences isolate per-size syntax issues.

## `sources/desktop/gtk/testsuite/reftests/background-window-transparent.css`
- Purpose & integration role: Confirms transparent child/window backgrounds reveal lime window background consistently.
- Key symbols/config & dependencies: `window { background-color: lime; }` and `#reference * { background-color: lime; }`.
- Risks & study notes: Tests implicit transparency propagation in container chain.

## `sources/desktop/gtk/testsuite/reftests/background-window-transparent.ref.ui`
- Purpose & integration role: Reference window named `reference` with `GtkViewport` child.
- Key symbols/config & dependencies: Undecorated minimal container.
- Risks & study notes: Selector-based forced background baseline.

## `sources/desktop/gtk/testsuite/reftests/background-window-transparent.ui`
- Purpose & integration role: Test variant without reference name.
- Key symbols/config & dependencies: Same structure as ref.
- Risks & study notes: Any mismatch indicates nontransparent default fill in viewport path.

## `sources/desktop/gtk/testsuite/reftests/bad-color-names.css`
- Purpose & integration role: Parser/robustness test for invalid/missing/cyclic color definitions.
- Key symbols/config & dependencies: `@define-color` to nonexistent/self/cycle names; gradient uses undefined tokens.
- Risks & study notes: Should fail gracefully without crashes or garbage rendering.

## `sources/desktop/gtk/testsuite/reftests/bad-color-names.ref.ui`
- Purpose & integration role: Empty 10x10 reference for “invalid CSS should not paint meaningful output.”
- Key symbols/config & dependencies: Bare undecorated window.
- Risks & study notes: Focus is stability and fallback behavior.

## `sources/desktop/gtk/testsuite/reftests/bad-color-names.ui`
- Purpose & integration role: Test UI identical to ref; CSS is the variable under test.
- Key symbols/config & dependencies: Same window geometry.
- Risks & study notes: Any visible divergence hints non-deterministic error fallback.

## `sources/desktop/gtk/testsuite/reftests/border-color-default.css`
- Purpose & integration role: Verifies unresolved border color falls back to default (current text color here).
- Key symbols/config & dependencies: `button { border-color: @doesnotexist; color: purple; }`; `#reference` explicit purple border.
- Risks & study notes: Tests fallback resolution path for invalid symbolic colors.

## `sources/desktop/gtk/testsuite/reftests/border-color-default.ref.ui`
- Purpose & integration role: Reference button with explicit `name=reference`.
- Key symbols/config & dependencies: Single button in undecorated window.
- Risks & study notes: Encodes expected fallback color concretely.

## `sources/desktop/gtk/testsuite/reftests/border-color-default.ui`
- Purpose & integration role: Test button relies on invalid border color fallback.
- Key symbols/config & dependencies: Same geometry as ref, no style name.
- Risks & study notes: Difference implies wrong default-color cascade.

## `sources/desktop/gtk/testsuite/reftests/border-corner-zero-width-rendering.css`
- Purpose & integration role: Ensures rounded-corner border rendering behaves when one or more sides effectively have zero interior width (via padding adjustments).
- Key symbols/config & dependencies: Classes `.top/.right/.bottom/.left` add 5px border and zero corresponding padding; global unset + yellow background.
- Risks & study notes: Corner join artifacts are likely regression points.

## `sources/desktop/gtk/testsuite/reftests/border-corner-zero-width-rendering.ref.ui`
- Purpose & integration role: Reference grid of 16 plain buttons (no side classes).
- Key symbols/config & dependencies: 4x4 layout, all identical labels.
- Risks & study notes: Baseline assumes class combinations should not alter final shape in this setup.

## `sources/desktop/gtk/testsuite/reftests/border-corner-zero-width-rendering.ui`
- Purpose & integration role: Applies all combinations of side classes across same 4x4 grid.
- Key symbols/config & dependencies: Buttons include permutations of `.top/.right/.bottom/.left`.
- Risks & study notes: Visual mismatches indicate incorrect border corner clipping/join logic.

## `sources/desktop/gtk/testsuite/reftests/border-half-pixel.css`
- Purpose & integration role: Tests rendering semantics of `0.5px` borders.
- Key symbols/config & dependencies: Test uses half-pixel red/blue borders; reference uses 1px with 50% alpha equivalents.
- Risks & study notes: Checks whether half-pixel maps to antialiased 1px coverage.

## `sources/desktop/gtk/testsuite/reftests/border-half-pixel.ref.ui`
- Purpose & integration role: Reference button with class name triggering alpha-border style.
- Key symbols/config & dependencies: Single undecorated window/button.
- Risks & study notes: Assumes specific rasterization model for fractional widths.

## `sources/desktop/gtk/testsuite/reftests/border-half-pixel.ui`
- Purpose & integration role: Test button using fractional border widths.
- Key symbols/config & dependencies: Same structure as ref.
- Risks & study notes: Platform raster differences can affect strict bitwise tests.

## `sources/desktop/gtk/testsuite/reftests/border-image-3-balls-green-squished.png`
- Purpose & integration role: Raster fixture representing vertically squished green triple-ball pattern.
- Key symbols/config & dependencies: PNG asset used in border/background repeat references.
- Risks & study notes: Asset integrity is critical; dimension/aspect must remain unchanged.

## `sources/desktop/gtk/testsuite/reftests/border-image-3-balls-green.png`
- Purpose & integration role: Base green triple-ball sprite used for repeat/background tests.
- Key symbols/config & dependencies: PNG fixture.
- Risks & study notes: Used as semantic visual primitive across multiple tests.

## `sources/desktop/gtk/testsuite/reftests/border-image-3-balls-yellow-squished.png`
- Purpose & integration role: Raster fixture for horizontally squished yellow triple-ball pattern.
- Key symbols/config & dependencies: PNG asset.
- Risks & study notes: Supports tests of size/contain/cover transformations.

## `sources/desktop/gtk/testsuite/reftests/border-image-3-balls-yellow.png`
- Purpose & integration role: Base yellow triple-ball sprite.
- Key symbols/config & dependencies: PNG fixture.
- Risks & study notes: Needed for background-size keyword matrix.

## `sources/desktop/gtk/testsuite/reftests/border-image-ball-green.png`
- Purpose & integration role: Single green ball image for no-repeat/repeat tests.
- Key symbols/config & dependencies: PNG fixture.
- Risks & study notes: Small assets magnify sampling/off-by-one errors.

## `sources/desktop/gtk/testsuite/reftests/border-image-ball-red.png`
- Purpose & integration role: Single red ball image used in repeat and size tests.
- Key symbols/config & dependencies: PNG fixture.
- Risks & study notes: Reference against procedural or repeated outcomes.

## `sources/desktop/gtk/testsuite/reftests/border-image-ball-yellow.png`
- Purpose & integration role: Single yellow ball sprite used in sizing/repeat comparisons.
- Key symbols/config & dependencies: PNG fixture.
- Risks & study notes: Color purity matters for bitwise comparisons.

## `sources/desktop/gtk/testsuite/reftests/border-image-balls.png`
- Purpose & integration role: Composite multi-ball texture used heavily in background-size tests.
- Key symbols/config & dependencies: Larger PNG fixture.
- Risks & study notes: Acts as aspect-ratio-sensitive source for cover/contain checks.

## `sources/desktop/gtk/testsuite/reftests/border-image-excess-size.css`
- Purpose & integration role: Tests oversized `border-image` slice value (`5000`) clamping/handling.
- Key symbols/config & dependencies: Box with black background, 1px border-image; grid reference styles lime children on black.
- Risks & study notes: Guards against overflow, invalid geometry, or crashes in border-image math.

## `sources/desktop/gtk/testsuite/reftests/border-image-excess-size.ref.ui`
- Purpose & integration role: Reference 2x2 grid of 1x1 lime boxes separated by black spacing.
- Key symbols/config & dependencies: `GtkGrid` with row/column spacing 8.
- Risks & study notes: Expected visual for extreme-slice fallback rendering.

## `sources/desktop/gtk/testsuite/reftests/border-image-excess-size.ui`
- Purpose & integration role: Test UI with one 10x10 `GtkBox` that receives extreme border-image style.
- Key symbols/config & dependencies: Minimal structure to isolate border behavior.
- Risks & study notes: Any malformed rendering indicates poor bounds handling.

## `sources/desktop/gtk/testsuite/reftests/border-image-url-scaled.css`
- Purpose & integration role: Validates `-gtk-scaled(url(...), url(@2))` border-image source selection/scaling.
- Key symbols/config & dependencies: `.button-image` uses scaled pair with slice 3; reference classes use solid RGB borders.
- Risks & study notes: HiDPI asset selection and slice scaling are key regression surfaces.

## `sources/desktop/gtk/testsuite/reftests/border-image-url-scaled.ref.ui`
- Purpose & integration role: Nested buttons with solid red/green/blue borders emulating expected scaled border-image result.
- Key symbols/config & dependencies: Three nested buttons each with different reference class.
- Risks & study notes: Encodes color-at-each-border-layer expectation.

## `sources/desktop/gtk/testsuite/reftests/border-image-url-scaled.ui`
- Purpose & integration role: Single button using `.button-image` scaled border-image style.
- Key symbols/config & dependencies: “Hello World” label, class `button-image`.
- Risks & study notes: Should visually match multi-layer reference composition.

## `sources/desktop/gtk/testsuite/reftests/border-image-url.css`
- Purpose & integration role: Basic `border-image: url(...)` functional equivalence test.
- Key symbols/config & dependencies: `.button-image` uses green image; `.button-not-image` uses solid lime with same border widths.
- Risks & study notes: Confirms border-image sampling produces expected uniform border color.

## `sources/desktop/gtk/testsuite/reftests/border-image-url.ref.ui`
- Purpose & integration role: Reference button styled with `.button-not-image`.
- Key symbols/config & dependencies: Focus widget set to button for deterministic state.
- Risks & study notes: Baseline for simple border-image URL pipeline.

## `sources/desktop/gtk/testsuite/reftests/border-image-url.ui`
- Purpose & integration role: Test button styled with `.button-image`.
- Key symbols/config & dependencies: Same label/focus/widget structure as ref.
- Risks & study notes: Any mismatch indicates border-image rendering/parsing issue.

## `sources/desktop/gtk/testsuite/reftests/border-radius-clamp.css`
- Purpose & integration role: Verifies border-radius clamping to widget size (25px requested vs expected 10px effective).
- Key symbols/config & dependencies: `.progressbar { border-radius:25px; }`; in `#reference` reduced to 10px.
- Risks & study notes: Tests geometry clamping per CSS/GTK rounding rules.

## `sources/desktop/gtk/testsuite/reftests/border-radius-clamp.ref.ui`
- Purpose & integration role: Reference progress bar in named window `reference`.
- Key symbols/config & dependencies: 150x20 bar, fraction 0.5.
- Risks & study notes: Effective radius in thin bars is easy to miscompute.

## `sources/desktop/gtk/testsuite/reftests/border-radius-clamp.ui`
- Purpose & integration role: Same progress bar without reference name; uses unclamped value path under test.
- Key symbols/config & dependencies: Identical dimensions/fraction.
- Risks & study notes: Must render same after clamp.

## `sources/desktop/gtk/testsuite/reftests/border-rgb.png`
- Purpose & integration role: 1x scale RGB border texture for scaled border-image test.
- Key symbols/config & dependencies: Tiny PNG asset.
- Risks & study notes: Pair-consistency with `border-rgb@2.png` is essential.

## `sources/desktop/gtk/testsuite/reftests/border-rgb@2.png`
- Purpose & integration role: 2x scale variant of RGB border texture.
- Key symbols/config & dependencies: HiDPI companion PNG.
- Risks & study notes: Wrong pixel mapping causes scaled-source test failures.

## `sources/desktop/gtk/testsuite/reftests/border-style-none.css`
- Purpose & integration role: Confirms `border-style:none` with nonzero width/radius behaves like zero-width solid border.
- Key symbols/config & dependencies: Test button has purple bg, red border color, none style; `#reference` uses solid+0 width.
- Risks & study notes: Ensures no stray border painting when style is none.

## `sources/desktop/gtk/testsuite/reftests/border-style-none.ref.ui`
- Purpose & integration role: Reference button named `reference`.
- Key symbols/config & dependencies: Single 144x144 button.
- Risks & study notes: Radius preservation without visible border is key.

## `sources/desktop/gtk/testsuite/reftests/border-style-none.ui`
- Purpose & integration role: Test button without reference name.
- Key symbols/config & dependencies: Same size/structure as ref.
- Risks & study notes: Any border pixels imply style-none bug.

## `sources/desktop/gtk/testsuite/reftests/border-style.css`
- Purpose & integration role: Tests per-side `border-style` composition by assembling four quadrants.
- Key symbols/config & dependencies: Classes for top-left/top-right/bottom-left/bottom-right; `.button-border` for reference.
- Risks & study notes: Verifies side-specific style mask and seam continuity.

## `sources/desktop/gtk/testsuite/reftests/border-style.ref.ui`
- Purpose & integration role: Reference single 40x40 button with full border.
- Key symbols/config & dependencies: Applies `.button-border`.
- Risks & study notes: Expected equivalent of 2x2 assembled quadrants.

## `sources/desktop/gtk/testsuite/reftests/border-style.ui`
- Purpose & integration role: Four 20x20 buttons with complementary side borders forming one full border square.
- Key symbols/config & dependencies: Grid arrangement with quadrant classes.
- Risks & study notes: Detects per-side border painting and adjacency artifacts.

## `sources/desktop/gtk/testsuite/reftests/box-flip.css`
- Purpose & integration role: Color coding for RTL box-flip behavior test.
- Key symbols/config & dependencies: Purple window background; named drawing areas `red/yellow/green` with fixed minimum sizes.
- Risks & study notes: Purely structural/layout test; colors aid positional verification.

## `sources/desktop/gtk/testsuite/reftests/box-flip.ref.ui`
- Purpose & integration role: Expected post-flip arrangement using explicit `margin-end` values.
- Key symbols/config & dependencies: Horizontal box with order green→yellow→red.
- Risks & study notes: Baseline corresponds to RTL-mirrored result of test UI.

## `sources/desktop/gtk/testsuite/reftests/box-flip.ui`
- Purpose & integration role: Applies reftest handlers to set default direction RTL on map and restore LTR on destroy.
- Key symbols/config & dependencies: Original order red→yellow→green with `margin-start`; signal handlers `set_default_direction_rtl/ltr`.
- Risks & study notes: Critical to restore global direction to avoid cross-test contamination.

## `sources/desktop/gtk/testsuite/reftests/box-opposite-natural-size1.ref.ui`
- Purpose & integration role: Reference for opposite-orientation natural size behavior (label + picture).
- Key symbols/config & dependencies: Horizontal box, long unwrapped label, picture `green-200x200.png` with `can-shrink=0`.
- Risks & study notes: Encodes target size negotiation outcome.

## `sources/desktop/gtk/testsuite/reftests/box-opposite-natural-size1.ui`
- Purpose & integration role: Test variant using wrapped label (`wrap=1`, `natural-wrap-mode=none`) and default picture shrink behavior.
- Key symbols/config & dependencies: Same text and picture asset as ref.
- Risks & study notes: Validates natural-size calculations under wrapping constraints.

## `sources/desktop/gtk/testsuite/reftests/box-opposite-natural-size2.ref.ui`
- Purpose & integration role: Reference for wrapped text natural-size in fixed-width window.
- Key symbols/config & dependencies: `default-width=200`; label with manual line breaks (`foo\nbar\nbaz`).
- Risks & study notes: Represents expected line breaking result.

## `sources/desktop/gtk/testsuite/reftests/box-opposite-natural-size2.ui`
- Purpose & integration role: Test label wraps automatically with `max-width-chars=4`.
- Key symbols/config & dependencies: Same window width as ref.
- Risks & study notes: Ensures wrap algorithm converges to reference line layout.

## `sources/desktop/gtk/testsuite/reftests/box-pseudo-classes.css`
- Purpose & integration role: Tests structural pseudo-classes (`:nth-child`, `:first-child`, `:last-child`) precedence/combination.
- Key symbols/config & dependencies: Ordered rules set colors; reference IDs map explicit colors.
- Risks & study notes: Rule order specificity interactions are the point under test.

## `sources/desktop/gtk/testsuite/reftests/box-pseudo-classes.ref.ui`
- Purpose & integration role: Explicit color-assigned reference buttons across multiple box child-count scenarios.
- Key symbols/config & dependencies: Several vertical boxes with button names like `purple/yellow/red/green/blue`.
- Risks & study notes: Encodes expected pseudo-class resolution for odd/even/first/last combinations.

## `sources/desktop/gtk/testsuite/reftests/box-pseudo-classes.ui`
- Purpose & integration role: Same widget structure without explicit names; CSS pseudo-classes decide colors.
- Key symbols/config & dependencies: Mirrors reference tree and child counts exactly.
- Risks & study notes: Any color mismatch indicates selector engine bug in positional pseudo-classes.

## `sources/desktop/gtk/testsuite/reftests/box-shadow-changes-modify-clip.css`
- Purpose & integration role: Checks that animated box-shadow changes update clip correctly.
- Key symbols/config & dependencies: Keyframes keep constant shadow; label animation with tiny delay; `.reference` disables animation and sets same shadow.
- Risks & study notes: Designed to catch stale clip regions during style/animation transitions.

## `sources/desktop/gtk/testsuite/reftests/box-shadow-changes-modify-clip.ref.ui`
- Purpose & integration role: Reference centered label with static `.reference` class.
- Key symbols/config & dependencies: 500x100 undecorated window.
- Risks & study notes: Baseline for post-animation-equivalent shadow.

## `sources/desktop/gtk/testsuite/reftests/box-shadow-changes-modify-clip.ui`
- Purpose & integration role: Test path with animation and snapshot inhibition helpers.
- Key symbols/config & dependencies: Window `map` signal `reftest:inhibit_for_3_frames`; label map signal `add_reference_class_if_no_animation`.
- Risks & study notes: Synchronization helpers reduce timing flakes from animation startup.

## `sources/desktop/gtk/testsuite/reftests/box-shadow-spec-inset.css`
- Purpose & integration role: Validates inset box-shadow rendering with and without spread across border/padding/content layers.
- Key symbols/config & dependencies: `.row1/.row2/.row3`, `.column1/.column2`; row2 inset offset, row3 inset with spread; several `reference-*` helper classes.
- Risks & study notes: Complex geometry; commented radius rules indicate historically tricky rounding cases.

## `sources/desktop/gtk/testsuite/reftests/box-shadow-spec-inset.ref.ui`
- Purpose & integration role: Manually composed reference for inset-shadow cases using `GtkFixed` overlays.
- Key symbols/config & dependencies: 3x2 grid of widgets; layered buttons simulate border/background/shadow stacking.
- Risks & study notes: High-fidelity oracle for spec-like inset behavior, especially around offsets/spread and radii.

