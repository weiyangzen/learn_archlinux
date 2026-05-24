# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-128_dy_-128_x_y_w_h.png

Source group: `group-016173-0b52e5059d0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/designer.png`
- **Purpose:** Baseline fixture image for `QPixmap` image-operation tests.
- **Important symbols/config:** `128x128`, PNG, `RGB` (no alpha), non-interlaced; SHA-256 `f612787a...`.
- **Dependencies:** Consumed by Qt autotest code under `tests/auto/gui/image/qpixmap`.
- **Integration role:** Canonical reference content reused by many expected-output fixtures.
- **Risks:** Lossy re-save or color-profile change breaks many comparisons.
- **Study notes:** Treat as the “ground truth” source pattern for shift/copy/scroll cases.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-10_dy_-10_50_50_100_100.png`
- **Purpose:** Expected result for offset `dx=-10, dy=-10` with fixed rect args `50,50,100,100`.
- **Important symbols/config:** Encodes both translation and explicit rect-case behavior; SHA `2bae41d2...`.
- **Dependencies:** Paired with a test invocation using fixed numeric rect inputs.
- **Integration role:** Validates clipped movement when shifting up-left.
- **Risks:** Easy to desync from test math if algorithm or clipping rules change.
- **Study notes:** Compare against `dx_-10_dy_-10_x_y_w_h.png` to see fixed-vs-variable path differences.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-10_dy_-10_x_y_w_h.png`
- **Purpose:** Expected output for `dx=-10, dy=-10` using variable rect parameters (`x,y,w,h` path).
- **Important symbols/config:** Same nominal translation as previous, different call signature path; SHA `4bada650...`.
- **Dependencies:** Test variant that passes rect via variables/alternate overload.
- **Integration role:** Guards overload/parsing equivalence for parameterized rect form.
- **Risks:** Subtle API-path differences can pass one fixture and fail the other.
- **Study notes:** Keep paired with the `50_50_100_100` sibling during debugging.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-10_dy_0_50_50_100_100.png`
- **Purpose:** Expected result for left shift only (`dx=-10, dy=0`) with fixed rect args.
- **Important symbols/config:** Horizontal clip behavior focus; SHA `b2172fd9...`.
- **Dependencies:** Fixed-rect test case.
- **Integration role:** Isolates x-axis-only movement correctness.
- **Risks:** Off-by-one clipping bugs on left boundary.
- **Study notes:** Useful control against `dx_10_dy_0_*` opposite-direction cases.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-10_dy_0_x_y_w_h.png`
- **Purpose:** Expected output for `dx=-10, dy=0` with variable rect path.
- **Important symbols/config:** Same movement as prior, alternate rect specification; SHA `c53c8614...`.
- **Dependencies:** Parameterized/overload test path.
- **Integration role:** Confirms consistency across API entry variants.
- **Risks:** Divergent code path in rect handling can fail only this fixture.
- **Study notes:** Compare to fixed-rect sibling before suspecting raster backend issues.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-128_dy_-128_x_y_w_h.png`
- **Purpose:** Extreme negative shift case (`-128,-128`) expected output.
- **Important symbols/config:** Byte-identical to baseline (`designer.png`), SHA `f612787a...`.
- **Dependencies:** Variable-rect extreme-offset test.
- **Integration role:** Verifies edge handling when shift equals full image size.
- **Risks:** If semantics are misunderstood, this can look unintuitive (identity output).
- **Study notes:** Keep in mind this fixture intentionally reuses baseline bytes.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_-128_dy_0_x_y_w_h.png`
- **Purpose:** Extreme x-only negative shift case.
- **Important symbols/config:** Also identical to baseline; SHA `f612787a...`.
- **Dependencies:** Variable-rect branch for boundary-x behavior.
- **Integration role:** Exercises full-width boundary logic.
- **Risks:** Can mask bugs if test expectations around “no visible change” are stale.
- **Study notes:** Group with other `f612787a...` identity fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_-10_50_50_100_100.png`
- **Purpose:** Expected result for upward shift only (`dy=-10`) with fixed rect.
- **Important symbols/config:** Vertical clipping focus; SHA `a24d0ff8...`.
- **Dependencies:** Fixed numeric-rect test.
- **Integration role:** Verifies y-axis-only movement.
- **Risks:** Top-edge clipping and row-copy direction errors.
- **Study notes:** Compare with `dx_0_dy_10_*` for direction symmetry.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_-10_x_y_w_h.png`
- **Purpose:** Upward shift (`dy=-10`) in variable-rect path.
- **Important symbols/config:** Same movement, different argument path; SHA `1c57d802...`.
- **Dependencies:** Rect-overload/parameterized test.
- **Integration role:** Checks API-path parity for y movement.
- **Risks:** Separate rect interpretation path can diverge subtly.
- **Study notes:** Pair-diff with fixed-rect sibling first.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_-128_x_y_w_h.png`
- **Purpose:** Extreme negative y shift case.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Variable-rect extreme boundary test.
- **Integration role:** Validates full-height boundary behavior.
- **Risks:** Expected identity may be non-obvious during manual review.
- **Study notes:** Another intentional duplicate in the baseline cluster.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_0_50_50_100_100.png`
- **Purpose:** Zero-shift fixed-rect control case.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Fixed-rect no-op scenario.
- **Integration role:** Sanity check for no-operation path.
- **Risks:** If this ever differs, core transform logic is suspect.
- **Study notes:** Good first assertion when triaging failures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_0_null.png`
- **Purpose:** Zero-shift control using “null rect” call form.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** API variant where source rect is null/default.
- **Integration role:** Verifies null-rect semantics produce no change here.
- **Risks:** Null/default QRect behavior can regress across Qt versions/backends.
- **Study notes:** Pair with `dx_1_dy_0_null` and `dx_0_dy_1_null`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_0_x_y_w_h.png`
- **Purpose:** Zero-shift variable-rect control case.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Parameterized rect call path.
- **Integration role:** Confirms no-op under x/y/w/h argument form.
- **Risks:** Rect normalization bugs can appear even at zero offset.
- **Study notes:** Control fixture for overload parity.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_10_50_50_100_100.png`
- **Purpose:** Downward shift (`dy=10`) with fixed rect.
- **Important symbols/config:** SHA `d079360a...`.
- **Dependencies:** Fixed-rect y-positive movement test.
- **Integration role:** Verifies opposite direction to `dy=-10`.
- **Risks:** Directional asymmetry in copy order or clipping.
- **Study notes:** Compare directly with `dx_0_dy_-10_50_50_100_100`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_10_x_y_w_h.png`
- **Purpose:** Downward shift (`dy=10`) in variable-rect path.
- **Important symbols/config:** SHA `c2a07af5...`.
- **Dependencies:** Parameterized rect API path.
- **Integration role:** Ensures y-positive behavior matches fixed-rect semantics.
- **Risks:** Path-specific rect coercion issues.
- **Study notes:** Evaluate alongside fixed sibling before backend-level debugging.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_128_x_y_w_h.png`
- **Purpose:** Extreme positive y shift boundary case.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Variable-rect edge-offset test.
- **Integration role:** Exercises full-height positive boundary handling.
- **Risks:** Identity expectation may hide mistaken assumptions about operation semantics.
- **Study notes:** In duplicate cluster; likely intentional no-op/clip outcome.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_0_dy_1_null.png`
- **Purpose:** Small y shift with null-rect API variant.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Null-rect path with non-zero offset.
- **Integration role:** Checks special null-rect semantics under minimal movement.
- **Risks:** Looks surprising; easy to “fix” incorrectly if not understanding test intent.
- **Study notes:** Keep aligned with corresponding test logic before editing fixture.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_10_dy_0_50_50_100_100.png`
- **Purpose:** Right shift (`dx=10`) with fixed rect args.
- **Important symbols/config:** SHA `b24b6a7a...`.
- **Dependencies:** Fixed numeric-rect path.
- **Integration role:** X-positive movement counterpart to `dx=-10`.
- **Risks:** Right-edge clipping and copy-order defects.
- **Study notes:** Compare with left-shift fixture for symmetry checks.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_10_dy_0_x_y_w_h.png`
- **Purpose:** Right shift (`dx=10`) in variable-rect path.
- **Important symbols/config:** SHA `54295f78...`.
- **Dependencies:** Parameterized rect API variant.
- **Integration role:** Overload parity check for positive x translation.
- **Risks:** Variant-path mismatch can cause isolated failure.
- **Study notes:** Pair with fixed sibling first.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_10_dy_10_50_50_100_100.png`
- **Purpose:** Diagonal positive shift (`dx=10, dy=10`) with fixed rect.
- **Important symbols/config:** Combined x/y clipping behavior; SHA `aec5e429...`.
- **Dependencies:** Fixed-rect diagonal movement test.
- **Integration role:** Validates compound-axis translation case.
- **Risks:** Multi-axis clipping/copy order bugs are more likely here.
- **Study notes:** High-value case when single-axis cases pass but diagonal fails.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_10_dy_10_x_y_w_h.png`
- **Purpose:** Diagonal positive shift in variable-rect path.
- **Important symbols/config:** SHA `59ad6aff...`.
- **Dependencies:** Parameterized rect overload path.
- **Integration role:** Confirms diagonal behavior consistency across call forms.
- **Risks:** Harder-to-see mismatches if only one overload is exercised locally.
- **Study notes:** Compare with fixed-rect diagonal sibling before deeper raster analysis.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_128_dy_0_x_y_w_h.png`
- **Purpose:** Extreme positive x shift boundary case.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Variable-rect edge-offset test.
- **Integration role:** Full-width positive boundary behavior validation.
- **Risks:** May appear redundant but protects boundary semantics.
- **Study notes:** Part of large baseline-duplicate fixture set.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_128_dy_128_64_64_128_128.png`
- **Purpose:** Extreme positive diagonal shift with explicit rect tuple `64,64,128,128`.
- **Important symbols/config:** Despite different suffix, bytes equal baseline; SHA `f612787a...`.
- **Dependencies:** Fixed-rect-like explicit dimensions case.
- **Integration role:** Ensures explicit-rect boundary path lands on expected identity output.
- **Risks:** Name suggests uniqueness, but content is reused; easy to misinterpret.
- **Study notes:** Verify test logic, not image bytes alone, when investigating.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_128_dy_128_x_y_w_h.png`
- **Purpose:** Extreme positive diagonal shift using variable-rect path.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Parameterized extreme-offset test.
- **Integration role:** Boundary + overload parity check.
- **Risks:** If backend behavior changes, many “identity” fixtures may fail together.
- **Study notes:** Useful sentinel for broad semantic regressions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/images/dx_1_dy_0_null.png`
- **Purpose:** Small x shift with null-rect API variant.
- **Important symbols/config:** Identical to baseline; SHA `f612787a...`.
- **Dependencies:** Null/default rect overload test.
- **Integration role:** Verifies null-rect handling under non-zero x offset.
- **Risks:** Counterintuitive identity output can prompt accidental fixture edits.
- **Study notes:** Keep synchronized with null-rect semantics in the corresponding test code.

**Cross-file observation:** 13/25 files are byte-identical (`SHA-256 f612787a...`) to `designer.png`; the rest are distinct expected outputs for specific `dx/dy` + rect-path combinations.

