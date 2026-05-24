# Research: sources/desktop/qtbase/tests/auto/widgets/graphicsview/qgraphicsscene/testData/render/all-all-untransformed-clip-ellipse.png

Source group: `group-016730-ffdd522ae335`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `all-all-45-deg-left.png`
- **Purpose:** Golden baseline for full-scene render with positive 45° painter transform.
- **Important symbols/config:** `QTest::newRow("all-all-45-deg-left")`, `targetRect=QRectF()`, `sourceRect=QRectF()`, `transform=QTransform().rotate(45)`, empty clip.
- **Dependencies:** `tst_QGraphicsScene::render()`, `QGraphicsScene::render`, `QFINDTESTDATA("/testData/render/%1.png")`, file listed in `CMakeLists.txt`.
- **Integration role:** Verifies rotated rendering path and coordinate mapping stability.
- **Risks:** Anti-aliasing/backend differences around diagonal edges; sensitive to transform math changes.
- **Study notes:** On failure, check rotation sign conventions and painter transform ordering.

### `all-all-45-deg-right.png`
- **Purpose:** Golden baseline for full-scene render with negative 45° painter transform.
- **Important symbols/config:** `QTest::newRow("all-all-45-deg-right")`, identity target/source, `transform=QTransform().rotate(-45)`, empty clip.
- **Dependencies:** Same render harness + `QFINDTESTDATA` + CMake testdata packaging.
- **Integration role:** Complements positive-angle case; catches mirrored/angle-sign regressions.
- **Risks:** Backend rasterization variance on slanted primitives.
- **Study notes:** Compare with left-rotation case first to isolate sign vs generic rotation bugs.

### `all-all-scale-2x.png`
- **Purpose:** Baseline for uniform 2x scaling.
- **Important symbols/config:** `QTest::newRow("all-all-scale-2x")`, `transform=QTransform::fromScale(2,2)`.
- **Dependencies:** Same render fixture and image-compare loop.
- **Integration role:** Guards scene scaling behavior, stroke/brush scaling side effects.
- **Risks:** Pixel snapping and pen-width rounding differences.
- **Study notes:** If drift is near threshold, inspect scaled grid intersections first.

### `all-all-translate-0-50.png`
- **Purpose:** Baseline for positive Y translation.
- **Important symbols/config:** `QTest::newRow("all-all-translate-0-50")`, `transform=QTransform::fromTranslate(0,50)`.
- **Dependencies:** Same render fixture + baseline lookup by data tag.
- **Integration role:** Validates vertical offset mapping before `scene.render`.
- **Risks:** Off-by-one shifts from integer/float conversion.
- **Study notes:** Failures usually appear as uniform vertical displacement.

### `all-all-translate-50-0.png`
- **Purpose:** Baseline for positive X translation.
- **Important symbols/config:** `QTest::newRow("all-all-translate-50-0")`, `transform=QTransform::fromTranslate(50,0)`.
- **Dependencies:** Same render pipeline and threshold compare.
- **Integration role:** Validates horizontal offset mapping.
- **Risks:** Backend-dependent rounding on translated edges.
- **Study notes:** Check for one-pixel global X drift before deeper investigation.

### `all-all-untransformed-clip-ellipse.png`
- **Purpose:** Baseline for identity transform with elliptical clip path.
- **Important symbols/config:** `QTest::newRow("all-all-untransformed-clip-ellipse")`, `clip_ellipse.addEllipse(100,50,150,200)`.
- **Dependencies:** `QPainter::setClipPath`, same render compare harness.
- **Integration role:** Catches clip-path intersection/regression issues.
- **Risks:** Clip antialiasing differs across paint engines.
- **Study notes:** Inspect ellipse boundary feathering if mismatch is sparse.

### `all-all-untransformed-clip-rect.png`
- **Purpose:** Baseline for identity transform with rectangular clip path.
- **Important symbols/config:** `QTest::newRow("all-all-untransformed-clip-rect")`, `clip_rect.addRect(50,100,200,150)`.
- **Dependencies:** Same clip/render comparison flow.
- **Integration role:** Validates axis-aligned clip behavior.
- **Risks:** Edge inclusion semantics (`<=`/`<`) can shift border pixels.
- **Study notes:** Border-only mismatches suggest clip edge policy changes.

### `all-all-untransformed.png`
- **Purpose:** Canonical full-scene identity baseline.
- **Important symbols/config:** `QTest::newRow("all-all-untransformed")`, empty target/source, identity transform, no clip.
- **Dependencies:** Core render fixture and baseline loading.
- **Integration role:** Reference case for many other variants.
- **Risks:** Broad; any scene construction/render-path change affects it.
- **Study notes:** Use as first sanity check before variant debugging.

### `all-bottomleft-untransformed.png`
- **Purpose:** Baseline for rendering scene into bottom-left target quadrant.
- **Important symbols/config:** `targetRect=QRectF(0,150,150,150)`, default source/transform/clip.
- **Dependencies:** `scene.render(... targetRect ...)` mapping logic.
- **Integration role:** Tests destination rectangle placement/scaling.
- **Risks:** Half-size mapping and alignment errors.
- **Study notes:** Compare with other `all-*` quadrant outputs for consistency.

### `all-bottomright-untransformed.png`
- **Purpose:** Baseline for rendering into bottom-right target quadrant.
- **Important symbols/config:** `targetRect=QRectF(150,150,150,150)`.
- **Dependencies:** Same destination mapping path.
- **Integration role:** Confirms lower-right placement behavior.
- **Risks:** X/Y offset composition bugs.
- **Study notes:** Pair with bottom-left/top-right to isolate axis-specific defects.

### `all-topleft-untransformed.png`
- **Purpose:** Baseline for top-left target quadrant output.
- **Important symbols/config:** `targetRect=QRectF(0,0,150,150)`.
- **Dependencies:** Same render harness.
- **Integration role:** Verifies origin-aligned destination rendering.
- **Risks:** Origin handling regressions.
- **Study notes:** Often the least transformed partial-target control case.

### `all-topright-untransformed.png`
- **Purpose:** Baseline for top-right target quadrant output.
- **Important symbols/config:** `targetRect=QRectF(150,0,150,150)`.
- **Dependencies:** Same partial-target render path.
- **Integration role:** Confirms right-half placement with zero Y offset.
- **Risks:** Horizontal offset misapplication.
- **Study notes:** Useful for checking sign errors in X placement.

### `bottom-bottomright-untransformed.png`
- **Purpose:** Baseline for rendering bottom-right source region into bottom half target.
- **Important symbols/config:** `targetRect=QRectF(0,150,300,150)`, `sourceRect=QRectF(0,0,10,10)`.
- **Dependencies:** Source crop + target mapping in `scene.render`.
- **Integration role:** Exercises simultaneous source selection and destination scaling.
- **Risks:** Source-rect interpretation and stretch artifacts.
- **Study notes:** Compare against `top-bottomright` to verify vertical target split only.

### `bottom-topleft-untransformed.png`
- **Purpose:** Baseline for rendering top-left source region into bottom half target.
- **Important symbols/config:** `targetRect=QRectF(0,150,300,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Negative-coordinate source crop handling.
- **Integration role:** Covers clipped source sampling with destination remap.
- **Risks:** Handling of source areas outside scene bounds.
- **Study notes:** Out-of-bounds policy changes show up here quickly.

### `bottomleft-all-untransformed.png`
- **Purpose:** Baseline for rendering bottom-left source region to full target.
- **Important symbols/config:** `targetRect=QRectF()`, `sourceRect=QRectF(-10,0,10,10)`.
- **Dependencies:** SourceRect-only path in `scene.render`.
- **Integration role:** Validates cropping anchored at negative X boundary.
- **Risks:** Left-edge clipping and scaling precision.
- **Study notes:** Cross-check with `topright-all` and `topleft-all` for source-crop symmetry.

### `bottomleft-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into bottom-left target quadrant.
- **Important symbols/config:** `targetRect=QRectF(0,150,150,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Combined source crop + quadrant target map.
- **Integration role:** Composite mapping regression detector.
- **Risks:** Multiple coordinate-space conversions in one case.
- **Study notes:** Good stress case for off-by-one in both axes.

### `bottomright-all-untransformed.png`
- **Purpose:** Baseline for bottom-right source to full target.
- **Important symbols/config:** `targetRect=QRectF()`, `sourceRect=QRectF(0,0,10,10)`.
- **Dependencies:** Source cropping path.
- **Integration role:** Control case for positive-only source coordinates.
- **Risks:** Source window anchoring changes.
- **Study notes:** Helps separate negative-source issues from general crop issues.

### `bottomright-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into bottom-right target quadrant.
- **Important symbols/config:** `targetRect=QRectF(150,150,150,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Same combined mapping pipeline.
- **Integration role:** Verifies mapping to maximal positive target offsets.
- **Risks:** Offset accumulation bugs.
- **Study notes:** Compare with `topleft-topleft` and `topright-topleft` for quadrant mapping consistency.

### `left-bottomright-untransformed.png`
- **Purpose:** Baseline for bottom-right source into left half target.
- **Important symbols/config:** `targetRect=QRectF(0,0,150,300)`, `sourceRect=QRectF(0,0,10,10)`.
- **Dependencies:** Source crop + vertical full-span target.
- **Integration role:** Tests asymmetric destination aspect and placement.
- **Risks:** Non-square stretch behavior and horizontal anchoring.
- **Study notes:** Pair with `right-bottomright` to isolate X-side mapping.

### `left-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into left half target.
- **Important symbols/config:** `targetRect=QRectF(0,0,150,300)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Negative source crop and tall target rectangle.
- **Integration role:** Covers left-half remap from out-of-bounds source origin.
- **Risks:** Combined clipping + aspect distortion path.
- **Study notes:** Sensitive to sceneRect and item-bounds interpretation.

### `right-bottomright-untransformed.png`
- **Purpose:** Baseline for bottom-right source into right half target.
- **Important symbols/config:** `targetRect=QRectF(150,0,150,300)`, `sourceRect=QRectF(0,0,10,10)`.
- **Dependencies:** Same source/target remap path with positive X offset.
- **Integration role:** Validates right-side placement for tall destination.
- **Risks:** Right-edge clipping or offset sign bugs.
- **Study notes:** Compare with `left-bottomright` for mirrored behavior.

### `right-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into right half target.
- **Important symbols/config:** `targetRect=QRectF(150,0,150,300)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Combined negative-source + right-half destination mapping.
- **Integration role:** Stress case for crop-origin plus lateral shift.
- **Risks:** Error accumulation in both source and target transforms.
- **Study notes:** Useful when only right-side variants regress.

### `top-bottomright-untransformed.png`
- **Purpose:** Baseline for bottom-right source into top half target.
- **Important symbols/config:** `targetRect=QRectF(0,0,300,150)`, `sourceRect=QRectF(0,0,10,10)`.
- **Dependencies:** Source selection + top-half destination mapping.
- **Integration role:** Validates vertical placement and scaling in upper region.
- **Risks:** Y-axis direction/offset mistakes.
- **Study notes:** Pair with `bottom-bottomright` for vertical symmetry checks.

### `top-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into top half target.
- **Important symbols/config:** `targetRect=QRectF(0,0,300,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Negative source crop plus top-half target map.
- **Integration role:** Upper-region counterpart to `bottom-topleft`.
- **Risks:** Top-edge clipping semantics.
- **Study notes:** Good canary for sourceRect-outside-scene policy.

### `topleft-all-untransformed.png`
- **Purpose:** Baseline for top-left source region to full target.
- **Important symbols/config:** `targetRect=QRectF()`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** SourceRect-only render path.
- **Integration role:** Core crop test with negative origin coordinates.
- **Risks:** Out-of-scene sampling behavior can differ by backend.
- **Study notes:** Central reference for all `*-topleft-*` variants.

### `topleft-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into top-left target quadrant.
- **Important symbols/config:** `targetRect=QRectF(0,0,150,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Source crop + target quadrant map.
- **Integration role:** Base case for same-corner source-to-target mapping.
- **Risks:** Rounding when scaling small source to quadrant destination.
- **Study notes:** Often easiest quadrant case to visually inspect first.

### `topright-all-untransformed.png`
- **Purpose:** Baseline for top-right source region to full target.
- **Important symbols/config:** `targetRect=QRectF()`, `sourceRect=QRectF(0,-10,10,10)`.
- **Dependencies:** SourceRect crop path with negative Y.
- **Integration role:** Tests top-edge clipping with non-negative X.
- **Risks:** Mixed-sign coordinate handling.
- **Study notes:** Compare with `bottomleft-all` to separate X vs Y clipping issues.

### `topright-topleft-untransformed.png`
- **Purpose:** Baseline for top-left source into top-right target quadrant.
- **Important symbols/config:** `targetRect=QRectF(150,0,150,150)`, `sourceRect=QRectF(-10,-10,10,10)`.
- **Dependencies:** Combined crop/remap path plus rightward destination offset.
- **Integration role:** Completes top-row quadrant mapping coverage.
- **Risks:** Right-shift and scale composition errors.
- **Study notes:** Together with `topleft-topleft`, verifies horizontal quadrant remap correctness.

**Shared context for all files**
- All are binary PNG golden references under `testData/render`, explicitly listed in `qgraphicsscene/CMakeLists.txt`.
- Each filename must match a `QTest::newRow("<tag>")` in `tst_QGraphicsScene::render_data()`.
- Runtime compare is pixel-based with a 0.95 similarity threshold in `tst_QGraphicsScene::render()`, so small backend raster differences are tolerated but structural regressions are caught.

