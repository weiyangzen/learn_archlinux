# Research: sources/desktop/gtk/testsuite/gsk/opaque/composite-source-all-opaque-with-complex-mask.node

Source group: `group-010756-50bd8111b4b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/opaque/backdrop-blur-with-replace.node`
- **Purpose:** Exercises opacity analysis for a backdrop-style blur composed via `copy/paste`, then clipped/masked and composited with `operator: source`.
- **Important symbols/config:** Two `repeat` backgrounds (pattern + border), `blur: 6` over `paste` bounds `50 50 200 100`, translucent overlay `#FFF2`, text, rounded mask `clip: 60 60 180 80 / 40`, composite `operator: source`.
- **Dependencies:** GSK node types `repeat`, `conic-gradient`, `border`, `copy`, `paste`, `blur`, `container`, `rounded-clip`, `composite`.
- **Integration role:** High-complexity regression case for “opaque region” inference under filter + masking + source replacement.
- **Risks:** Misclassification of opacity when blur or semi-transparent overlay is present; `source` semantics can override intuitive alpha expectations.
- **Study notes:** Track whether analysis is geometric (mask clip) vs pixel-accurate (blur bleed).

### `sources/desktop/gtk/testsuite/gsk/opaque/composite-source-all-opaque-with-complex-mask.node`
- **Purpose:** Checks that `composite` with `operator: source` and a complex `fill` path mask still yields correct opaque coverage.
- **Important symbols/config:** Base red backdrop; source child is white; mask path draws a blocky glyph-like shape.
- **Dependencies:** `composite`, `fill` path parser, source operator blending rules.
- **Integration role:** Validates mask-path handling in opacity determination.
- **Risks:** Path winding/coverage edge errors can produce false opaque regions.
- **Study notes:** Compare expected opaque shape to path extents, not full `32x32`.

### `sources/desktop/gtk/testsuite/gsk/opaque/container-fully-opaque.node`
- **Purpose:** Verifies fully-opaque detection through `container`, forced through a `repeat` wrapper.
- **Important symbols/config:** Comment explicitly states `repeat` is used to trigger fully opaque check; two adjacent opaque color tiles.
- **Dependencies:** `container` child union logic, `repeat` opacity propagation.
- **Integration role:** Targeted regression for container + repeat interaction.
- **Risks:** Engine may treat container as partial if child union logic is conservative.
- **Study notes:** Important hint is in-file comment; this is a behavior trigger test.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-color.node`
- **Purpose:** Empty/default `color` node behavior under opacity analysis.
- **Important symbols/config:** `color { }` with no bounds/color.
- **Dependencies:** Default property initialization and validation path.
- **Integration role:** Parser/analysis robustness test for underspecified node.
- **Risks:** Crash or undefined bounds if defaults are mishandled.
- **Study notes:** Expect graceful “non-contributing” result unless defaults define visible output.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-conic-gradient.node`
- **Purpose:** Empty `conic-gradient` node handling.
- **Important symbols/config:** `conic-gradient { }` no center/stops/bounds.
- **Dependencies:** Gradient defaults and stop handling.
- **Integration role:** Negative/robustness case for gradient node opacity path.
- **Risks:** Missing-stop assertions or NaN geometry in fallback code.
- **Study notes:** Useful for verifying parser rejects or safely neutralizes incomplete gradients.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-linear-gradient.node`
- **Purpose:** Empty `linear-gradient` robustness case.
- **Important symbols/config:** No gradient parameters supplied.
- **Dependencies:** Gradient node defaults.
- **Integration role:** Ensures no hard failure in opacity analysis with missing fields.
- **Risks:** Incorrect assumption of full opacity from implicit defaults.
- **Study notes:** Pair with other `empty-*gradient` files for consistency checks.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-radial-gradient.node`
- **Purpose:** Empty `radial-gradient` handling in parser + opaque-region logic.
- **Important symbols/config:** Completely empty node body.
- **Dependencies:** Radial gradient default radius/center logic.
- **Integration role:** Defensive test for malformed/minimal scene descriptions.
- **Risks:** Division-by-zero or invalid radius defaults.
- **Study notes:** Confirm behavior parity with empty linear/conic cases.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-texture-scale.node`
- **Purpose:** Empty `texture-scale` node handling.
- **Important symbols/config:** `texture-scale { }` with no texture/bounds/filter.
- **Dependencies:** Texture source validation and scale-node defaults.
- **Integration role:** Guards against crashes in texture-scaling opacity path.
- **Risks:** Null texture dereference or accidental opaque assumption.
- **Study notes:** Likely expected to contribute no opaque area.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty-texture.node`
- **Purpose:** Empty `texture` node robustness test.
- **Important symbols/config:** `texture { }`.
- **Dependencies:** Texture node creation without backing image.
- **Integration role:** Baseline invalid/minimal texture case for opaque computation.
- **Risks:** Uninitialized size/alpha metadata.
- **Study notes:** Check if engine treats absent texture as transparent/no-op.

### `sources/desktop/gtk/testsuite/gsk/opaque/empty.node`
- **Purpose:** Completely empty scene file handling.
- **Important symbols/config:** No nodes at all.
- **Dependencies:** File parser and empty-scene execution path.
- **Integration role:** Sentinel for “no content” stability.
- **Risks:** Parser expecting at least one node.
- **Study notes:** Expected opaque region should be empty.

### `sources/desktop/gtk/testsuite/gsk/opaque/grid.node`
- **Purpose:** Tests multi-node coverage and occlusion in a quadrant grid over a pre-existing covered node.
- **Important symbols/config:** Black center square `30 30 40 40`; four quadrant color tiles via two containers.
- **Dependencies:** Draw order, container child composition, region union/subsumption.
- **Integration role:** Checks whether later opaque tiles correctly cover earlier content.
- **Risks:** Incorrect z-order interpretation across sibling containers.
- **Study notes:** “covered node” comment indicates occlusion is intentional.

### `sources/desktop/gtk/testsuite/gsk/opaque/horizontal-merge-backwards-overlap.node`
- **Purpose:** Horizontal opaque-rect merge when submitted in reverse order with overlaps.
- **Important symbols/config:** Four `color` rects, each width `50`, shifted by `25` from right to left.
- **Dependencies:** Rectangle merge normalization independent of insertion order.
- **Integration role:** Regression for backward-ordered overlap merging.
- **Risks:** Order-sensitive merge producing fragmented regions.
- **Study notes:** Final union should be contiguous despite reverse declaration.

### `sources/desktop/gtk/testsuite/gsk/opaque/horizontal-merge-backwards.node`
- **Purpose:** Horizontal merge of adjacent strips in reverse declaration order.
- **Important symbols/config:** Four non-overlapping `25x50` strips from x=75 down to x=0.
- **Dependencies:** Adjacency merge logic and sort normalization.
- **Integration role:** Confirms exact-edge merges don’t depend on input order.
- **Risks:** Off-by-one/edge-touch rules may leave seams.
- **Study notes:** No overlap, purely adjacency-focused.

### `sources/desktop/gtk/testsuite/gsk/opaque/horizontal-merge-overlap.node`
- **Purpose:** Horizontal merge with forward-order overlapping rectangles.
- **Important symbols/config:** Four `50x50` rects at x=0,25,50,75.
- **Dependencies:** Overlap coalescing.
- **Integration role:** Baseline overlap merge behavior (forward order).
- **Risks:** Producing too many retained sub-rectangles.
- **Study notes:** Compare with backwards-overlap counterpart.

### `sources/desktop/gtk/testsuite/gsk/opaque/horizontal-merge.node`
- **Purpose:** Horizontal merge for perfectly adjacent non-overlapping rectangles.
- **Important symbols/config:** Four `25x50` tiles spanning `0..100`.
- **Dependencies:** Rectangle adjacency policy.
- **Integration role:** Canonical simple merge test.
- **Risks:** Strict overlap-only policy would fail to merge touching edges.
- **Study notes:** Expected result is one `100x50` opaque run.

### `sources/desktop/gtk/testsuite/gsk/opaque/horizontal-overlap.node`
- **Purpose:** Verifies overlap handling between two shifted opaque rectangles with explicit colors.
- **Important symbols/config:** Lime `0 0 50 50`, red `40 10 50 50`; file header indicates expected extents `0 10 90 40`.
- **Dependencies:** Region intersection/union math.
- **Integration role:** Tests non-axis-aligned overlap offsets in one dimension.
- **Risks:** Confusion between scene bounds and overlap bounds.
- **Study notes:** Commented header likely encodes expected opaque region for assertions.

### `sources/desktop/gtk/testsuite/gsk/opaque/not-near.node`
- **Purpose:** Ensures distant opaque rects are not incorrectly merged.
- **Important symbols/config:** Main `50x50` at origin plus tiny rect at x=1000.
- **Dependencies:** Spatial indexing / merge threshold logic.
- **Integration role:** Anti-overmerge regression case.
- **Risks:** Numeric overflow or heuristic “nearby” thresholds collapsing far geometry.
- **Study notes:** Good canary for coordinate-scale robustness.

### `sources/desktop/gtk/testsuite/gsk/opaque/paste.node`
- **Purpose:** Tests `copy/paste` opacity propagation through transform with implicit paste bounds.
- **Important symbols/config:** Left `50x50` color, then copied and translated +50 on x using `transform` + `paste {}`.
- **Dependencies:** Copy buffer semantics, transform application, default paste bounds behavior.
- **Integration role:** Verifies duplicated opaque regions remain tracked.
- **Risks:** Paste default bounds ambiguity can under/over-report opaque area.
- **Study notes:** Compare with `paste2.node` explicit bounds variant.

### `sources/desktop/gtk/testsuite/gsk/opaque/paste2.node`
- **Purpose:** Same copy/translate pattern as `paste.node`, but with explicit oversized paste bounds.
- **Important symbols/config:** `paste` bounds `-50 -50 150 150` before translation.
- **Dependencies:** Paste bounds clipping/intersection with copied content.
- **Integration role:** Checks whether explicit bounds affect opacity conservatively/correctly.
- **Risks:** Treating paste bounds as guaranteed opaque instead of sampled copied pixels.
- **Study notes:** Useful differential test against implicit-paste case.

### `sources/desktop/gtk/testsuite/gsk/opaque/texture-scale-noninteger.node`
- **Purpose:** Exercises non-integer `texture-scale` bounds handling.
- **Important symbols/config:** Bounds include fractional dimensions (`1.5` width/height).
- **Dependencies:** Float geometry, pixel snapping/rounding in opacity region code.
- **Integration role:** Precision/rounding regression coverage.
- **Risks:** Rounding differences causing unstable expected opaque rectangles.
- **Study notes:** Important for backend consistency across renderers.

### `sources/desktop/gtk/testsuite/gsk/opaque/transform-clear.node`
- **Purpose:** Validates `composite` with `operator: clear` under transform; should remove coverage rather than add opacity.
- **Important symbols/config:** Base lime rect; transformed child with `composite` clear over empty `color` + `mask`.
- **Dependencies:** Clear operator semantics, transform matrix handling.
- **Integration role:** Negative-opacity contributor test in transformed context.
- **Risks:** If `clear` is misread as draw op, opaque region becomes incorrect.
- **Study notes:** Key is blend operator behavior, not visual color output.

### `sources/desktop/gtk/testsuite/gsk/opaque/transform-flip.node`
- **Purpose:** Tests opacity region mapping through axis flips (`scale` sign changes).
- **Important symbols/config:** Four transformed `color` nodes using `(1,1)`, `(1,-1)`, `(-1,-1)`, `(-1,1)` with matching pre-flip bounds.
- **Dependencies:** Matrix transform of rect bounds, sign inversion correctness.
- **Integration role:** Coverage of reflection transforms in opaque analysis.
- **Risks:** Incorrect bounding boxes with negative scales.
- **Study notes:** Designed so all quadrants are populated after transforms.

### `sources/desktop/gtk/testsuite/gsk/opaque/transform-rotate.node`
- **Purpose:** Validates opaque bounds under cardinal rotations (0/90/180/270).
- **Important symbols/config:** Four transforms with pre-positioned child bounds that map into a linear arrangement.
- **Dependencies:** Rotation matrix math and bounding box normalization.
- **Integration role:** Regression for rotation-specific region mapping.
- **Risks:** Axis swap/sign mistakes for 90/270 and origin-relative placement errors.
- **Study notes:** Uses orthogonal angles to isolate math from interpolation concerns.

### `sources/desktop/gtk/testsuite/gsk/opaque/vertical-merge-backwards.node`
- **Purpose:** Vertical adjacency merge in reverse declaration order.
- **Important symbols/config:** Four `50x25` strips from y=75 down to y=0.
- **Dependencies:** Vertical merge independent of insertion order.
- **Integration role:** Companion to horizontal backward merge tests.
- **Risks:** Directional bias in merge algorithm.
- **Study notes:** Expected union is full `50x100`.

### `sources/desktop/gtk/testsuite/gsk/opaque/vertical-merge-overlap.node`
- **Purpose:** Vertical overlap coalescing with incremental y shifts.
- **Important symbols/config:** Four `50x50` rects at y=0,25,50,75.
- **Dependencies:** Overlap union logic in vertical axis.
- **Integration role:** Overlap merge stress case for tall combined region.
- **Risks:** Region fragmentation or redundant rectangles.
- **Study notes:** Vertical analogue of `horizontal-merge-overlap.node`.

### `sources/desktop/gtk/testsuite/gsk/opaque/vertical-merge.node`
- **Purpose:** Vertical adjacency merge of non-overlapping strips.
- **Important symbols/config:** Four `50x25` tiles spanning y `0..100`.
- **Dependencies:** Edge-touch merge behavior.
- **Integration role:** Canonical simple vertical merge baseline.
- **Risks:** Touching edges treated as disjoint.
- **Study notes:** Should collapse to one continuous region.

### `sources/desktop/gtk/testsuite/gsk/opaque/vertical-overlap.node`
- **Purpose:** Two-rect overlap test with vertical offset.
- **Important symbols/config:** Lime `0 0 50 50`, red `10 40 50 50`; header `/* 10 0 40 90 */` indicates expected region metric.
- **Dependencies:** Overlap geometry and extents calculation.
- **Integration role:** Simple vertical-axis overlap regression.
- **Risks:** Confusing overlap-only area vs full union extents.
- **Study notes:** Pair with horizontal-overlap to validate axis symmetry.

