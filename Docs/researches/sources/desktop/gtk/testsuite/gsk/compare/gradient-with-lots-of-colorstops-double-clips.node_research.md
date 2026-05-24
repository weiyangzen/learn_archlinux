# Research: sources/desktop/gtk/testsuite/gsk/compare/gradient-with-lots-of-colorstops-double-clips.node

Source group: `group-010747-b363398488fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-offsets-vertical-nocairo.png`
- Purpose: golden reference image for a vertical subpixel-offset fill test (No Cairo backend).
- Key data: PNG palette image, `200x200` (`IHDR c8 x c8`, indexed color), with ICC/sRGB chunks.
- Integration role: compared bytewise/pixelwise by GSK compare tests against renderer output.
- Risk/study note: paired `.node` is not in this work item, so expected geometry must be inferred from test name only.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-shift-nocairo.node`
- Purpose: verifies fill rasterization at subpixel translation boundaries and cache reuse.
- Important symbols/config:
  - Named node reuse: `child: fill "f"` then later `child: "f"`.
  - `transform: translate(0.01, 0)` is intentionally near quantization boundary (comment references 1/32 grid).
  - Second transform translates by integer-ish offset in Y to reuse same cached mask/texture.
- Dependencies: GSK node parser, fill/path rasterizer, transform quantization, render cache.
- Integration role: regression coverage for “leak into next pixel” and cache key correctness under subpixel transforms.
- Risk/study note: tiny delta values (`0.01`) are sensitive to backend rounding policy changes.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-shift-nocairo.png`
- Purpose: expected output for the subpixel-shift fill/cache test.
- Key data: RGBA PNG, `50x50`.
- Integration role: oracle image to detect anti-alias spill or cache-mismatch artifacts.
- Risk/study note: this test is precision-sensitive; small raster changes can fail comparison.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill-with-3d-contents-nocairo.node`
- Purpose: tests `fill` with a child that includes 3D transform content.
- Important symbols/config:
  - `translate3d(0, 0, 1)` inside fill child.
  - Large rectangular-ish path with `fill-rule: winding`.
  - Child color bounds `0 0 50 50`, green fill.
- Dependencies: fill node compositing, 3D transform handling, z-aware rendering path.
- Integration role: confirms fill can consume transformed child content correctly in No Cairo pipeline.
- Risk/study note: z/3D flattening differences across backends could alter coverage.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill-with-3d-contents-nocairo.png`
- Purpose: golden image for fill-with-3d-content case.
- Key data: indexed PNG, `50x50`, very small palette (black/green expected).
- Integration role: validates final mask/paint behavior of 3D child through fill.
- Risk/study note: palette output implies binary-like regions; aliasing changes are easy to catch.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill.node`
- Purpose: baseline `fill` behavior test.
- Important symbols/config:
  - Red `color` child over `100x100`.
  - Square path `M10 10 ... Z`.
  - `fill-rule: winding`.
- Dependencies: path parser, fill-rule implementation, child sampling.
- Integration role: canonical simple fill regression case.
- Risk/study note: should be stable; useful as sanity baseline before advanced fill tests.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill.png`
- Purpose: expected image for `fill.node`.
- Key data: RGBA PNG, `80x80`.
- Integration role: pixel oracle for simple winding fill.
- Risk/study note: if this fails, broad fill pipeline likely regressed.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill2.node`
- Purpose: compares `even-odd` fill rule on same geometry as `fill.node`.
- Important symbols/config:
  - Same square path and red child as `fill.node`.
  - `fill-rule: even-odd`.
- Dependencies: fill-rule switch logic.
- Integration role: ensures rule selection is respected.
- Risk/study note: with non-self-intersecting path, output should match winding; catches accidental rule coupling.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/fill2.png`
- Purpose: expected output for `fill2.node`.
- Key data: RGBA PNG, `80x80`.
- Integration role: verifies even-odd behavior on this path (likely identical to winding baseline).
- Risk/study note: image appears structurally same as `fill.png`, intentionally testing rule equivalence for this shape.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-antialias.node`
- Purpose: tests grayscale glyph antialias rendering at tiny scale.
- Important symbols/config:
  - Embedded tiny font (`boxes 2px`) via data URI.
  - `glyphs: 1 0`, `offset: 0 1`.
  - `hint-style: full`, `antialias: gray`, glyph color `#808080`.
  - Black backdrop `bounds: -1 -1 3 3`.
- Dependencies: text node, font loader from data URL, hinting + AA pipeline.
- Integration role: precision check for glyph edge coverage and AA mode.
- Risk/study note: very small raster target (`3x3`) makes this extremely sensitive.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-antialias.png`
- Purpose: golden image for tiny grayscale AA glyph test.
- Key data: RGBA PNG, `3x3`.
- Integration role: catches one-pixel AA/hinting differences.
- Risk/study note: any rasterizer or hinting drift is amplified at this size.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-cache-overflow-slices.node`
- Purpose: stress-tests glyph cache behavior with many glyph placements and multiple fonts/sizes, likely across atlas slices.
- Important symbols/config:
  - Large clip `0 -15 1024 1024`.
  - Several huge `text` blocks with dense glyph coordinate grids.
  - Mixed embedded and named fonts (`Font 26px`, `Font 24px`, `Font 2 26px`, etc.).
  - Background black + red glyph color layers.
- Dependencies: glyph atlas allocation/slicing, text batching, clip and coordinate handling.
- Integration role: regression test for cache overflow handling without corruption/misplacement.
- Risk/study note: heavy data URI fonts and large glyph lists can expose memory/indexing bugs.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-cache-overflow-slices.png`
- Purpose: expected output for slice-overflow glyph cache stress case.
- Key data: indexed PNG, `1024x1024`.
- Integration role: validates large-scene text rendering stability under cache pressure.
- Risk/study note: failures can manifest as missing tiles, wrong glyphs, or shifted blocks.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-cache-overflow.node`
- Purpose: stress test for glyph cache overflow/eviction with many font sizes in one frame.
- Important symbols/config:
  - Long sequence of `text` nodes from `210px` down to `12px`.
  - Repeated glyph IDs with small positional shifts.
  - Rotating colors (red/lime/blue/yellow/magenta/teal) to expose overlap/order issues.
- Dependencies: cache keying by font size, atlas eviction policy, draw-order correctness.
- Integration role: detects incorrect reuse/eviction when many scales coexist.
- Risk/study note: order-dependent bugs likely; this fixture is intentionally dense and adversarial.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-cache-overflow.png`
- Purpose: golden image for broad glyph cache overflow stress test.
- Key data: RGBA PNG, `500x200` (from `IHDR 0x01F4 x 0x00C8`).
- Integration role: reference for visible layering and overlap from many text passes.
- Risk/study note: subtle regressions may appear as color order artifacts, not just missing glyphs.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-none.node`
- Purpose: tests text rendering with hinting disabled.
- Important symbols/config:
  - Black background box around sample.
  - Embedded `boxes 16px` font via data URI.
  - `glyphs: 2`, `offset: 0 16`.
  - `hint-style: none`, `antialias: gray`, color `#808080`.
- Dependencies: hinting mode switch and grayscale AA.
- Integration role: baseline for comparing against slight/full hinting variants.
- Risk/study note: should preserve unhinted geometry; metric drift indicates mode leak.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-none.png`
- Purpose: expected rendering for `hint-style: none`.
- Key data: RGBA PNG, `18x18`.
- Integration role: visual oracle for unhinted glyph shape.
- Risk/study note: compare with slight/full tests to isolate hinting logic regressions.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-position-nocairo.node`
- Purpose: tests positional behavior of hinted glyphs at fractional offsets (No Cairo backend).
- Important symbols/config:
  - `glyphs: 4 16 0 0.4, 4 16 0 0.6` (same glyph at two subpixel Y offsets).
  - `hint-style: slight`.
  - Gray backdrop bounds include negative Y for ascent inspection.
- Dependencies: hinting + subpixel placement interactions.
- Integration role: ensures positional changes are preserved/quantized as expected.
- Risk/study note: comments absent here, but twin offsets imply a direct differential check.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-position-nocairo.png`
- Purpose: golden output for hinted fractional-position test.
- Key data: RGBA PNG, `40x40`.
- Integration role: catches positional snapping differences in No Cairo path.
- Risk/study note: sensitive to fixed-point rounding/hinting thresholds.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-slight.node`
- Purpose: tests `hint-style: slight` rendering.
- Important symbols/config:
  - Same scaffold as hinting-none case, same embedded `boxes 16px`.
  - `hint-style: slight`, `antialias: gray`.
- Dependencies: slight-hint interpreter path.
- Integration role: comparison anchor between none/full/slight modes.
- Risk/study note: expected to alter stems/metrics subtly versus `none`.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-hinting-slight.png`
- Purpose: expected image for slight hinting mode.
- Key data: RGBA PNG, `18x18`.
- Integration role: confirms slight hinting outputs deterministic pixel pattern.
- Risk/study note: one-pixel differences are meaningful here.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-scaling.node`
- Purpose: tests glyph rendering under extreme transform scaling.
- Important symbols/config:
  - Whole text node under `transform: scale(256)`.
  - Embedded tiny `boxes 1.5` font.
  - `hint-style: slight`, offset `0 2`.
- Dependencies: transform pipeline, glyph outline scaling, hinting with transformed text.
- Integration role: regression for precision/overflow when scaling tiny fonts massively.
- Risk/study note: high scale can expose integer overflow, clipping, or AA instability.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-scaling.png`
- Purpose: golden output for extreme glyph scaling.
- Key data: RGBA PNG, `258x514`.
- Integration role: verifies large transformed glyph region shape and continuity.
- Risk/study note: failures may appear as banding, clipping, or empty output.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-subpixel-position.node`
- Purpose: tests unhinted glyph positioning at fractional offsets.
- Important symbols/config:
  - Same dual placements (`0.4`, `0.6`) as hinted-position test.
  - `hint-style: none`.
- Dependencies: subpixel placement without hint correction.
- Integration role: paired with hinted variant to isolate hinting effects from placement logic.
- Risk/study note: useful for checking if hinting mode accidentally affects unhinted path.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/glyph-subpixel-position.png`
- Purpose: expected output for unhinted subpixel position test.
- Key data: RGBA PNG, `40x40`.
- Integration role: detects subpixel quantization shifts and backend-specific rounding.
- Risk/study note: compare directly against hinted-position PNG for diagnosis.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/gradient-premultiply-end-values.node`
- Purpose: validates gradient interpolation at stop endpoints with transparent colors and `premultiplied: false`.
- Important symbols/config:
  - Repeated stop offsets at `0` and `1` with transparent/opaque transitions.
  - Mix of radial and linear gradients across multiple rows.
  - Exercises `repeat: none`, `repeat`, and `reflect`.
- Dependencies: gradient evaluator, stop sorting/equality handling, non-premultiplied interpolation path.
- Integration role: catches endpoint color contamination and repeat-mode edge bugs.
- Risk/study note: identical-offset stops are a known corner case for interpolation code.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/gradient-premultiply-end-values.png`
- Purpose: golden image for non-premultiplied endpoint-gradient matrix.
- Key data: indexed PNG, `170x230`.
- Integration role: verifies endpoint behavior across linear/radial and repeat modes.
- Risk/study note: tiny endpoint errors can create visible fringe lines.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/gradient-with-lots-of-colorstops-double-clips.node`
- Purpose: stress test for linear gradient with many adjacent equal-position stops.
- Important symbols/config:
  - `bounds: 0 0.5 10 9` (fractional bound).
  - Many stop pairs at same offsets (`0.1`, `0.3`, `0.5`, etc.) to create hard transitions.
- Dependencies: stop parser, double-clip and step transition handling.
- Integration role: regression for color-stop clipping and precision at near-pixel scales.
- Risk/study note: fractional Y bound (`0.5`) adds raster edge sensitivity.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/gradient-with-lots-of-colorstops-double-clips.png`
- Purpose: expected output for dense color-stop gradient case.
- Key data: RGBA PNG, `10x10`.
- Integration role: compact oracle for stop transition correctness.
- Risk/study note: very small target magnifies per-pixel transition errors.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-glyph.node`
- Purpose: renders extremely large text glyphs.
- Important symbols/config:
  - `font: "Cantarell 800"`.
  - `glyphs: "ABC"`.
- Dependencies: system font lookup (Cantarell), huge glyph raster and layout bounds.
- Integration role: stress path for very large glyphs and atlas/render target sizing.
- Risk/study note: if Cantarell fallback differs across environments, shape may diverge.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-glyph.png`
- Purpose: golden image for huge glyph rendering.
- Key data: RGBA PNG, very large canvas `2000x700`.
- Integration role: validates clipping, memory handling, and glyph integrity at giant sizes.
- Risk/study note: file is large and costly in CI diffing; useful for high-stress regressions.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-height-hdr.node`
- Purpose: tests extremely large HDR color node height.
- Important symbols/config:
  - HDR color: `color(rec2100-pq 1 1 1)`.
  - Bounds height `33333` (explicitly beyond ~32k).
- Dependencies: HDR color-state support, large-rect handling in GPU/Cairo fallback.
- Integration role: ensures oversized HDR nodes do not crash or clip incorrectly.
- Risk/study note: comments explicitly mention tripping modern GPUs/Cairo limits.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-height-hdr.png`
- Purpose: expected output for huge-height HDR bounds test.
- Key data: indexed PNG, approx `128x33333`.
- Integration role: confirms renderer can serialize/compare oversized vertical outputs.
- Risk/study note: massive dimension with minimal content can still stress allocation paths.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-height.node`
- Purpose: non-HDR counterpart of huge-height stress, with transparent color and non-integer bounds.
- Important symbols/config:
  - `bounds: 0 0 135.7 33333.3`.
  - Transparent fill.
- Dependencies: large-rect clipping and floating-point-to-integer rounding in bounds calculations.
- Integration role: validates oversized transparent nodes and rounding behavior.
- Risk/study note: fractional large bounds can reveal off-by-one clipping bugs.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-height.png`
- Purpose: expected image for huge-height non-HDR test.
- Key data: indexed PNG, approx `135x33334`.
- Integration role: oracle for large transparent extent handling.
- Risk/study note: subtle dimension rounding changes can fail exact compare.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-width-hdr.node`
- Purpose: HDR large-width stress test.
- Important symbols/config:
  - HDR PQ color.
  - Bounds `33333 x 128`.
- Dependencies: horizontal large texture allocation, HDR pass-through.
- Integration role: complements huge-height-hdr for axis-specific overflow behavior.
- Risk/study note: row stride/tiling bugs are more likely in huge-width cases.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-width-hdr.png`
- Purpose: expected output for huge-width HDR case.
- Key data: indexed PNG, approx `33333x128`.
- Integration role: validates giant horizontal extent rendering.
- Risk/study note: very wide images can trigger backend maximum-texture constraints.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-width.node`
- Purpose: non-HDR large-width + fractional rounding test.
- Important symbols/config:
  - Transparent color.
  - Bounds `33333.3 x 135.7`.
- Dependencies: float bounds rounding and wide-surface clipping.
- Integration role: axis-paired with huge-height for non-HDR overflow behavior.
- Risk/study note: fractional width at >32k is a high-risk rounding boundary.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/huge-width.png`
- Purpose: expected output for huge-width non-HDR case.
- Key data: indexed PNG, approx `33334x135`.
- Integration role: detects regressions in wide transparent node handling.
- Risk/study note: dimension quantization differences are likely failure mode.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inset-shadow-multiple.node`
- Purpose: tests compositing of multiple inset shadows from different directions/colors.
- Important symbols/config:
  - Four `inset-shadow` nodes over same `outline: 0 0 50 50 / 0`.
  - Offsets: `(0,10)`, `(10,0)`, `(-10,0)`, `(0,-10)`.
  - Colors: red, blue, green, cyan.
- Dependencies: inset-shadow shader, ordering/compositing of multiple shadows.
- Integration role: checks directional offsets and blend stacking.
- Risk/study note: sign handling for `dx/dy` is explicitly exercised.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inset-shadow-multiple.png`
- Purpose: golden image for multi-inset-shadow composition.
- Key data: RGBA PNG, `50x50`.
- Integration role: verifies expected directional color placement.
- Risk/study note: blend order regressions are visible as wrong edge color dominance.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inter-hinting.node`
- Purpose: compares hinting and hint-metrics combinations using Inter Variable font.
- Important symbols/config:
  - Four quadrants via transforms, each rendering `"Ai"` at scale `10`.
  - Variant settings:
    - no hinting,
    - default hinting,
    - `hint-style:none + hint-metrics:on`,
    - default hint-style + `hint-metrics:on`.
  - Embedded Inter variable font data URI for deterministic test font.
- Dependencies: variable-font loader, hinting engine, hint-metrics behavior.
- Integration role: matrix test for glyph shape vs metric snapping interactions.
- Risk/study note: this is a high-value regression fixture for text layout consistency.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inter-hinting.png`
- Purpose: expected output for Inter hinting matrix.
- Key data: RGBA PNG, `300x240`.
- Integration role: side-by-side oracle for four hinting modes.
- Risk/study note: cross-quadrant alignment differences are key debugging signals.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inter-optical-scaling.node`
- Purpose: validates optical-size behavior across font size/transform combinations.
- Important symbols/config:
  - Renders `"O"` multiple times at different scale/font pairs, aiming for similar apparent size.
  - Uses explicit variable font instances with `@wght=400,opsz=...` for larger sizes.
  - `hint-style: none` to isolate optical-shape changes from hinting.
- Dependencies: variable-font axis parsing (`opsz`, `wght`), text transform stack.
- Integration role: regression test for optical-size axis application under scaling.
- Risk/study note: nontrivial because logical font size and transform are jointly varied.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/inter-optical-scaling.png`
- Purpose: golden image for optical-scaling sequence.
- Key data: RGBA PNG, `390x100`.
- Integration role: confirms consistent perceived glyph evolution across opsz values.
- Risk/study note: small shape differences are expected; wrong axis mapping causes obvious divergence.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/invalid-transform.node`
- Purpose: ensures invalid transform result (scale to zero) produces no drawable content without crashing.
- Important symbols/config:
  - `transform: scale(0)` around red color node.
  - Separate transparent `color` node (`1x1`) to force non-empty render size.
- Dependencies: transform validation/path, error-tolerant node semantics.
- Integration role: parser/runtime robustness test for degenerate transforms.
- Risk/study note: comments explicitly state this is valid input and should draw nothing.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/invalid-transform.png`
- Purpose: expected output for invalid/degenerate transform case.
- Key data: RGBA PNG, `1x1`.
- Integration role: confirms fallback rendering size exists while transformed content is absent.
- Risk/study note: any non-transparent pixel indicates incorrect degenerate-transform handling.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/isolation.node`
- Purpose: tests `isolation` semantics with combinations of `background` and `copy-paste`.
- Important symbols/config:
  - Named container `"node1"` includes `composite` clear op plus `copy/paste` reuse.
  - Eight scenarios: `none`, `background`, `copy-paste`, both, and `not ...` negated forms plus `all`.
  - Two large background bands (green top, red bottom) to expose compositing/isolation effects.
- Dependencies: isolation node flags, copy/paste state capture, Porter-Duff `clear`.
- Integration role: broad behavioral matrix for isolation mode correctness.
- Risk/study note: stateful copy/paste interactions are easy to regress when optimizing render passes.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/isolation.png`
- Purpose: golden output for isolation mode matrix.
- Key data: indexed PNG, `200x300`.
- Integration role: visual confirmation across 8 isolation configurations.
- Risk/study note: row/column mismatches help pinpoint specific flag logic failures.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/issue-3615.node`
- Purpose: regression fixture for issue #3615 (clip/rounded-clip/transform interaction).
- Important symbols/config:
  - Nested transform + clip + rounded-clip, with large `scale(10)` and post `translate(0,100)`.
  - External clip rectangle `250 0 587 166`.
  - Additional black marker bars at increasing Y to define expected edge slope.
- Dependencies: clip stack composition, transform ordering, rounded clip rasterization.
- Integration role: reproduces and guards specific historical bug.
- Risk/study note: marker bars suggest validating exact clipped contour/extent progression.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/issue-3615.png`
- Purpose: expected output for issue #3615 regression.
- Key data: RGBA PNG, `50x200`.
- Integration role: confirms transformed rounded-clip appears at correct clipped offsets.
- Risk/study note: edge placement and marker alignment are the critical checks.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/issue-8184.node`
- Purpose: regression fixture for issue #8184 (rotated texture-scale inside rounded clip with large bounds).
- Important symbols/config:
  - `rounded-clip` with huge clip rect `-450 300 900 600 / 15`.
  - Child rotated `90°`, then `texture-scale` over gigantic bounds `-2000..4000`.
  - `memory` texture is 1x1 RGB8 red (`data: "FF0000"`), `filter: nearest`.
  - Border overlay for visual boundary.
- Dependencies: texture-scale with transforms, memory texture parsing, large coordinate clipping.
- Integration role: validates stability/correctness in extreme coordinate spaces.
- Risk/study note: likely targeted at clip precision or integer overflow paths.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/issue-8184.png`
- Purpose: golden output for issue #8184 regression.
- Key data: indexed PNG, `900x600`.
- Integration role: confirms clipped red field and border geometry are preserved.
- Risk/study note: large canvas makes coordinate-system bugs obvious.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-3d-nocairo.node`
- Purpose: tests 3D-transformed linear gradient rendering in No Cairo path.
- Important symbols/config:
  - Outer clip `1 -25 50 50`.
  - `transform: perspective(100) rotateY(45)`.
  - Linear gradient with hard split at `0.5` from red to lime.
- Dependencies: 3D transform stack, perspective projection, gradient sampling under transform.
- Integration role: verifies gradient edge and clipping after 3D rotation.
- Risk/study note: hard stop at same position is sensitive to sampling precision.

### FILE: `sources/desktop/gtk/testsuite/gsk/compare/linear-gradient-3d-nocairo.png`
- Purpose: expected output for 3D linear-gradient test.
- Key data: RGBA PNG, `50x50`.
- Integration role: checks transformed red/lime split and clipped projection shape.
- Risk/study note: aliasing at the split line is expected to be strict in this fixture.

