# Research: sources/desktop/gtk/testsuite/gsk/compare/composite-source-all-opaque-with-complex-mask.node

Source group: `group-010746-fd17c854a414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/compare/arithmetic-bounds.node`
Purpose: verifies `arithmetic` node bounds handling over a base `color`.  
Key config: base `bounds 0 0 10 10`; arithmetic `bounds 0.5 0.5 9 9`, `k: 0 0 0 0.8`.  
Deps/integration: GSK parser + arithmetic shader path; used by compare harness.  
Risks/study: fractional bounds precision/regression around clip math.

### `sources/desktop/gtk/testsuite/gsk/compare/arithmetic-bounds.png`
Purpose/integration: golden render for `arithmetic-bounds.node`.  
Key data: tiny indexed PNG; compare baseline only.  
Risks/study: any rasterization/rounding drift fails pixel diff.

### `sources/desktop/gtk/testsuite/gsk/compare/big-box-glyph.node`
Purpose: stress text glyph rendering under large scale transform.  
Key config: `transform scale(32)`, inline TTF via data URL, `glyphs: 7 10`.  
Deps/integration: text shaping + font loader + transform composition.  
Risks/study: glyph metrics, color-font parsing, large-scale raster precision.

### `sources/desktop/gtk/testsuite/gsk/compare/big-box-glyph.png`
Purpose/integration: baseline for large scaled glyph test.  
Risks/study: catches text raster and transform regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down-nearest.node`
Purpose: tests texture downscaling with nearest filtering.  
Key config: `texture-scale`, `filter: nearest`, very large embedded checkerboard, target `750x750`.  
Deps/integration: texture sampling pipeline + explicit filter mode handling.  
Risks/study: accidental linear filtering or mipmap behavior changes.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down-nearest.png`
Purpose: golden output for nearest-scaled checkerboard.  
Risks/study: aliasing pattern should match exactly.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down.node`
Purpose: baseline downscale using plain `texture` node (default sampling path).  
Key config: same large checkerboard to `750x750`.  
Deps/integration: default sampler behavior under minification.  
Risks/study: default filter policy regressions vs explicit nearest variant.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down.png`
Purpose: golden output for default downscale path.  
Risks/study: compares against nearest variant to detect filter differences.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down2.node`
Purpose: workaround-style test for problematic downscale corners.  
Key config: `clip 3 3 57 57`, `transform scale(0.042)`, texture `1500x1500`.  
Deps/integration: clip + transform + texture interplay.  
Risks/study: edge/corner artifacts and clip-space rounding.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard-scaled-down2.png`
Purpose: golden output for clipped/scaled checkerboard variant.  
Risks/study: sensitive to clip edge math.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard.node`
Purpose: full-size checkerboard texture render stress.  
Key config: giant embedded PNG to `1500x1500`.  
Deps/integration: large texture upload/sampling path.  
Risks/study: oversized texture handling and deterministic decode.

### `sources/desktop/gtk/testsuite/gsk/compare/big-checkerboard.png`
Purpose: baseline for full-size checkerboard render.  
Risks/study: catches large-texture pipeline regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/big-glyph.node`
Purpose: simple large text rendering sanity test.  
Key config: `font:"Cantarell 500"`, `glyphs:"ABC"`.  
Deps/integration: system font resolution + glyph rasterization.  
Risks/study: font fallback differences across environments.

### `sources/desktop/gtk/testsuite/gsk/compare/big-glyph.png`
Purpose: expected raster for `big-glyph.node`.  
Risks/study: platform font differences may cause nondeterminism.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-difference.node`
Purpose: validate `blend mode: difference`.  
Key config: overlapping red/blue rectangles offset by 50 px.  
Deps/integration: blend operator implementation.  
Risks/study: channel math and overlap region correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-difference.png`
Purpose: golden output for difference blend.  
Risks/study: detects blend equation regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-in-rotate.node`
Purpose: verifies blend behavior under parent rotation.  
Key config: `rotate(90)` wrapping default blend of red+blue boxes.  
Deps/integration: transform-before-blend ordering.  
Risks/study: matrix composition and rotated bounds clipping.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-in-rotate.png`
Purpose: baseline for rotated blend test.  
Risks/study: catches ordering/transform bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-invisible-child.node`
Purpose: tests blend node with zero-size/invisible children.  
Key config: two `multiply` blends where one child has width `0`.  
Deps/integration: culling + blend fallback behavior.  
Risks/study: crashes, NaNs, or unexpected color contribution from empty nodes.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-invisible-child.png`
Purpose: expected output when blend children are partially invisible.  
Risks/study: validates empty-child handling is stable.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-modes.node`
Purpose: side-by-side compare of `difference` vs `normal`.  
Key config: two blend blocks at different x offsets.  
Deps/integration: multiple blend modes in one frame.  
Risks/study: mode dispatch and batching interactions.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-modes.png`
Purpose: golden image for multi-mode blend test.  
Risks/study: quickly reveals wrong mode routing.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-normal.node`
Purpose: baseline for standard source-over blend behavior.  
Key config: overlapping red/blue rectangles.  
Deps/integration: default blend pipeline.  
Risks/study: reference for other blend-mode tests.

### `sources/desktop/gtk/testsuite/gsk/compare/blend-normal.png`
Purpose: expected output for normal blend.  
Risks/study: confirms baseline compositing math.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-child-bounds-oversize.node`
Purpose: tests blur with extremely large child bounds clipped to viewport.  
Key config: clip `100x100`, blurred red child with `32768x32768` extent.  
Deps/integration: blur kernel bounds limiting and overflow safety.  
Risks/study: integer overflow, huge offscreen allocations.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-child-bounds-oversize.png`
Purpose: golden result for oversize blur child test.  
Risks/study: catches clipping/overflow regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-contents-outside-of-clip.node`
Purpose: ensures blur from neighbors outside clip is handled correctly.  
Key config: clip at `-37,59,50,50`; four blurred red tiles around center; amplified via `color-matrix(256)`.  
Deps/integration: blur spread, clip intersection, offscreen composition.  
Risks/study: leaking/omitting blurred contributions across clip edges.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-contents-outside-of-clip.png`
Purpose: expected output for outside-clip blur contribution case.  
Risks/study: edge-content sampling correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-huge-contents-outside-of-clip.node`
Purpose: same as prior but with huge source extents (`20000`).  
Key config: giant bounds around clipped focal area + blur 17.  
Deps/integration: robust clipping with very large coordinates.  
Risks/study: overflow/performance regressions in blur region math.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-huge-contents-outside-of-clip.png`
Purpose: baseline for huge-outside blur stress case.  
Risks/study: verifies huge coordinates behave same as normal case.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-scaled.node`
Purpose: checks blur under downscaling and layering with blue markers.  
Key config: scaled blur (`scale(0.125)`, `blur 32`) between blue framing colors.  
Deps/integration: blur radius scaling semantics.  
Risks/study: wrong radius normalization under transforms.

### `sources/desktop/gtk/testsuite/gsk/compare/blur-scaled.png`
Purpose: expected output for scaled blur behavior.  
Risks/study: catches transform-aware blur mismatches.

### `sources/desktop/gtk/testsuite/gsk/compare/blurred-lines.node`
Purpose: texture render of pre-blurred line asset sanity check.  
Key config: 10x20 embedded PNG drawn into 20x20 bounds.  
Deps/integration: texture scaling and decode path.  
Risks/study: verifies sampling keeps intended blur profile.

### `sources/desktop/gtk/testsuite/gsk/compare/blurred-lines.png`
Purpose: golden render for blurred-lines texture.  
Risks/study: texture filtering/output determinism.

### `sources/desktop/gtk/testsuite/gsk/compare/border-bottom-right.node`
Purpose: checks border side widths targeting bottom/right only.  
Key config: `widths: 0 10 10 0`.  
Deps/integration: per-side border rasterization.  
Risks/study: side ordering bugs (top/right/bottom/left mapping).

### `sources/desktop/gtk/testsuite/gsk/compare/border-bottom-right.png`
Purpose: expected output for asymmetric border widths.  
Risks/study: catches side-index regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/border-circle-with-non-pixel-aligned-center.node`
Purpose: anti-alias test for near-circular inset-shadow with non-integer center after scale.  
Key config: `scale(1.25)`, radii `10` vs `9.9`, contrast boosted by color-matrix/offset.  
Deps/integration: rounded geometry raster and AA stability.  
Risks/study: subpixel center handling artifacts.

### `sources/desktop/gtk/testsuite/gsk/compare/border-circle-with-non-pixel-aligned-center.png`
Purpose: baseline for subpixel circular border AA behavior.  
Risks/study: detects jitter/banding around curved edges.

### `sources/desktop/gtk/testsuite/gsk/compare/border-colorstates.node`
Purpose: tests border rendering across different color spaces/state encodings.  
Key config: `srgb`, `srgb-linear`, `rec2100-pq` entries; thick and thin outlines.  
Deps/integration: color-state conversion pipeline.  
Risks/study: color management inconsistencies.

### `sources/desktop/gtk/testsuite/gsk/compare/border-colorstates.png`
Purpose: expected output for mixed color-state borders.  
Risks/study: validates conversions converge visually.

### `sources/desktop/gtk/testsuite/gsk/compare/border-one-rounded.node`
Purpose: tests one-corner rounded border clip/coverage.  
Key config: outline `/ 0 0 0 20` plus pink marker blocks to indicate clipped-out area.  
Deps/integration: per-corner radius masking.  
Risks/study: corner raster stair-step/coverage errors.

### `sources/desktop/gtk/testsuite/gsk/compare/border-one-rounded.png`
Purpose: baseline for one-rounded-corner border behavior.  
Risks/study: verifies exact clipped corner footprint.

### `sources/desktop/gtk/testsuite/gsk/compare/border-opacity.node`
Purpose: opacity applied to border node.  
Key config: parent `opacity:0.4`, border `widths:5` on `50x50`.  
Deps/integration: alpha multiplication and border compositing.  
Risks/study: double-premultiply or incorrect edge alpha.

### `sources/desktop/gtk/testsuite/gsk/compare/border-opacity.png`
Purpose: expected translucent border output.  
Risks/study: alpha tracking regression guard.

### `sources/desktop/gtk/testsuite/gsk/compare/border-zero-width-color.node`
Purpose: border color indexing when one side width is zero.  
Key config: rounded outline, `widths: 40 0`, two colors, clipped viewport.  
Deps/integration: border side-color mapping with skipped edges.  
Risks/study: color bleed from zero-width side.

### `sources/desktop/gtk/testsuite/gsk/compare/border-zero-width-color.png`
Purpose: baseline for zero-width border-color behavior.  
Risks/study: ensures no phantom side rendering.

### `sources/desktop/gtk/testsuite/gsk/compare/borders-rotated.node`
Purpose: border under rotation+translation transform.  
Key config: transform `translate(110,0) rotate(90)` around bordered container.  
Deps/integration: transform of stroke geometry and bounds.  
Risks/study: rotated border clipping or offset mistakes.

### `sources/desktop/gtk/testsuite/gsk/compare/borders-rotated.png`
Purpose: expected raster for rotated border case.  
Risks/study: catches transform-order regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/borders-scaled.node`
Purpose: border scaling behavior under large transform.  
Key config: `translate` then `scale(3,3)` with base outline `50x50`.  
Deps/integration: stroke scaling semantics.  
Risks/study: incorrect border thickness scaling or snapping.

### `sources/desktop/gtk/testsuite/gsk/compare/borders-scaled.png`
Purpose: golden output for scaled border test.  
Risks/study: validates scale-space stroke behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/bug-early-exit-doesnt-clear-clip-mask.node`
Purpose: regression test for clip-mask state leak after transform early-exit.  
Key config: rounded clip + tiny-scale perspective transform that aborts, followed by colors.  
Deps/integration: renderer state stack/clip-mask reset logic.  
Risks/study: stale clip mask affecting subsequent draws.

### `sources/desktop/gtk/testsuite/gsk/compare/bug-early-exit-doesnt-clear-clip-mask.png`
Purpose: expected output demonstrating clip state correctly restored.  
Risks/study: detects reintroduction of leaked mask bug.

### `sources/desktop/gtk/testsuite/gsk/compare/cairo-coordinates.node`
Purpose: validates cairo node coordinate mapping vs declared bounds.  
Key config: black background; cairo script fills large red then inner yellow in 10x10 surface.  
Deps/integration: CairoScript execution + bounds clipping.  
Risks/study: coordinate normalization/scaling mismatches.

### `sources/desktop/gtk/testsuite/gsk/compare/cairo-coordinates.png`
Purpose: baseline for cairo coordinate test.  
Risks/study: catches script-space vs node-space regression.

### `sources/desktop/gtk/testsuite/gsk/compare/cairo-translations.node`
Purpose: tests copy/translation semantics for cairo nodes and named-node reuse.  
Key config: `node1` rendered, translated; `node2` with bounds translated back.  
Deps/integration: named-node references + transform application.  
Risks/study: double-transform or bounds origin errors.

### `sources/desktop/gtk/testsuite/gsk/compare/cairo-translations.png`
Purpose: expected output for cairo translation behavior.  
Risks/study: verifies consistent placement.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-all-clipped-issue-7044.node`
Purpose: regression for “all clipped” detection with mixed scissor/rounded/non-pixel clips.  
Key config: nested clip hierarchy where final clip is outside scissor and non-scissorable.  
Deps/integration: clip intersection optimizer.  
Risks/study: false “clipping broken” path, incorrect draw attempts.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-all-clipped-issue-7044.png`
Purpose: baseline for issue 7044 clip optimization fix.  
Risks/study: confirms complete cull is handled safely.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-contained.node`
Purpose: tests contained clip under rotation with reference black blocks.  
Key config: rotated clip over red square + black alignment markers.  
Deps/integration: transformed clip containment math.  
Risks/study: clip-space transform precision.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-contained.png`
Purpose: expected result for transformed contained clip.  
Risks/study: marker pixels expose off-by-one errors.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-coordinates-2d.node`
Purpose: ensures sharp clip boundaries for pure 2D transform path.  
Key config: `scale(2)` + clip to `10..40` inside transparent container.  
Deps/integration: 2D clip/scissor fast path.  
Risks/study: accidental offscreen + filtering blur.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-coordinates-2d.png`
Purpose: baseline for sharp 2D clip edge.  
Risks/study: detects softened edges.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-coordinates-nocairo.node`
Purpose: same geometry as 2D test but forced 3D category (`perspective(200)`).  
Key config: perspective + scale with clip.  
Deps/integration: general transform/offscreen path.  
Risks/study: compare against 2D version for edge quality changes.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-coordinates-nocairo.png`
Purpose: expected output for 3D-category clip case.  
Risks/study: validates no unexpected visual drift.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip1.node`
Purpose: nested `clip` inside `rounded-clip` sanity.  
Key config: large rounded clip; inner rectangular clip exposes teal strip.  
Deps/integration: clip stack intersection (rect + rounded).  
Risks/study: mask composition order.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip1.png`
Purpose: baseline for rounded+rect clip nesting case 1.  
Risks/study: shape intersection correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip2.node`
Purpose: second nested clip case with corner-sensitive rounded geometry + black guide pixels.  
Key config: rounded clip with one strong corner radius; inner clip extending outside.  
Deps/integration: rounded corner mask + rect clip intersection.  
Risks/study: corner clipping inaccuracies.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip2.png`
Purpose: expected output for case 2 with corner markers.  
Risks/study: markers expose leakage near curved edge.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip3.node`
Purpose: forces offscreen rounded clipping with non-single-rounded-rect region.  
Key config: rounded clip + inner clip + black markers for clipped area.  
Deps/integration: offscreen clip mask generation path.  
Risks/study: broken mask when clip cannot be simplified.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-rounded-clip3.png`
Purpose: baseline for offscreen rounded-clip nesting case.  
Risks/study: validates offscreen mask correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-smaller-rounded-clip.node`
Purpose: verifies no overdraw when inner rect clip is larger than outer rounded clip.  
Key config: border background + rounded clip then larger rect clip with blue fill.  
Deps/integration: clip precedence and overdraw culling.  
Risks/study: pixels escaping rounded boundary.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-in-smaller-rounded-clip.png`
Purpose: expected output for larger-inner-clip case.  
Risks/study: corner red covers highlight leaked rendering.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-intersection-background.node`
Purpose: complex clip intersection with background, clear composite, and corner markers.  
Key config: red base, rounded+rect clip, blue interior, `composite clear`, border + black anchors.  
Deps/integration: nested clip intersection + composite clear handling.  
Risks/study: incorrect clear extent inside intersected clips.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-intersection-background.png`
Purpose: baseline for intersection-with-background behavior.  
Risks/study: corner anchors detect intersection drift.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-intersection-fail-opacity.node`
Purpose: regression for clip intersection under outer opacity and shadow.  
Key config: green base, `opacity 0.2`, rounded+rect clip, dual shadow offsets on red blocks.  
Deps/integration: clip-mask intersection with translucent offscreen.  
Risks/study: wrong blending/mask intersection in opacity path.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-intersection-fail-opacity.png`
Purpose: expected output for opacity+clip+shadow regression case.  
Risks/study: guards against prior fail path.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-clip.node`
Purpose: tests `fill` clip-mask generation with reused child gradient node.  
Key config: two `fill` paths using shared `"node1"` gradient.  
Deps/integration: path masking + node reuse.  
Risks/study: mask reuse and clip extents.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-clip.png`
Purpose: baseline for path clip-mask reuse test.  
Risks/study: detects wrong mask transform/reuse.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-opacity-tracking.node`
Purpose: verifies opacity propagation through clip-mask + stroke/fill stack.  
Key config: `stroke` over `opacity(0.6)` + inner `fill` with overlapping colors.  
Deps/integration: opacity tracking across mask generation.  
Risks/study: alpha applied twice or dropped.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-opacity-tracking.png`
Purpose: expected output for opacity tracking with clip mask.  
Risks/study: catches alpha bookkeeping bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-restore-failure.node`
Purpose: regression for clip-mask restore after rounded-clip branch.  
Key config: clipped container with rounded gradient child and later blue rect; final black overlay.  
Deps/integration: clip-mask push/pop restoration.  
Risks/study: stale mask clipping later nodes.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-restore-failure.png`
Purpose: baseline for clip-mask restore behavior.  
Risks/study: validates state cleanup.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-rotations.node`
Purpose: stress rotated clip masks and clear composites inside rounded clip.  
Key config: multiple rotations (`60`, `120`) + `composite clear` + complex even-odd fill border path.  
Deps/integration: rotated mask rasterization + operator clear.  
Risks/study: mask orientation and clear region drift.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-rotations.png`
Purpose: expected output for rotated clip-mask stress test.  
Risks/study: highlights rotational symmetry errors.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-with-clip-mask.node`
Purpose: nested clip-mask scenario (rounded clip + clip + rotate + color).  
Key config: black base, rotated clipping chain, red content quadrant.  
Deps/integration: multiple mask layers composition.  
Risks/study: mask intersection order bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-with-clip-mask.png`
Purpose: baseline for mask-with-mask nesting.  
Risks/study: ensures combined mask output correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-with-contained-clip.node`
Purpose: contained clip inside transformed rounded clip with gradient.  
Key config: translate+scale+rotate, rounded clip at `0 36 50 50`, gradient child rotated `315`.  
Deps/integration: contained clip optimization under transform.  
Risks/study: incorrect containment under nontrivial matrix.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-with-contained-clip.png`
Purpose: expected output for contained-clip-with-mask case.  
Risks/study: catches transform-space containment bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-wrap-mode.node`
Purpose: tests clip mask wrap mode with nested clip + rounded-clip border.  
Key config: outer clip `2.5..45`, inner rounded clip radius 20, white border width 2.  
Deps/integration: mask texture wrap/edge handling.  
Risks/study: seams at mask edges.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-mask-wrap-mode.png`
Purpose: baseline for wrap-mode correctness.  
Risks/study: verifies no edge artifacts.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-nested1.node`
Purpose: deep nested rounded-clip stack under scale with debug marker area.  
Key config: `scale(8)`, outer rounded clip + inner rounded clip (radius 0), teal fill + black markers.  
Deps/integration: nested clipping simplification and raster accuracy.  
Risks/study: clipped-out region leakage.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-nested1.png`
Purpose: expected output for nested clip stress case.  
Risks/study: marker bands catch small leaks.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-translate-offscreen.node`
Purpose: clip + translated offscreen opacity content.  
Key config: black base, clip `10..40`, translated (`10,10`) red square with opacity 0.8 and huge bounds.  
Deps/integration: clip in offscreen/opacity path.  
Risks/study: clip transform propagation errors.

### `sources/desktop/gtk/testsuite/gsk/compare/clip-translate-offscreen.png`
Purpose: baseline for translated offscreen clip case.  
Risks/study: verifies clipping survives offscreen pass.

### `sources/desktop/gtk/testsuite/gsk/compare/clipped-repeat.node`
Purpose: repeat pattern clipped by rounded clip and scaled/translated; corner covers to verify mask.  
Key config: checker repeat in `159x34`, rounded clip radius 6, scale 4, red corner covers.  
Deps/integration: repeat tiling + rounded clip + large scale.  
Risks/study: tile phase, corner clipping artifacts.

### `sources/desktop/gtk/testsuite/gsk/compare/clipped-repeat.png`
Purpose: expected output for clipped repeat pattern.  
Risks/study: catches tiling origin or clip corner regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/clipped_rounded_clip.node`
Purpose: clip applied to rounded-clip result with marker pixels.  
Key config: white bg, rounded red area clipped to rect, black blocks indicate clipped-out region.  
Deps/integration: ordering of rect clip vs rounded clip.  
Risks/study: wrong intersection boundary.

### `sources/desktop/gtk/testsuite/gsk/compare/clipped_rounded_clip.png`
Purpose: baseline for clipped rounded-clip behavior.  
Risks/study: marker pattern reveals edge drift.

### `sources/desktop/gtk/testsuite/gsk/compare/color-blur0.node`
Purpose: validates `blur:0` is visual no-op.  
Key config: red `100x100` blurred with radius 0.  
Deps/integration: blur node short-circuit behavior.  
Risks/study: accidental filtering when radius is zero.

### `sources/desktop/gtk/testsuite/gsk/compare/color-blur0.png`
Purpose: expected pure red output for zero-blur case.  
Risks/study: confirms no-op semantics.

### `sources/desktop/gtk/testsuite/gsk/compare/color-dodge-nan.node`
Purpose: regression for `color-dodge` NaN edge case.  
Key config: black bottom, near-1 red top (`0.9999`) over same bounds.  
Deps/integration: blend math robustness.  
Risks/study: division-by-zero/NaN handling.

### `sources/desktop/gtk/testsuite/gsk/compare/color-dodge-nan.png`
Purpose: baseline output for NaN-guarded dodge blend.  
Risks/study: catches undefined numeric paths.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-identity.node`
Purpose: identity color-matrix should preserve premultiplied RGBA.  
Key config: `matrix:none`, zero offset, child rgba red alpha 0.4.  
Deps/integration: color-matrix pass-through path.  
Risks/study: unnecessary conversion altering alpha/color.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-identity.png`
Purpose: expected unchanged output for identity matrix.  
Risks/study: detects hidden color transform.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-merge.node`
Purpose: tests merge/combination of stacked color-matrix nodes.  
Key config: two matrices swap channels and offsets around red input.  
Deps/integration: matrix composition optimization.  
Risks/study: wrong multiplication order or offset composition.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-merge.png`
Purpose: baseline for merged color-matrix result.  
Risks/study: validates optimizer equivalence.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-parsing.node`
Purpose: parser/precision test for `matrix3d` and offsets.  
Key config: scaling by 255 and offset -127 on color `#80007f`.  
Deps/integration: CSS parser + color-matrix numeric path.  
Risks/study: parse rounding and integer/float conversion.

### `sources/desktop/gtk/testsuite/gsk/compare/color-matrix-parsing.png`
Purpose: expected output for matrix parsing test.  
Risks/study: catches parser regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/color-states.node`
Purpose: validates color equivalence across different color-state declarations including custom CICP profile.  
Key config: `@cicp "mycolors"` and four quadrants: srgb, srgb-linear, rec2100-pq, custom profile.  
Deps/integration: color-management pipeline and profile registration.  
Risks/study: mismatched color transforms.

### `sources/desktop/gtk/testsuite/gsk/compare/color-states.png`
Purpose: baseline for color-state equivalence test.  
Risks/study: should appear uniform; deviations indicate conversion bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/component-transfer-levels.node`
Purpose: tests `levels(4)` quantization on grayscale bars.  
Key config: five input steps (0, .2, .4, .8, 1) with RGB levels transfer.  
Deps/integration: component-transfer LUT path.  
Risks/study: wrong quantization thresholds.

### `sources/desktop/gtk/testsuite/gsk/compare/component-transfer-levels.png`
Purpose: expected quantized grayscale output.  
Risks/study: verifies discrete level mapping.

### `sources/desktop/gtk/testsuite/gsk/compare/component-transfer-linear.node`
Purpose: tests linear transfer `0.5*x + 0.25` on gradient.  
Key config: horizontal black→white gradient, same linear transform on all channels.  
Deps/integration: linear component transfer evaluation.  
Risks/study: slope/intercept application errors.

### `sources/desktop/gtk/testsuite/gsk/compare/component-transfer-linear.png`
Purpose: baseline for linear component transfer.  
Risks/study: catches channel-wise transform mistakes.

### `sources/desktop/gtk/testsuite/gsk/compare/component-transfer.node`
Purpose: default component-transfer passthrough over black→white gradient.  
Key config: no explicit transfer functions.  
Deps/integration: default identity behavior.  
Risks/study: unintended default nonlinearity.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-clipped-source.node`
Purpose: exhaustive composite operator tests where source is clipped out but mask remains.  
Key config: many panels (`source`, `dest`, `source-over-dest`, etc.) with clip at top strip and shifted source.  
Deps/integration: operator implementation + clipping interaction.  
Risks/study: operator semantics under empty source region.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-clipped-source.png`
Purpose: golden atlas for clipped-source operator behavior.  
Risks/study: quickly exposes per-operator regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-everything.node`
Purpose: exhaustive composite operator matrix across multiple mask alpha levels (`FFF`, `FFFA`, `FFF5`).  
Key config: 3 large grids with all operators and border overlays for visual inspection.  
Deps/integration: full compositing engine correctness.  
Risks/study: alpha math, operator-specific edge cases, batching side effects.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-everything.png`
Purpose: comprehensive golden image for all composite operators.  
Risks/study: high-value regression detector for compositing pipeline.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-rotated-mask.node`
Purpose: tests clear-composite with rotated mask and repeated rotated marker cluster.  
Key config: green background, rotated clear square, reused black marker container at 0/90/180/270.  
Deps/integration: composite clear under transform + node reuse.  
Risks/study: mask transform correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-rotated-mask.png`
Purpose: baseline for rotated mask composite behavior.  
Risks/study: catches orientation/transform errors.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-source-all-opaque-with-complex-mask.node`
Purpose: `operator: source` with fully opaque child and complex path mask.  
Key config: red background + white source masked by cross-like fill path.  
Deps/integration: source operator with vector mask rasterization.  
Risks/study: mask fill-rule/path tessellation issues.

### `sources/desktop/gtk/testsuite/gsk/compare/composite-source-all-opaque-with-complex-mask.png`
Purpose: expected output for opaque-source complex-mask case.  
Risks/study: verifies mask shape and source replacement semantics.

### `sources/desktop/gtk/testsuite/gsk/compare/conic-gradient-premultiplied-nocairo.node`
Purpose: checks premultiplied blending in conic gradients with transparent cyan stops.  
Key config: two conic gradients with staggered transparent stops; amplified by color-matrix.  
Deps/integration: conic interpolation in premultiplied space.  
Risks/study: halos from straight-alpha interpolation.

### `sources/desktop/gtk/testsuite/gsk/compare/conic-gradient-premultiplied-nocairo.png`
Purpose: baseline for premultiplied conic gradient behavior.  
Risks/study: catches interpolation artifacts.

### `sources/desktop/gtk/testsuite/gsk/compare/conic-gradient-with-64-colorstops.node`
Purpose: stress parser/renderer with many conic stops (64-style dense sequence).  
Key config: repeated red stops at 1/32 increments; slight color-matrix gain.  
Deps/integration: stop table handling and conic sampling stability.  
Risks/study: stop dedup/precision/performance issues.

### `sources/desktop/gtk/testsuite/gsk/compare/conic-gradient-with-64-colorstops.png`
Purpose: expected output for dense conic stop list.  
Risks/study: identifies stop interpolation regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/container-single-child-offscreen-for-opacity.node`
Purpose: ensures container with effectively one child chain still uses correct offscreen for opacity.  
Key config: outer opacity 0.6 over nested container of two overlapping colors.  
Deps/integration: render-node flattening and opacity offscreen heuristics.  
Risks/study: incorrect optimization skipping needed offscreen.

### `sources/desktop/gtk/testsuite/gsk/compare/container-single-child-offscreen-for-opacity.png`
Purpose: baseline for opacity with nested container.  
Risks/study: validates composited overlap tint.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-paste-transformed.node`
Purpose: tests `copy`/`paste` under parent translate transform.  
Key config: translate(50,50) wrapping paste bounds `50x50`.  
Deps/integration: copy buffer coordinate space correctness.  
Risks/study: paste bounds misaligned after transform.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-paste-transformed.png`
Purpose: baseline for transformed copy/paste behavior.  
Risks/study: detects coordinate-space regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-paste.node`
Purpose: minimal copy/paste behavior sanity check.  
Key config: `copy { paste { bounds 0 0 50 50 } }`.  
Deps/integration: copy node default semantics.  
Risks/study: empty/undefined copy buffer handling.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-paste.png`
Purpose: expected output for minimal copy/paste.  
Risks/study: baseline for copy path stability.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-transform-order.node`
Purpose: verifies transform order around copy/paste using color grid background.  
Key config: 4x4 color tiles + nested `scale(2)` then `translate(20,20)` around copy/paste region.  
Deps/integration: copy sampling region in transformed coordinates.  
Risks/study: order inversion between translation and scaling.

### `sources/desktop/gtk/testsuite/gsk/compare/copy-transform-order.png`
Purpose: baseline for transform-order copy test.  
Risks/study: catches matrix-order bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-clipped-with-huge-children.node`
Purpose: cross-fade with huge children inside tight clip.  
Key config: clip `100x100`, `progress 0.333333`, start/end with ±16384 extents.  
Deps/integration: cross-fade offscreen bounds limiting.  
Risks/study: overflow and wasted allocations.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-clipped-with-huge-children.png`
Purpose: baseline for huge-child clipped cross-fade.  
Risks/study: verifies clip-constrained blending.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-in-opacity.node`
Purpose: tests cross-fade child invisibility with outer opacity.  
Key config: white bg; `opacity 0.4` over cross-fade with `progress 1.0` (start should be fully invisible).  
Deps/integration: cross-fade + opacity composition.  
Risks/study: residual contribution from hidden start child.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-in-opacity.png`
Purpose: expected result for opacity-wrapped cross-fade end state.  
Risks/study: catches hidden-child leakage.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-in-rotate.node`
Purpose: cross-fade under rotation with `progress 0` (only start visible).  
Key config: rotate(90), start/end side-by-side strips.  
Deps/integration: transform + cross-fade ordering.  
Risks/study: wrong child selection or rotated bounds mismatch.

### `sources/desktop/gtk/testsuite/gsk/compare/cross-fade-in-rotate.png`
Purpose: baseline for rotated cross-fade case.  
Risks/study: confirms start-only output.

### `sources/desktop/gtk/testsuite/gsk/compare/crossfade-clip-both-children.node`
Purpose: ensures cross-fade clips both start and end correctly.  
Key config: black bg, clip `50..100`, start at left, end at right, `progress 0.6`.  
Deps/integration: clip applied to blended result/inputs correctly.  
Risks/study: clipping only one branch.

### `sources/desktop/gtk/testsuite/gsk/compare/crossfade-clip-both-children.png`
Purpose: expected output for dual-child clip in cross-fade.  
Risks/study: detects asymmetric clipping bug.

### `sources/desktop/gtk/testsuite/gsk/compare/css-background.node`
Purpose: CSS-like rounded background+border clipped by viewport; with debug markers.  
Key config: global scale(16), clip `30x30`, rounded red fill + yellow border, black marker pixels in clipped zone.  
Deps/integration: rounded-clip, border, scaling, clipping composition.  
Risks/study: CSS-style corner clipping precision.

### `sources/desktop/gtk/testsuite/gsk/compare/css-background.png`
Purpose: baseline for CSS background emulation test.  
Risks/study: marker pixels reveal subtle clip/border mismatches.

### `sources/desktop/gtk/testsuite/gsk/compare/dihedral-f.node`
Purpose: tests dihedral transform group using an “F” shape across rotations/reflections.  
Key config: base node plus transforms (rotate 90/180/270, mirror + rotations).  
Deps/integration: matrix composition and reflection handling.  
Risks/study: handedness/sign errors in transform stack.

### `sources/desktop/gtk/testsuite/gsk/compare/dihedral-f.png`
Purpose: expected atlas for dihedral F transforms.  
Risks/study: fast visual check of symmetry correctness.

### `sources/desktop/gtk/testsuite/gsk/compare/dihedral.node`
Purpose: dihedral transform color quadrants sanity test.  
Key config: eight transforms (rotations + mirrored scales) over colored squares.  
Deps/integration: transform correctness for rotation+scale combinations.  
Risks/study: axis inversion/origin mistakes.

### `sources/desktop/gtk/testsuite/gsk/compare/dihedral.png`
Purpose: baseline for dihedral color transform set.  
Risks/study: checks sign/order matrix errors.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-blend.node`
Purpose: empty-node robustness test (`blend {}`).  
Key config: no children/mode specified.  
Deps/integration: parser defaults and renderer null handling.  
Risks/study: crash/null deref on empty blend.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-blend.png`
Purpose: expected empty-render baseline.  
Risks/study: ensures stable no-op output.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-blur.node`
Purpose: empty blur robustness + added black frame to avoid unspecified blur algorithm checking.  
Key config: `blur {}` plus black cover bars.  
Deps/integration: empty blur node handling.  
Risks/study: crashes and undefined kernel differences ignored by design.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-blur.png`
Purpose: baseline for empty blur case with frame markers.  
Risks/study: only structure/size, not blur kernel specifics.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-border.node`
Purpose: empty border robustness.  
Deps/integration: default border node construction.  
Risks/study: null/default field handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-border.png`
Purpose: expected no-op output for empty border.  
Risks/study: crash guard.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-cairo.node`
Purpose: empty cairo node robustness.  
Deps/integration: cairo backend init with absent script/pixels.  
Risks/study: null script execution path.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-cairo.png`
Purpose: baseline for empty cairo node.  
Risks/study: ensures deterministic no-op.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-clip.node`
Purpose: empty clip node robustness.  
Deps/integration: clip defaults.  
Risks/study: invalid empty-region handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-clip.png`
Purpose: expected no-op baseline for empty clip.  
Risks/study: null clip state safety.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-color-matrix.node`
Purpose: empty color-matrix robustness.  
Deps/integration: default matrix identity path.  
Risks/study: uninitialized matrix/offset.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-color-matrix.png`
Purpose: baseline for empty color-matrix.  
Risks/study: no-op stability.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-color.node`
Purpose: empty color node robustness.  
Deps/integration: default color/bounds semantics.  
Risks/study: undefined defaults handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-color.png`
Purpose: expected output for empty color node.  
Risks/study: parser/renderer no-op consistency.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-container.node`
Purpose: empty container handling; adds transparent `1x1` to avoid zero-size texture nulls.  
Deps/integration: container child list + empty bounds path.  
Risks/study: zero-size/null texture crash prevention.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-container.png`
Purpose: baseline tiny output for empty container test.  
Risks/study: confirms zero-area-safe behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-copy.node`
Purpose: empty copy robustness.  
Deps/integration: copy buffer creation without child.  
Risks/study: uninitialized offscreen state.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-copy.png`
Purpose: baseline for empty copy node.  
Risks/study: no-op crash guard.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-cross-fade.node`
Purpose: empty cross-fade robustness (with note about 127/128 rounding ambiguity).  
Key config: empty cross-fade + black color for size anchoring.  
Deps/integration: default progress/children handling.  
Risks/study: undefined rounding; test mainly for geometry.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-cross-fade.png`
Purpose: expected output for empty cross-fade structural case.  
Risks/study: tolerance around half-alpha rounding implied.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-debug.node`
Purpose: empty debug node robustness.  
Deps/integration: debug wrapper no child path.  
Risks/study: ensures debug metadata doesn’t require content.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-debug.png`
Purpose: baseline for empty debug node.  
Risks/study: no-op determinism.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-glshader.node`
Purpose: empty `glshader` node robustness.  
Deps/integration: shader node defaults without sources/uniforms.  
Risks/study: shader compile/setup null handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-glshader.png`
Purpose: baseline for empty glshader.  
Risks/study: no crash/no-op output.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-inset-shadow.node`
Purpose: empty inset-shadow robustness.  
Deps/integration: shadow node defaults.  
Risks/study: no-op handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-inset-shadow.png`
Purpose: expected baseline for empty inset shadow.  
Risks/study: prevents regressions in default shadow path.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-linear-gradient.node`
Purpose: tests gradient behavior with repeated stop positions and unspecified bounds defaults.  
Key config: hard-stop pairs at 0.2/0.4/0.6/0.8.  
Deps/integration: stop sorting and duplicate-position handling.  
Risks/study: discontinuity handling differences.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-linear-gradient.png`
Purpose: baseline for edge-case linear gradient stops.  
Risks/study: detects stop interpolation order bugs.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-mask.node`
Purpose: empty mask robustness.  
Deps/integration: default mask node with missing child/mask.  
Risks/study: null path handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-mask.png`
Purpose: baseline for empty mask node.  
Risks/study: no-op stability.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-opacity.node`
Purpose: empty opacity robustness (same rounding caveat as empty cross-fade).  
Key config: empty opacity plus black color.  
Deps/integration: opacity default child handling.  
Risks/study: undefined half-alpha rounding; geometry-focused.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-opacity.png`
Purpose: expected output for empty opacity structure test.  
Risks/study: no-op + size guard.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-outset-shadow.node`
Purpose: empty outset-shadow robustness.  
Deps/integration: default shadow setup without params.  
Risks/study: null/default handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-outset-shadow.png`
Purpose: baseline for empty outset shadow case.  
Risks/study: crash/no-op regression check.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-paste.node`
Purpose: empty paste robustness.  
Deps/integration: paste with no prior copy buffer.  
Risks/study: undefined source handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-paste.png`
Purpose: baseline for empty paste behavior.  
Risks/study: ensures stable empty result.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-repeat.node`
Purpose: empty repeat robustness.  
Deps/integration: tiling node with missing child/bounds.  
Risks/study: null tiling loop behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-repeat.png`
Purpose: baseline for empty repeat node.  
Risks/study: no-op deterministic output.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-rounded-clip.node`
Purpose: empty rounded-clip robustness.  
Deps/integration: rounded clip defaults without child/rect.  
Risks/study: mask creation on invalid clip geometry.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-rounded-clip.png`
Purpose: baseline for empty rounded-clip.  
Risks/study: no-op/parse stability.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-shadow.node`
Purpose: empty generic shadow robustness.  
Deps/integration: shadow node defaults.  
Risks/study: null shadow list handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-shadow.png`
Purpose: baseline for empty shadow node.  
Risks/study: no crash path.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-text.node`
Purpose: empty text node robustness.  
Deps/integration: text pipeline with missing font/glyphs.  
Risks/study: shaping engine should gracefully no-op.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-text.png`
Purpose: baseline for empty text behavior.  
Risks/study: parser/render no-op consistency.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-texture.node`
Purpose: empty texture robustness; black bars hide bilinear implementation differences.  
Key config: `texture {}` + black cover stripes.  
Deps/integration: texture defaults and sampling fallback.  
Risks/study: uninitialized texture state.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-texture.png`
Purpose: baseline for empty texture test with covers.  
Risks/study: structure-focused, not filter-specific.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-transform.node`
Purpose: empty transform node robustness.  
Deps/integration: identity transform defaults.  
Risks/study: null child handling.

### `sources/desktop/gtk/testsuite/gsk/compare/empty-transform.png`
Purpose: baseline for empty transform.  
Risks/study: no-op stability.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-clipped.node`
Purpose: verifies huge fill path clipped to small region.  
Key config: clip `50x50`; fill path spans `32768` extents with blue child.  
Deps/integration: path raster bounds clipping.  
Risks/study: overflow/performance in tessellation.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-clipped.png`
Purpose: baseline for clipped huge fill path.  
Risks/study: catches clip/tessellation overflow issues.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-fractional-translate-gradient.node`
Purpose: tests fractional translation of winding fill over hard-stop gradient ring.  
Key config: translate y `2.6`; outer/inner rectangles in path; gradient split at 0.5.  
Deps/integration: subpixel raster + gradient sampling under transform.  
Risks/study: antialias and stop alignment artifacts.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-fractional-translate-gradient.png`
Purpose: expected output for fractional translated gradient fill.  
Risks/study: sensitive to subpixel coverage.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-fractional-translate.node`
Purpose: similar fractional translate test but solid green fill.  
Key config: translate y `2.5`; donut-like winding path.  
Deps/integration: fill rasterization at half-pixel offsets.  
Risks/study: coverage rounding differences.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-fractional-translate.png`
Purpose: baseline for solid fractional translated fill.  
Risks/study: detects AA/coverage regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-huge-path.node`
Purpose: huge polygon fill stress + clipped counterpart comparison.  
Key config: giant star-like coordinates around ±25000; red fill then clipped blue fill.  
Deps/integration: path tessellation precision and clip culling.  
Risks/study: numeric stability for large coordinates.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-huge-path.png`
Purpose: expected output for huge path stress case.  
Risks/study: catches tessellator overflow/precision issues.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-node-without-path.node`
Purpose: edge case where fill path is degenerate (`M 10 10`).  
Key config: 1x1 black pixel plus empty-area fill.  
Deps/integration: fill-node handling for non-area paths.  
Risks/study: should produce no extra draw/crash.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-node-without-path.png`
Purpose: baseline for degenerate path behavior.  
Risks/study: ensures no unexpected geometry.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-opacity.node`
Purpose: opacity interaction between parent fill and child opacity.  
Key config: outer `opacity` node wrapping fill; inner child opacity 0.4; winding frame path.  
Deps/integration: nested alpha multiplication with path mask.  
Risks/study: alpha compounded incorrectly.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-opacity.png`
Purpose: expected translucent frame output.  
Risks/study: validates opacity propagation.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scale-alignment-nocairo.node`
Purpose: precision test for tiny translated/scaled fill alignment (`1/1024` translation).  
Key config: `scale(16) translate(0.0009765625)`; central 0.5x0.5 square path.  
Deps/integration: float transform precision and snap behavior.  
Risks/study: rounding drift in high-precision transforms.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scale-alignment-nocairo.png`
Purpose: baseline for tiny-offset scale alignment.  
Risks/study: catches precision regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scale-up-with-bad-clip.node`
Purpose: regression for scaled fill with challenging clip region.  
Key config: clip `-9 1 16 8`, then scale(80) tiny square fill.  
Deps/integration: clip expansion/contraction under large scale.  
Risks/study: wrong clip mapping with large factors.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scale-up-with-bad-clip.png`
Purpose: expected output for scale-up bad-clip case.  
Risks/study: ensures clip transform is correct.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scaled-up.node`
Purpose: baseline large scale fill without clip complications.  
Key config: scale(80) tiny square path.  
Deps/integration: transform + fill rasterization.  
Risks/study: reference for bad-clip comparison.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-scaled-up.png`
Purpose: golden render for scaled-up fill baseline.  
Risks/study: detects scaling fill regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-offsets-horizontal-nocairo.node`
Purpose: deep nested horizontal subpixel translation sweep for fill coverage profiling.  
Key config: translation chain halving (`0.5` down to `0.00390625`), many 1px-high fills with fractional widths.  
Deps/integration: cumulative transform precision + fill AA.  
Risks/study: drift/quantization across repeated subpixel offsets.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-offsets-horizontal-nocairo.png`
Purpose: baseline heatmap-style output for horizontal subpixel sweep.  
Risks/study: catches precision/AA regressions in incremental transforms.

### `sources/desktop/gtk/testsuite/gsk/compare/fill-subpixel-offsets-vertical-nocairo.node`
Purpose: vertical counterpart of subpixel offset sweep.  
Key config: nested y-translations with halving offsets; many 1px-wide vertical fills across fractional heights.  
Deps/integration: vertical AA precision and transform accumulation.  
Risks/study: anisotropic raster differences between horizontal/vertical paths.  
Study notes: compare against horizontal test to isolate axis-specific coverage behavior.

