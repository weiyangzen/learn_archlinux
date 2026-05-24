# Research: sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-unpremultiplied-nocairo.node

Source group: `group-010748-4a2d1ad3c73e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-averages-nocairo.node`
- **Purpose:** Stress-test linear-gradient averaging/equivalence in the no-Cairo compare path across many parameter combinations.
- **Important symbols/config:** Massive grid of `blend { mode: difference; top: ...; bottom: ... }` pairs; top vs bottom gradients differ mainly by coordinate ranges (degenerate/near-degenerate vs very wide spans), with permutations of `interpolation` (`srgb`, `srgb-linear`, `oklab`, `oklch`), `hue-interpolation` (`shorter/longer/increasing/decreasing`), `premultiplied` true/false, stop layouts (uniform and offset/alpha variants).
- **Dependencies/integration role:** Feeds GSK compare harness; depends on gradient parser, color-space interpolation logic, premultiplication handling, repeat-mode sampling, and blend-difference correctness.
- **Risks/study notes:** High regression sensitivity to floating-point precision, stop normalization, and color-space conversions; extremely broad parameter sweep makes it valuable for catching subtle backend differences.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-averages-nocairo.png`
- **Purpose:** Golden image baseline for `linear-gradient-averages-nocairo.node`.
- **Integration role:** Pixel-compare target used by testsuite.
- **Risks/study notes:** Any renderer math drift (especially in color-space interpolation/premultiplied math) will show as widespread diff noise.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-interpolation-nocairo.node`
- **Purpose:** Compare default gradient interpolation vs explicit `srgb-linear`.
- **Important symbols/config:** `color-matrix` scales RGB by 255 to amplify tiny differences; `blend mode: difference` between two identical red→yellow gradients, except top sets `interpolation: srgb-linear`.
- **Dependencies/integration role:** Validates interpolation-mode switch in linear gradients for no-Cairo backend.
- **Risks/study notes:** Designed to turn subtle interpolation differences into visible output; failures likely indicate wrong interpolation default or conversion path.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-interpolation-nocairo.png`
- **Purpose:** Golden reference for interpolation difference test.
- **Integration role:** Expected output for compare harness.
- **Risks/study notes:** Small image; single-pixel deviations matter.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-nonorthogonal-scale.node`
- **Purpose:** Validate gradient behavior under non-uniform transform (`scale(2,1)`).
- **Important symbols/config:** Transformed diagonal gradient with hard midpoint stop (`0.5` repeated red/blue) plus black `color` overlays at expected seam locations.
- **Dependencies/integration role:** Exercises transform mapping + gradient coordinate evaluation under anisotropic scaling.
- **Risks/study notes:** Good detector for incorrect gradient-space transform inversion and aliasing around hard stop.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-nonorthogonal-scale.png`
- **Purpose:** Golden baseline for non-orthogonal scale gradient case.
- **Integration role:** Compare target for transformed-gradient correctness.
- **Risks/study notes:** Overlay markers make seam-placement regressions easy to catch.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-pad-color.node`
- **Purpose:** Test pad behavior and duplicated edge stops.
- **Important symbols/config:** Vertical gradient with repeated stops at `0` and `1` (`red→black` at start, `black→blue` at end) over bounds extending beyond gradient line.
- **Dependencies/integration role:** Validates stop tie-breaking, edge color selection, and out-of-range padding.
- **Risks/study notes:** Repeated-stop ordering bugs can flip edge bands.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-pad-color.png`
- **Purpose:** Golden reference for pad-color gradient behavior.
- **Integration role:** Baseline for stop-edge/pad handling.
- **Risks/study notes:** Edge rows are key signal.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-premultiplied-nocairo.node`
- **Purpose:** Check premultiplied handling for transparent endpoint interpolation.
- **Important symbols/config:** `color-matrix` amplifies channels/alpha; gradient from opaque red to fully transparent cyan-like endpoint (`rgba(0,255,255,0)`).
- **Dependencies/integration role:** Tests renderer’s premultiplied interpolation math in no-Cairo path.
- **Risks/study notes:** Classic artifact risk: hue bleed or darkening if unpremultiplied math is used accidentally.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-premultiplied-nocairo.png`
- **Purpose:** Golden output for premultiplied interpolation test.
- **Integration role:** Compare baseline.
- **Risks/study notes:** Expected result likely near-binary after amplification; easy to spot math regressions.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-unpremultiplied-nocairo.node`
- **Purpose:** Side-by-side compare of default (premultiplied) vs `premultiplied: false`.
- **Important symbols/config:** Two identical red→transparent-green gradients, second explicitly unpremultiplied; matrix boosts green/alpha heavily for visibility.
- **Dependencies/integration role:** Verifies that `premultiplied` flag is honored and changes result.
- **Risks/study notes:** If both halves match, flag may be ignored; if artifacts appear, blending/interp path is suspect.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-unpremultiplied-nocairo.png`
- **Purpose:** Golden image for premultiplied-vs-unpremultiplied side-by-side.
- **Integration role:** Baseline for flag behavior.
- **Risks/study notes:** Left/right contrast is the core assertion.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-with-64-colorstops.node`
- **Purpose:** Stress parser/renderer with a large number of stops and many repeated stop positions.
- **Important symbols/config:** 256×32 horizontal gradient; 64 stop segments with mixed `rgb`/`rgba`, dense adjacent duplicates to create hard transitions.
- **Dependencies/integration role:** Exercises stop sorting, segment interpolation, alpha handling, and performance for long stop lists.
- **Risks/study notes:** Good at exposing off-by-one/precision issues in stop lookup tables.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-with-64-colorstops.png`
- **Purpose:** Golden baseline for 64-stop gradient stress test.
- **Integration role:** Compare target.
- **Risks/study notes:** Band ordering/segment boundaries are primary failure signatures.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/lots-of-offscreens.node`
- **Purpose:** Stress nested offscreen composition via deep `cross-fade` chaining.
- **Important symbols/config:** 14 named nested cross-fades referencing prior nodes (`"foo1"`…`"foo14"`) with varied `progress`.
- **Dependencies/integration role:** Exercises render-node referencing, offscreen allocation/reuse, and recursive composition stability.
- **Risks/study notes:** Sensitive to lifetime/reference bugs and offscreen precision accumulation.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/lots-of-offscreens.png`
- **Purpose:** Golden output for deep offscreen chain.
- **Integration role:** Baseline for offscreen compositing correctness.
- **Risks/study notes:** Unexpected transparency/rounding differences can indicate intermediate-surface issues.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-clipped-inverted-alpha.node`
- **Purpose:** Validate interaction of `clip` with `mask` in `inverted-alpha` mode.
- **Important symbols/config:** Source is large `rebeccapurple`; mask is black rect offset to bottom-right; outer clip trims to 40×40.
- **Dependencies/integration role:** Tests ordering and bounds propagation between clip and mask passes.
- **Risks/study notes:** Common failure: mask applied pre/post clip in wrong order, causing wrong visible region.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-clipped-inverted-alpha.png`
- **Purpose:** Golden for clipped inverted-alpha masking.
- **Integration role:** Compare baseline.
- **Risks/study notes:** Edge pixels near clip boundary are important.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-empty-mask.node`
- **Purpose:** Define behavior when mask input is empty across all mask modes.
- **Important symbols/config:** Four `mask` nodes (`alpha`, `inverted-alpha`, `luminance`, `inverted-luminance`) with solid source colors and empty `container` as mask.
- **Dependencies/integration role:** Ensures empty-mask semantics are consistent per mode.
- **Risks/study notes:** Empty-node handling bugs can incorrectly show full source or garbage.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-empty-mask.png`
- **Purpose:** Golden baseline for empty-mask semantics.
- **Integration role:** Compare target.
- **Risks/study notes:** Quadrant outputs should differ only by mode rules.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-empty-source.node`
- **Purpose:** Define behavior when source input is empty across mask modes.
- **Important symbols/config:** Transparent color node guarantees scene bounds; then four masks with empty source and non-empty mask colors.
- **Dependencies/integration role:** Verifies empty-source propagation and ensures test remains measurable in compare framework.
- **Risks/study notes:** Prevents accidental “no bounds” edge case from hiding regressions.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-empty-source.png`
- **Purpose:** Golden for empty-source masking behavior.
- **Integration role:** Baseline in compare tests.
- **Risks/study notes:** Should mostly validate emptiness handling rather than color math.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-half-pixel.node`
- **Purpose:** Test subpixel mask alignment and sampling.
- **Important symbols/config:** Very small 3×2 scene; mask bounds start at `x=0.6`; source and mask are solid colors.
- **Dependencies/integration role:** Exercises fractional coverage/antialias behavior in mask composition.
- **Risks/study notes:** Highly sensitive to rasterization rules and rounding differences across backends.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-half-pixel.png`
- **Purpose:** Golden baseline for half-pixel mask offset case.
- **Integration role:** Compare reference for subpixel coverage.
- **Risks/study notes:** Tiny image amplifies any rounding policy mismatch.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes-in-opacity.node`
- **Purpose:** Verify mask modes when wrapped by an `opacity` node.
- **Important symbols/config:** `opacity: 0.6` around container with four mask modes in separate quadrants; gray masks overlap source rectangles.
- **Dependencies/integration role:** Tests compositing order: mask application vs parent opacity.
- **Risks/study notes:** Double-premultiply or wrong order can produce incorrect alpha attenuation.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes-in-opacity.png`
- **Purpose:** Golden for mask-modes-under-opacity behavior.
- **Integration role:** Baseline in compare harness.
- **Risks/study notes:** Relative quadrant intensity is key.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes-with-alpha.node`
- **Purpose:** Compare mask modes when mask itself has partial alpha.
- **Important symbols/config:** Four 50×50 quadrants; mask color `rgba(204,204,204,0.666667)` with mode changes.
- **Dependencies/integration role:** Validates interaction between mask luminance/alpha channels and mode inversion.
- **Risks/study notes:** Distinguishes alpha-based vs luminance-based interpretation.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes-with-alpha.png`
- **Purpose:** Golden for alpha-bearing mask mode behavior.
- **Integration role:** Compare baseline.
- **Risks/study notes:** Incorrect premultiplication can flatten differences between modes.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes.node`
- **Purpose:** Basic canonical test for four mask modes.
- **Important symbols/config:** Four colored sources (`red/lime/yellow/blue`), white masks, mode variants in quadrants.
- **Dependencies/integration role:** Sanity-check of mode semantics without mask alpha complexity.
- **Risks/study notes:** Good first-failure indicator before deeper mask tests.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-modes.png`
- **Purpose:** Golden baseline for canonical mask mode behavior.
- **Integration role:** Compare target.
- **Risks/study notes:** Simple palette makes mode inversion errors obvious.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-texture-color-alpha.node`
- **Purpose:** Test masking with texture alpha instead of flat-color mask.
- **Important symbols/config:** Source is solid color; mask is embedded PNG via data URL.
- **Dependencies/integration role:** Exercises texture decode + sampling + mask alpha application path.
- **Risks/study notes:** Failures may come from texture decoding, color/alpha channel interpretation, or mask sampling.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-texture-color-alpha.png`
- **Purpose:** Golden baseline for texture-driven mask alpha.
- **Integration role:** Compare reference.
- **Risks/study notes:** Pattern details help detect sampling/filter mistakes.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-with-opacity-nondisjoint-source.node`
- **Purpose:** Verify masking of a non-disjoint source (overlapping colored primitives).
- **Important symbols/config:** Source container has overlapping red horizontal and blue vertical bars; mask is semi-transparent white rect (`alpha 0.6`).
- **Dependencies/integration role:** Tests compositing when source already has internal overlap before mask operation.
- **Risks/study notes:** Wrong source flattening order can produce incorrect overlap color in masked area.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask-with-opacity-nondisjoint-source.png`
- **Purpose:** Golden baseline for nondisjoint-source + opacity mask case.
- **Integration role:** Compare target.
- **Risks/study notes:** Overlap region color is diagnostic.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask.node`
- **Purpose:** General mask behavior sanity test on multi-color source.
- **Important symbols/config:** Source container with red/yellow/magenta blocks; mask is black 50×50 rect at offset.
- **Dependencies/integration role:** Validates baseline mask composition and bounds unioning.
- **Risks/study notes:** Useful for checking mode-default semantics (`alpha` when unspecified).

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mask.png`
- **Purpose:** Golden baseline for basic mask test.
- **Integration role:** Compare reference output.
- **Risks/study notes:** Region clipping and color preservation are key checks.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/memoryformats.node`
- **Purpose:** Exhaustive texture memory-format coverage test.
- **Important symbols/config:** Large matrix of `texture { texture: memory { ... } }` samples; covers many packed/unpacked, premultiplied/non-premultiplied, integer/float, grayscale/alpha, RGB/BGR channel orders, and numerous YUV family formats (`NV*`, `YUV*`, `YVU*`, packed 4:2:2, `P010/P012/P016`, `S*`, 10-bit formats, etc.) with explicit `offset`, `stride`, `width/height`, gzipped data URLs.
- **Dependencies/integration role:** Validates format decoder/upload pipeline and shader sampling/conversion into render target.
- **Risks/study notes:** High risk area for stride/plane-offset bugs, channel swizzle mistakes, and YUV conversion errors; this file is a critical compatibility gate.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/memoryformats.png`
- **Purpose:** Golden atlas output for all memory-format samples.
- **Integration role:** Primary compare baseline for format support correctness.
- **Risks/study notes:** A single wrong tile often pinpoints one format path regression.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mipmap-generation-later.node`
- **Purpose:** Test delayed mipmap generation/reuse via named texture handle.
- **Important symbols/config:** First `texture-scale` (`nearest`) defines `"texture1"` from embedded PNG; second `texture-scale` (`trilinear`) reuses `"texture1"`.
- **Dependencies/integration role:** Ensures mipmap generation can occur after initial upload and when texture is later sampled with trilinear filtering.
- **Risks/study notes:** Resource lifecycle/cache bugs may appear only on second consumer.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mipmap-generation-later.png`
- **Purpose:** Golden for late mipmap generation scenario.
- **Integration role:** Compare baseline for texture reuse + filtering behavior.
- **Risks/study notes:** Left/right sample quality difference is expected signal.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mipmap-with-1x1.node`
- **Purpose:** Edge-case test for trilinear filtering on a 1×1 texture.
- **Important symbols/config:** Single embedded 1×1 PNG scaled to 10×10 with `filter: trilinear`.
- **Dependencies/integration role:** Verifies mipmap code handles minimal level chains without invalid reads.
- **Risks/study notes:** Guards against divide-by-zero/invalid LOD handling.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/mipmap-with-1x1.png`
- **Purpose:** Golden baseline for 1×1 mipmap/trilinear case.
- **Integration role:** Compare target.
- **Risks/study notes:** Any non-uniform output suggests sampling bugs.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/nested-rounded-clips.node`
- **Purpose:** Validate nested rounded-clip geometry and transform interaction.
- **Important symbols/config:** Inner rounded clip (`/5`) inside outer asymmetric rounded clip (`/25 0 0 0`), wrapped in `transform: scale(5)`; black `color` blocks mark expected excluded regions.
- **Dependencies/integration role:** Exercises clip path combination, corner radii handling, and transformed clip rasterization.
- **Risks/study notes:** Sensitive to clip intersection math and antialias edge handling.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/nested-rounded-clips.png`
- **Purpose:** Golden output for nested rounded clip test.
- **Integration role:** Compare baseline.
- **Risks/study notes:** Corner shape and blocker overlap confirm correctness.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/o-no.node`
- **Purpose:** Minimal text-rendering regression case for a single glyph.
- **Important symbols/config:** `text` node with font `"Noto Sans Mono 300"` and glyph string `"o"`.
- **Dependencies/integration role:** Depends on font resolution/shaping/text rendering path in GSK compare tests.
- **Risks/study notes:** Font availability/fallback can make this test environment-sensitive; useful for catching glyph rasterization or hinting regressions.

