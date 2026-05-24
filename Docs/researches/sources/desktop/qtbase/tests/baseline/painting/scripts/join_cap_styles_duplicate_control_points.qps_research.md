# Research: sources/desktop/qtbase/tests/baseline/painting/scripts/join_cap_styles_duplicate_control_points.qps

Source group: `group-016855-b26f75a2abed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/aliasing.qps`
- Purpose: Compares aliased vs line-antialiased rendering across shapes, text, points, lines, rect fills/strokes, and pixmap sampling at multiple subpixel translations.
- Important symbols/configuration: `begin_block drawing`, `repeat_block`, `setRenderHint LineAntialiasing`, fractional `translate` values (`0.2`..`1.0`), `SmoothPixmapTransform false`.
- Dependencies: `border.png` via `pixmap_load`.
- Integration role: Baseline stress test for rasterization consistency under hint toggles and coordinate offsets.
- Risks: Renderer/backend differences in subpixel coverage, point stroking, and sampled pixmap edges can cause flaky comparisons.
- Study notes: Focus on paired top/bottom rows and offset labels (`0.0`..`1.0`) to isolate alignment-sensitive regressions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/arcs.qps`
- Purpose: Validates `path_arcTo` wedge generation with positive/negative sweeps and full-circle arcs, then reruns under matrix transforms.
- Important symbols/configuration: Shared `arcs` path, multiple `path_arcTo` segments, translucent brush fills, transformed replay (`translate/rotate/scale`).
- Dependencies: None external.
- Integration role: Exercises path arc tessellation and fill closure behavior.
- Risks: Angle direction conventions and path closure rules can differ subtly across engines.
- Study notes: Compare inner/outer ring wedges and transformed copy for geometry stability.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/arcs2.qps`
- Purpose: Tests `drawArc` semantics for start-angle progression, negative spans, large spans, and thick AA strokes.
- Important symbols/configuration: Arc angles in 1/16 degree units (e.g., `1440`, `5760`), pen color switches, final AA + thick blue/red arcs.
- Dependencies: None external.
- Integration role: Coverage for direct arc primitive rather than path-based arcs.
- Risks: Off-by-one angle handling and span normalization bugs.
- Study notes: The quadrant progression and white-over-black overlays reveal angle origin/rotation mistakes.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/background.qps`
- Purpose: Verifies painter background mode (`Transparent`/`Opaque`) effects across primitives, text, pixmaps, and AA/non-AA drawing.
- Important symbols/configuration: `setBackground`, `setBackgroundMode`, reused `drawing` block, varied pens (`0-width`, dotted, dashed, width 4).
- Dependencies: `bitmap.png` via `bitmap_load`.
- Integration role: Regression suite for background fill interaction with stippled/dashed strokes.
- Risks: Backend-specific handling of opaque background behind cosmetic dotted pens.
- Study notes: Five repeated panels plus captions explicitly encode expected mode/pen combinations.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/background_brush.qps`
- Purpose: Variant of background test using patterned brush.
- Important symbols/configuration: `setBrush #00ff00 crosspattern`, then `import "background.qps"`.
- Dependencies: Depends entirely on `background.qps`.
- Integration role: Confirms background-mode behavior when active brush pattern differs from default.
- Risks: Inherited state order (`setBrush` before import) must be respected by script runner.
- Study notes: Use diff against `background.qps` output to isolate brush-induced differences.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/beziers.qps`
- Purpose: Broad cubic Bézier coverage across scales, AA modes, fill/stroke, joins, and near-degenerate curves.
- Important symbols/configuration: Paths `fullSize/medSize/smallSize/maxSize/path1..6/miterPath...`, repeated transformed blocks, join/cap permutations.
- Dependencies: None external.
- Integration role: Core curve rasterization/tessellation and stroker join behavior baseline.
- Risks: Precision loss at very large/small scales; miter limit/join clipping regressions.
- Study notes: Red hairline overlays are geometric references against thick black/blue strokes.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/bitmaps.qps`
- Purpose: Tests monochrome bitmap/pixmap drawing with background mode, alpha pen/background, tiling, masking, transforms, and subrect extraction.
- Important symbols/configuration: `setBackgroundMode`, `pixmap_setMask`, `drawTiledPixmap`, `drawPixmap` source/dest rect variants.
- Dependencies: `dome_mono.png`, `mask_100.png`.
- Integration role: Validates legacy bitmap path plus mask+transform interactions.
- Risks: Opaque mode and mask compositing often diverge between raster and accelerated backends.
- Study notes: Caption text maps each grid cell to a specific scenario; useful for triage.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/borderimage.qps`
- Purpose: Simulates 9-slice border image drawing under fractional translation, AA toggles, scaling, rotation, and smooth transform settings.
- Important symbols/configuration: `draw_border`, `draw_column`, `one_pixel_border`, repeated `drawImage` source/dest slices.
- Dependencies: `borderimage.png`.
- Integration role: High-value baseline for border slicing artifacts and sampling behavior.
- Risks: Fractional coords and 1x1 edge stretches are highly sensitive to interpolation/clamping bugs.
- Study notes: Labeled frames (`aa on/off`, `smoothpixmaptransform on/off`, `1x1 edges`) provide explicit expected comparisons.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/brush_pens.qps`
- Purpose: Verifies brush-as-pen rendering (gradient and texture brush) at widths 0 and 5 with AA on/off.
- Important symbols/configuration: `setup_gradient` block, `setPen brush <width>`, repeated `drawing` block.
- Dependencies: `dome_rgb32.png` texture brush.
- Integration role: Covers stroke brush sampling versus fill-only behavior.
- Risks: Pen brush phase/origin under transforms can drift.
- Study notes: Compare first/second half (width 0 vs 5) for cosmetic vs geometric stroke effects.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/brushes.qps`
- Purpose: Exhaustive brush style/pattern test, including all hatch patterns, gradient, texture brush, brush origin, and brush scaling.
- Important symbols/configuration: `drawrects` block, `setBackgroundMode OpaqueMode`, `brushScale`, `setBrushOrigin`.
- Dependencies: `face.png`, `dot.png`, `dome_indexed.png`, `dome_argb32.png`.
- Integration role: Baseline for brush fill pattern generation and transformation.
- Risks: Pattern phase and origin bugs under rotation/opaque mode are common.
- Study notes: Initial and rotated rows allow quick detection of phase-lock vs device-lock behavior.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/clippath_antialiasing.qps`
- Purpose: Checks whether antialiasing state at clip-path creation time affects clip edge quality and transformed clipping behavior.
- Important symbols/configuration: `setClipPath ... ReplaceClip` before/after AA toggles; transformation subtests with rotated text.
- Dependencies: None external.
- Integration role: Regression guard for AA-dependent clip mask generation.
- Risks: Cached clip masks may ignore later AA state changes.
- Study notes: Script includes explicit labels “AA before/after setClipPath” to compare semantics.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/clippaths.qps`
- Purpose: Tests clip-path boolean ops (`Intersect`, `Replace`, `Unite`) with and without AA and with scaling.
- Important symbols/configuration: Paths `hor`, `ver`; `clipping` block replayed under different hints/transforms.
- Dependencies: None external.
- Integration role: Validates clip composition logic for path clips.
- Risks: Unite/intersect winding handling may vary with AA mask rasterization.
- Study notes: Left-to-right panels map directly to clip op semantics.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/clipping.qps`
- Purpose: Comprehensive clipping-state suite for clip rect/region/path, transforms, mixed clip types, extraction APIs, and empty clip handling.
- Important symbols/configuration: `region_getClipRegion`, `path_getClipPath`, `setClipping false/true`, mixed `Intersect/Unite/Replace`.
- Dependencies: None external.
- Integration role: Core behavioral baseline for painter clip stack and retrieval APIs.
- Risks: Transform-space confusion (device vs logical), empty-clip leaks, state toggling bugs.
- Study notes: `repaint` block overlays clip region/path in translucent colors to visualize effective clipping.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/clipping_state.qps`
- Purpose: Focused test of enabling/disabling clipping after various clip operations.
- Important symbols/configuration: `setClipping false/true`, `NoClip`, `UniteClip`, follow-up `setClipRect`.
- Dependencies: None external.
- Integration role: Guards painter state machine correctness for clipping flag.
- Risks: Stale clip data reactivation or improper clip reset after `NoClip`.
- Study notes: Four translated panels isolate distinct state transitions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/cliprects.qps`
- Purpose: Large matrix of clip-rect/path/region replacement and intersection combinations, including `setClipRectF`.
- Important symbols/configuration: `clipping` block + extensive “combining clips” section with dummy vs real clip entities.
- Dependencies: None external.
- Integration role: Ensures clip API consistency across primitive clip types and float/int variants.
- Risks: Replacement semantics inconsistencies when switching clip types.
- Study notes: “Should be clipped” text is deliberate visual oracle for failed clipping.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/conical_gradients.qps`
- Purpose: Tests conical gradient rendering across shape types, alpha stops, scaling, and brush transforms.
- Important symbols/configuration: `gradient_setConical`, stop sets (opaque + alpha), helper indicator lines/arcs.
- Dependencies: None external.
- Integration role: Conical brush sampling correctness baseline.
- Risks: Angle orientation and center handling under transformed brushes.
- Study notes: Bottom indicators visualize intended conical angle alignment.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/conical_gradients_perspectives.qps`
- Purpose: Validates conical gradients under projective `mapQuadToQuad` transforms and smooth sampling.
- Important symbols/configuration: `gradient` block reused for left/bottom/right tilt quads.
- Dependencies: None external.
- Integration role: Perspective pipeline validation for gradient shaders.
- Risks: Perspective interpolation precision and edge clipping artifacts.
- Study notes: Compare tilted panels to “No transform” baseline for continuity.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/cosmetic.qps`
- Purpose: Tests cosmetic pen behavior across primitives/text/images, transforms, opacity, and non-simple pen paths.
- Important symbols/configuration: `pen_setCosmetic true/false`, dashed pen, transformed `primitives` block, final scaled cosmetic rect.
- Dependencies: `dome_argb32.png`.
- Integration role: Ensures device-space pen width semantics remain stable under transforms.
- Risks: Cosmetic flag ignored under non-uniform transform or PDF/backend fallbacks.
- Study notes: Side-by-side cosmetic vs non-cosmetic rows are direct oracle.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/dashes.qps`
- Purpose: Exhaustive dash-style/cap/join/width matrix, including custom dash pattern and AA comparison.
- Important symbols/configuration: Families (`Solid`, `Dot`, `Dash`, `DashDot`, `DashDotDot`, custom via `pen_setDashPattern`).
- Dependencies: None external.
- Integration role: Baseline for stroker dash decomposition.
- Risks: Cap style interaction with dash metrics and phase accumulation at joins.
- Study notes: Text legend and mirrored AA section simplify pinpointing affected combinations.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/degeneratebeziers.qps`
- Purpose: Exercises extreme/degenerate Bézier cases, reversed curves, cap/join behavior with thick pens.
- Important symbols/configuration: Huge-coordinate `degenerate` path, `revbez`, `tightJoin`; thick colored overlays.
- Dependencies: None external.
- Integration role: Regression tests for numeric stability and stroker edge-cases.
- Risks: Overflow/precision errors and incorrect joins near near-collinear control points.
- Study notes: Red hairline overlays indicate intended centerline geometry.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/deviceclipping.qps`
- Purpose: Checks device clipping with extremely large coordinates and primitives crossing far outside viewport.
- Important symbols/configuration: million-scale coordinates in lines/polygon/rect/path; aliased and AA passes.
- Dependencies: Uses `ellipse` symbol not defined in snippet (likely predefined by harness or intentional no-op check).
- Integration role: Stress test for clip rejection and overflow-safe rasterization.
- Risks: Integer overflow, excessive tessellation, or crashes under huge coords.
- Study notes: Compare translated passes and final AA lines for clipping consistency.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/drawpoints.qps`
- Purpose: Validates point rendering for different pen widths/caps, scaling, and aliasing.
- Important symbols/configuration: `points` block, pen widths 0/1/5 and final width sweep 1..8.
- Dependencies: None external.
- Integration role: Baseline for `drawPoint` coverage rules.
- Risks: Round vs flat cap differences on points can regress unexpectedly.
- Study notes: Scaled sections expose whether point size scales as expected.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/ellipses.qps`
- Purpose: Complex ellipse rendering with gradients, opacity, composition modes, AA toggles, and offscreen surface.
- Important symbols/configuration: `surface_begin/end`, `SourceIn`, `Xor`, radial/linear gradient switching.
- Dependencies: None external.
- Integration role: Combined fill+composition behavior test for ellipse primitive.
- Risks: Composition ordering and premultiplication handling differences.
- Study notes: Multiple composition transitions in one script make state leakage easy to detect.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/fillrect.qps`
- Purpose: Compares `fillRect`/`fillRectF` vs `drawRect` under integer/fractional coords, transforms, patterns, and gradients (AA off).
- Important symbols/configuration: `rects` and `row` blocks, translations by `0.2/0.5/0.7`, various global transforms.
- Dependencies: None external.
- Integration role: Baseline for fill alignment and pixel snapping without AA.
- Risks: Float rect rasterization inconsistencies across backends.
- Study notes: Repeated rows at fractional offsets are key for detecting half-pixel fill drift.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/fillrect_aa.qps`
- Purpose: Same as `fillrect.qps` but with antialiasing enabled.
- Important symbols/configuration: identical structure with `setRenderHint Antialiasing true`.
- Dependencies: None external.
- Integration role: Isolates AA impact on rect fill/stroke alignment.
- Risks: AA edge coverage differences can exceed tolerance in transformed cases.
- Study notes: Compare directly against non-AA counterpart for intended deltas.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/filltest.qps`
- Purpose: Broad fill/stroke consistency stress test across paths/rects/images/pixmaps/texture brushes, subpixel translations, rotation, opacity, and tiny geometry.
- Important symbols/configuration: `rects`, `rects2`, many `0.1` incremental offsets, vertical/horizontal tiny rect paths.
- Dependencies: `border.png` as image/pixmap/brush.
- Integration role: Catch-all regression script for fill rules and source type consistency.
- Risks: Very sensitive to raster quantization and transform order; likely flaky across engines.
- Study notes: Labeled offset ladders (`0.0`..`1.0`) are explicit for drift analysis.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/glyphruns.qps`
- Purpose: Tests `drawGlyphRun` across fonts/styles, alpha pen, transforms, clipping, gradient pens, emoji/ZWJ text, and text decorations.
- Important symbols/configuration: `text_drawing` block reused with clip rect/path; varied `setFont` effect flags.
- Dependencies: Font availability affects exact glyph appearance.
- Integration role: Baseline for low-level glyph run rendering and clipping.
- Risks: Platform font fallback/emoji shaping variance.
- Study notes: Clip panels and decoration lines are useful for state/metrics regression checks.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/gradients.qps`
- Purpose: Compact comparison of linear/radial/conical gradients in object-bounding mode with AA off/on.
- Important symbols/configuration: Dense stop table including transparent endpoints, `row` block replayed after enabling AA.
- Dependencies: None external.
- Integration role: Quick sanity test for gradient brush types and AA interaction.
- Risks: Stop interpolation near very small offset (`0.001`, `0.999`) can reveal precision bugs.
- Study notes: Column headers map each gradient family.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/gradientxform_device.qps`
- Purpose: Tests gradient coordinate mode `StretchToDeviceMode` across fill, pen stroke, and text stroke with/without brush transform.
- Important symbols/configuration: warm-up offscreen draw, `row` and `block` reusable sections, `brushRotate/Scale/Translate`.
- Dependencies: None external.
- Integration role: Validates device-space gradient resolution and brush transform interaction.
- Risks: Device mode may ignore or over-apply brush transforms depending on backend.
- Study notes: Left “PLAIN” vs right “BRUSH XFORM” is the central comparison.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/gradientxform_logical.qps`
- Purpose: Same matrix as device script but using `LogicalMode`.
- Important symbols/configuration: absolute logical gradient coordinates (`0..400`, etc.), same block structure.
- Dependencies: None external.
- Integration role: Confirms logical coordinate interpretation under brush transforms.
- Risks: Transform composition order (painter vs brush xform) regressions.
- Study notes: Compare against device/object mode scripts for coordinate-mode-specific behavior.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/gradientxform_object.qps`
- Purpose: Tests `ObjectBoundingMode` plus `ObjectMode` switching with brush transforms.
- Important symbols/configuration: two lower panels labeled object-bounding vs object mode; `brushTranslate` pivoted rotate.
- Dependencies: None external.
- Integration role: Verifies per-object gradient normalization semantics.
- Risks: Object mode fallback bugs in text/pen usage.
- Study notes: Final switch to `gradient_setCoordinateMode ObjectMode` is key differentiator.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/hinting.qps`
- Purpose: Compares text rendering under font hinting options (`default`, `none`, `vertical`, `full`).
- Important symbols/configuration: repeated pangram with `setFont` hinting arg changes.
- Dependencies: Font rendering stack/platform rasterizer.
- Integration role: Baseline for text hinting propagation through painter API.
- Risks: OS/font-engine differences can shift glyph metrics.
- Study notes: Keep comparisons within same backend; cross-platform strict pixel matching is risky.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/image_dpr.qps`
- Purpose: Verifies image/pixmap `devicePixelRatio` behavior in direct draw, brush fill, rotated brush, and tiled pixmap.
- Important symbols/configuration: `image_setDevicePixelRatio 2.0`, `pixmap_setDevicePixelRatio 2.0`, `drawIt` block.
- Dependencies: `sign.png`.
- Integration role: High-DPI correctness baseline.
- Risks: DPR misapplication causes scaling/clip mismatches and brush phase errors.
- Study notes: Left (DPR 1) vs right (DPR 2) copies should preserve logical sizing.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/image_formats.qps`
- Purpose: Tests `image_convertToFormat` output rendering across multiple source formats and target formats.
- Important symbols/configuration: conversions to `ARGB32_PM`, `ARGB32`, `RGB32`, `Indexed8`, `MonoLSB`, `Mono`.
- Dependencies: multiple `dome_*` source images.
- Integration role: Validates conversion pipeline and drawImage behavior for each format.
- Risks: Palette/mask handling and mono bit order differences.
- Study notes: Row/column labels define source-vs-converted matrix explicitly.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/images.qps`
- Purpose: Baseline for `drawImage` modes: normal, subrect, scaled subrect, smooth transform, rotation.
- Important symbols/configuration: `draw_stuff` block reused across multiple source image formats.
- Dependencies: `dome_argb32/rgb32/indexed/indexed_mask/mono`.
- Integration role: Mirrors pixmap coverage for image code path.
- Risks: `SmoothPixmapTransformation` spelling/alias handling and per-format sampling differences.
- Study notes: Bottom labels map each column to mode; right labels map source format per row.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/images2.qps`
- Purpose: Additional image tests for flips, scaled flips, AA impact, subrect bleeding, and signed source offsets for image/pixmap APIs.
- Important symbols/configuration: mirrored transforms (`scale -1`), `SmoothPixmapTransform`, offset subrect stress cases.
- Dependencies: `dome_argb32.png`, `border.png`, `sign.png`.
- Integration role: Catches transform sign and source-rect bounds handling regressions.
- Risks: Negative `sx/sy` and out-of-range source rectangles are implementation-sensitive.
- Study notes: Explicit “color bleeding” and offset-labeled blocks are targeted bug probes.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/join_cap_styles.qps`
- Purpose: Visual matrix of cap/join combinations on a complex path with thick stroke plus centerline overlay.
- Important symbols/configuration: one path `p`; 3x3 combinations of round/square/flat caps with round/miter/bevel joins.
- Dependencies: None external.
- Integration role: Core stroker style correctness baseline.
- Risks: Miter clipping and cap endpoint geometry drift.
- Study notes: Red overlay helps detect stroker expansion asymmetry.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/join_cap_styles_duplicate_control_points.qps`
- Purpose: Same cap/join matrix but with duplicate/degenerate curve control points.
- Important symbols/configuration: path `p` includes repeated control points and endpoint duplicates; scaled by 2.
- Dependencies: None external.
- Integration role: Edge-case variant for stroker robustness.
- Risks: Degenerate segments may create spikes/NaNs in join logic.
- Study notes: Tight `CheckVsReference` indicates high sensitivity and specific historical regressions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linear_gradients.qps`
- Purpose: Extensive linear gradient suite for spread modes, alpha stops, vertical gradients, shape diversity, and brush transforms.
- Important symbols/configuration: two major blocks (`gradients`, `vertical_gradients`), plus line indicators.
- Dependencies: None external.
- Integration role: Primary linear gradient behavior baseline.
- Risks: Spread-mode repeat/reflect periodicity and transformed brush coordinate resolution.
- Study notes: Drawn guide lines encode expected gradient vectors.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linear_gradients_perspectives.qps`
- Purpose: Linear gradient rendering under projective quad transforms.
- Important symbols/configuration: `gradient` block with `mapQuadToQuad` variants and smooth transform enabled.
- Dependencies: None external.
- Integration role: Perspective + gradient interpolation validation.
- Risks: Projective interpolation precision and seam artifacts.
- Study notes: Compare tilted panels against no-transform to detect non-linear distortions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linear_resolving_gradients.qps`
- Purpose: Linear gradient tests in object-bounding coordinates emphasizing gradient resolution behavior across shapes/transforms.
- Important symbols/configuration: `gradient_setCoordinateMode ObjectBoundingMode`, spread mode switches, alpha-stop subset.
- Dependencies: None external.
- Integration role: Regression baseline for gradient resolving in normalized space.
- Risks: Object bounds computation differences across primitives.
- Study notes: Similar to `linear_gradients.qps` but intentionally normalized coordinates.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/lineconsistency.qps`
- Purpose: Checks consistency between polygon edges and separately drawn lines at fractional alignments; includes text baseline alignment checks.
- Important symbols/configuration: repeated `draw` block with `0.1` incremental translations.
- Dependencies: None external.
- Integration role: Detects half-pixel snapping inconsistencies between APIs.
- Risks: Stroke alignment policy changes can shift text/line relative placement.
- Study notes: Labels (`0.0`..`0.9`) make drift progression easy to inspect.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linedashes.qps`
- Purpose: Radial fan dash-style comparisons plus custom-dash path tests under AA off/on.
- Important symbols/configuration: `draw_lines` rotational loop, dash styles, `distinctLines` with custom pattern `[3 3]`.
- Dependencies: None external.
- Integration role: Baseline for dash pattern phase continuity under rotation and path stroking.
- Risks: Dash phase reset behavior across segments/paths.
- Study notes: Second section isolates cap style influence on identical custom dash pattern.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linedashes2.qps`
- Purpose: Advanced dash behavior suite for angled lines, offsets, cap styles, clipping with huge coordinates, cosmetic dashes.
- Important symbols/configuration: explicit `pen_setDashPattern`, `pen_setDashOffset` sweep, horizontal/vertical blocks, clip stress blocks.
- Dependencies: None external.
- Integration role: Deep regression suite for dash stroker and clipping integration.
- Risks: Phase computation under transforms and clipping can desynchronize dash starts.
- Study notes: Offset ladder demonstrates expected visual phase shift progression.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/linedashes2_aa.qps`
- Purpose: Antialiased wrapper for `linedashes2.qps`.
- Important symbols/configuration: `setRenderHint LineAntialiasing`; `import`.
- Dependencies: `linedashes2.qps`.
- Integration role: Isolates AA-specific differences for the same dash scenarios.
- Risks: AA edge blending may alter perceived dash lengths.
- Study notes: Best evaluated by diffing against non-AA counterpart.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/lines.qps`
- Purpose: Very broad line rendering test: directionality, clipping, AA/non-AA, scaling, steep slopes, zero-length lines, and specific historical bug cases.
- Important symbols/configuration: massive repeated radial line blocks, `points/points2/points3` zero-length tests, task-labeled regressions.
- Dependencies: None external.
- Integration role: One of the main stroke rasterization baselines.
- Risks: Any line raster algorithm change can surface here; includes precision-sensitive task reproductions.
- Study notes: Embedded task captions are explicit expected outcomes for regression triage.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/lines2.qps`
- Purpose: Thin-line width ramp (0.05 to 2.0), mirrored/rotated variants, with and without AA.
- Important symbols/configuration: `lines` block width sweep, mirrored/scaled copies.
- Dependencies: None external.
- Integration role: Pen-width threshold behavior baseline.
- Risks: Width quantization thresholds differ across backends.
- Study notes: AA and non-AA halves reveal transition points where lines become multi-pixel.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/lines3.qps`
- Purpose: Angular coverage test drawing lines in all directional octants, repeated with AA overlay and fractional translations, plus width=1 variants.
- Important symbols/configuration: `lines` block spanning 0..360° families, overlay red AA lines on black aliased lines.
- Dependencies: None external.
- Integration role: Directional uniformity and symmetry baseline.
- Risks: Typo `soslidline` appears; if parser is strict this could alter intended style.
- Study notes: Offset copy at `translate 250.5 0.5` stresses half-pixel behavior.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pathfill.qps`
- Purpose: Compares textured brush fills (`RGB` vs `ARGB`) with/without pen and with brush origin offset.
- Important symbols/configuration: `setBrushOrigin -30 -30`, pen toggles.
- Dependencies: `dome_rgb32.png`, `dome_argb32.png`.
- Integration role: Texture brush fill alignment/compositing baseline.
- Risks: ARGB premultiplication and origin offset handling can diverge.
- Study notes: Two labeled halves (“No offset” vs “-30 offset”) are direct control/experiment.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/paths.qps`
- Purpose: Path drawing baseline for non-cosmetic vs cosmetic pens, text-as-path, fill rules, and transformed rendering.
- Important symbols/configuration: paths `star`, `text`, `rectncircle` (`winding`), `curve`; `drawing`/`xform` blocks.
- Dependencies: Font availability (`arial`, `times`).
- Integration role: General path stroking/filling regression coverage.
- Risks: Path text outline depends on font metrics/outlines.
- Study notes: Lower half switches to cosmetic pen (`width 0`) for direct comparison.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/paths_aa.qps`
- Purpose: AA wrapper for `paths.qps`.
- Important symbols/configuration: `setRenderHint LineAntialiasing`; `import`.
- Dependencies: `paths.qps`.
- Integration role: Confirms path baseline behavior under AA.
- Risks: AA can alter fill boundary tolerance.
- Study notes: Compare against non-AA output for expected smoothing changes only.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pattern_xform.qps`
- Purpose: Tests pattern brush behavior under `NonCosmeticBrushPatterns` and `SmoothPixmapTransform` combinations, including 3D-like transform (`rotate_y`) and brush origins.
- Important symbols/configuration: `hintsuite` block matrix; `dots` block comparing brush origin and scaling.
- Dependencies: None external.
- Integration role: Validates device-locked vs transformed pattern semantics.
- Risks: Hint toggles may fail to invalidate cached brush textures.
- Study notes: Four-row hint matrix is the core oracle.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pattern_xform2.qps`
- Purpose: Further pattern transform/origin validation and brush update behavior when only transform/hint changes.
- Important symbols/configuration: `blockName` origin sweep `0..8`, toggling `NonCosmeticBrushPatterns`, cosmetic brush pen lines.
- Dependencies: None external.
- Integration role: Catches brush cache invalidation bugs.
- Risks: Pattern phase stale after transform/hint change.
- Study notes: Second part intentionally toggles hint mid-scene to expose state update issues.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pens.qps`
- Purpose: Comprehensive pen style/cap/join/alpha/stroke-width tests, including scaled dashed ellipse/path.
- Important symbols/configuration: `penstyles` and `joinstyles` blocks, transparent pens, varied dash styles.
- Dependencies: None external.
- Integration role: Main pen API behavior baseline.
- Risks: Dash scaling behavior and cap/join rendering under transforms.
- Study notes: Includes both simple lines and transformed geometric primitives for coverage breadth.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pens_aa.qps`
- Purpose: AA wrapper for `pens.qps`.
- Important symbols/configuration: `setRenderHint LineAntialiasing`; `import`.
- Dependencies: `pens.qps`.
- Integration role: Verifies pen behavior changes under AA.
- Risks: Expected antialias differences may mask unintended geometry shifts.
- Study notes: Use pairwise diff with non-AA to identify non-smoothing regressions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pens_cosmetic.qps`
- Purpose: Compares cosmetic/non-cosmetic pens at widths 0 and 2 over multiple scales, with AA off/on.
- Important symbols/configuration: `pen_setCosmetic`, reused `lines` block with `scale(1,1)/(4,1)/(1,4)/(4,4)` columns.
- Dependencies: None external.
- Integration role: Dedicated cosmetic semantics baseline.
- Risks: Cosmetic width should stay device-space; transform bugs show immediately here.
- Study notes: Labeled rows/columns make expected invariance explicit.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/perspectives.qps`
- Purpose: Perspective transform tests for image drawing and clipped transformed rectangles/texture brushes.
- Important symbols/configuration: `mapQuadToQuad` variants, `rotate_y` near 85° for clipping stress.
- Dependencies: `image.png`, `gam030.png`.
- Integration role: Projective transform rendering and clipping baseline.
- Risks: Near-edge-on transforms can trigger precision/clipping bugs.
- Study notes: “Perspective Clipping” label marks intentional extreme case.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/perspectives2.qps`
- Purpose: Dense perspective sweep over many `rotate_y` angles for two images, with fast vs smooth transform comparison.
- Important symbols/configuration: `row1` and `row2` angle ladders (50..180), smooth toggle.
- Dependencies: `zebra.png`, `dome_argb32.png`.
- Integration role: High-granularity projective sampling baseline.
- Risks: Around 89–91° where projection flips/degenerates, artifacts are likely.
- Study notes: The dense angle sequence is useful for finding discontinuity thresholds.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmap_rotation.qps`
- Purpose: Simple 90° repeated pixmap rotation with and without smooth transform.
- Important symbols/configuration: `drawing` block rotates four times around origin.
- Dependencies: `solid.png`.
- Integration role: Quick sanity test for rotational sampling path.
- Risks: Pixel center rounding differs between smooth and nearest.
- Study notes: Two labeled columns are direct side-by-side oracle.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmap_rotation2.qps`
- Purpose: Extreme upscale and rotation of a tiny image with smooth transform.
- Important symbols/configuration: `scale 400 400`, `rotate 45`, `drawImage solid2x2.png`.
- Dependencies: `solid2x2.png`.
- Integration role: Stress test for sampler precision and interpolation.
- Risks: Magnification can expose seam/bleeding and interpolation kernel issues.
- Study notes: Tight reference tolerance implies deterministic expected output.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmap_scaling.qps`
- Purpose: Large suite for image/pixmap scaling/flipping, alpha handling, and subrect extraction with fractional source coordinates.
- Important symbols/configuration: quadrants for solid/alpha image/pixmap, extensive `drawImage/drawPixmap` subrect strips.
- Dependencies: `solid2x2.png`, `alpha2x2.png`.
- Integration role: Core scaling/subrect sampling regression baseline.
- Risks: Fractional source rect rounding and alpha filtering differences.
- Study notes: Horizontal/vertical strip tests are particularly sensitive to sampling policy.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmap_subpixel.qps`
- Purpose: Repeated subpixel-offset pixmap and tiled-pixmap draws, then repeats under clipping path.
- Important symbols/configuration: `translate 20.1 0.1` loops in `draw_pixmaps` and `draw_tiled`.
- Dependencies: `border.png`.
- Integration role: Subpixel placement and clip interaction baseline for pixmap paths.
- Risks: Accumulated floating-point translation drift and clip-edge sampling artifacts.
- Study notes: Unclipped vs clipped sections isolate clip-related differences.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmapfragments.qps`
- Purpose: Tests `drawPixmapFragments` features: opacity, rotation, non-uniform scaling, multiple fragments.
- Important symbols/configuration: fragment argument tuples in one- and two-fragment calls.
- Dependencies: `dome_argb32/rgb32/indexed/indexed_mask/mono`.
- Integration role: Validates batched fragment rendering API.
- Risks: Fragment transform origin and alpha application per-fragment can regress.
- Study notes: Column captions align with each fragment option.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/pixmaps.qps`
- Purpose: Pixmap equivalent of `images.qps`: standard/subrect/scaled/smooth/rotated drawing across formats.
- Important symbols/configuration: `draw_stuff` block reused per pixmap format.
- Dependencies: `dome_argb32/rgb32/indexed/indexed_mask/mono`.
- Integration role: Baseline for `drawPixmap` code path.
- Risks: Pixmap backend-specific conversion differences vs image path.
- Study notes: Parallel structure with `images.qps` enables direct API-path comparisons.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/porter_duff.qps`
- Purpose: Comprehensive composition-mode matrix (Porter-Duff + blend modes) on semi-transparent primitives.
- Important symbols/configuration: offscreen `surface_begin/end` per mode, shared `predraw`/`postdraw`.
- Dependencies: None external.
- Integration role: Primary compositing correctness baseline.
- Risks: Premultiplied alpha math and mode implementation differences.
- Study notes: Grid labels provide direct mapping from cell to composition mode.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/porter_duff2.qps`
- Purpose: Composition-mode matrix variant using gradient-filled source/destination shapes.
- Important symbols/configuration: gradient-based `predraw` and multi-ellipse `postdraw`.
- Dependencies: None external.
- Integration role: Extends composition validation beyond flat-color inputs.
- Risks: Blend-mode correctness with gradients/alpha ramps is more error-prone.
- Study notes: Same grid layout as `porter_duff.qps` for easy side-by-side analysis.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/primitives.qps`
- Purpose: Wide primitive suite for rect/ellipse/polygon/polyline/pie/rounded rect/line behavior under pen/brush/AA/transforms.
- Important symbols/configuration: `testblock`, `lines`, `roundedrects`, and `drawShapes` blocks.
- Dependencies: None external.
- Integration role: General-purpose primitive rendering baseline.
- Risks: Script header has malformed duplicate `Version` comment; parser tolerance assumed.
- Study notes: Includes explicit AA on/off and subpixel-offset repeats for rounded rects.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/radial_gradients.qps`
- Purpose: Radial gradient spread-mode and alpha-stop tests across shapes, scaling, and brush transforms.
- Important symbols/configuration: `gradient_setRadial` with varying center/focal/radius, indicator ellipses.
- Dependencies: None external.
- Integration role: Core radial gradient baseline.
- Risks: Focal-point handling and repeat/reflect behavior often backend-sensitive.
- Study notes: Indicator overlays clarify expected focal/radius placement.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/radial_gradients_perspectives.qps`
- Purpose: Radial gradients under projective `mapQuadToQuad` transforms.
- Important symbols/configuration: shared `gradient` block rendered in three tilt scenarios.
- Dependencies: None external.
- Integration role: Perspective rendering validation for radial gradient sampling.
- Risks: Nonlinear interpolation and clipping under perspective.
- Study notes: Same panel structure as other `*_perspectives.qps` scripts for consistency.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/rasterops.qps`
- Purpose: Tests legacy raster operation composition modes (ROP-like source/destination bitwise ops).
- Important symbols/configuration: sequence of `setCompositionMode` values like `SourceAndDestination`, `NotSource`, etc.
- Dependencies: None external.
- Integration role: Ensures old raster-op modes remain functional.
- Risks: Some backends may partially support ROP modes, causing discrepancies.
- Study notes: Middle text column labels each ROP row for quick mapping.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/richtext.qps`
- Purpose: Validates `drawTextDocument` rich text layout with embedded images, alignment/valign combinations, and varying font size.
- Important symbols/configuration: HTML snippets with `<img align/valign>` and `<span style='font-size'>`.
- Dependencies: `:/images/border.png` resource path availability.
- Integration role: Rich text layout/rendering baseline.
- Risks: HTML/CSS subset interpretation and inline object baseline alignment differences.
- Study notes: Multiple pairings isolate top vs bottom alignment interactions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/sizes.qps`
- Purpose: Checks rendering consistency across incremental primitive sizes (10..19) with pen/no-pen and AA/no-AA passes.
- Important symbols/configuration: `testblock` covers rect/ellipse/roundrect/pie/arc/chord size ramps.
- Dependencies: None external.
- Integration role: Detects size-threshold rasterization anomalies.
- Risks: Small-size primitives are sensitive to rounding policy.
- Study notes: Four stacked passes isolate pen and AA contributions.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/smallcaps_path.qps`
- Purpose: Tests `path_addText` outline generation for small-caps font variant.
- Important symbols/configuration: `setFont ... SmallCaps`, then `drawPath text`.
- Dependencies: `times` font feature support.
- Integration role: Font style propagation to path outlines.
- Risks: Small-caps synthesis vs native small-caps availability can vary by platform/font.
- Study notes: Minimal script; useful as targeted regression for text-to-path style mapping.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/statictext.qps`
- Purpose: Mirrors text rendering scenarios using `drawStaticText` (cached layout path), including transforms, clipping, gradients, emoji, and decorations.
- Important symbols/configuration: `text_drawing` block; clip rect/path replays.
- Dependencies: Font and emoji fallback behavior.
- Integration role: Baseline for static text cache/render pipeline.
- Risks: Static text cache invalidation under transforms/hint changes.
- Study notes: Compare with `text.qps` and `glyphruns.qps` for API-specific differences.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/text.qps`
- Purpose: Extensive standard text drawing baseline: style variants, transforms, clipping, glyph-cache interaction, emoji/RTL aligned text, decorations, custom underline test fonts.
- Important symbols/configuration: `drawText`, `drawAlignedText`, gradient pen section, `QtUnderlineTest*` fonts.
- Dependencies: Fonts (`sansserif`, `Arial Black`, `QtUnderlineTest`, `QtUnderlineTest2`) and emoji shaping support.
- Integration role: Primary text rendering regression suite.
- Risks: Platform font fallback and shaping can cause non-portable differences.
- Study notes: Includes explicit glyph-cache stress sequence around changed gradient background.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/text_perspectives.qps`
- Purpose: Tests multi-size text rendering under perspective `mapQuadToQuad` transforms.
- Important symbols/configuration: `text` block with sizes 3..32; three tilted panel replays.
- Dependencies: Font rasterizer behavior.
- Integration role: Perspective transform coverage for text rendering.
- Risks: Small-font transformed hinting and sampling differences.
- Study notes: Gray background panel helps visualize distortion/aliasing.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/thinlines.qps`
- Purpose: Thin-geometry behavior under uniform/non-uniform scaling, rotation, and pseudo-3D `rotate_y`, with AA toggle.
- Important symbols/configuration: `drawing`, `univsnonuni`, and `row` blocks; AA enabled for second major pass.
- Dependencies: None external.
- Integration role: Validates how very thin strokes behave under complex transforms.
- Risks: Script uses `setRenderHint AntiAliasing` (case variation) which depends on parser alias tolerance.
- Study notes: Side-by-side uniform vs non-uniform scaled output is key comparison.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/tiled_pixmap.qps`
- Purpose: `drawTiledPixmap` baseline across pixmap formats, offsets, transforms, and smooth transform hint.
- Important symbols/configuration: `draw_stuff` block with normal/offset/xformed/smooth-xformed columns.
- Dependencies: `dome_argb32`, `dome_rgb32`, `dome_indexed`, `dome_indexed_mask`, `dome_mono` (extension-less names in script).
- Integration role: Tile sampler and pattern repeat correctness test.
- Risks: Filename extension assumptions and backend tile-origin differences.
- Study notes: Bottom/side captions label each column/row scenario clearly.

## `sources/desktop/qtbase/tests/baseline/painting/scripts/tinydashes.qps`
- Purpose: Stress test tiny dash patterns and huge-coordinate paths with scaling and AA toggles.
- Important symbols/configuration: cosmetic pen with very small dash pattern `[0.0004 0.0004]`, large ellipse path scaled down.
- Dependencies: None external.
- Integration role: Validates dash engine numerical robustness.
- Risks: Underflow/precision issues in dash length accumulation.
- Study notes: Compare AA off/on copies to ensure dash pattern does not collapse unpredictably.

