# Research: sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-huge-nocairo.node

Source group: `group-010749-4043fd749b3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/testsuite/gsk/compare/o-no.png`
Purpose: standalone golden raster for a GSK compare case; config: PNG RGBA image (`0xE4 x 0xE4`); dependencies: PNG decode + test pixel comparator; integration: expected-output asset consumed by compare harness; risks/study: binary-only content is hard to diff semantically, and metadata/compression rewrites can create noisy test churn.

## `sources/desktop/gtk/testsuite/gsk/compare/occlusion-wrong-rect-contains.node`
Purpose: regression for occlusion math with `cross-fade` child bounds that shift (`start` at y+10, `end` at x+10); key symbols: `cross-fade`, `progress: 0.4`, overlapping `color` nodes; dependencies: GSK node parser and occlusion culling logic; integration: verifies `rect contains` behavior in renderer optimization; risks/study: subtle off-by-one/containment errors can wrongly cull visible pixels.

## `sources/desktop/gtk/testsuite/gsk/compare/occlusion-wrong-rect-contains.png`
Purpose: golden output for the occlusion-contains regression; config: small RGBA PNG (`40x40`); dependencies: PNG decode + compare harness; integration: oracle for `occlusion-wrong-rect-contains.node`; risks/study: tiny images are sensitive to one-pixel regressions.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-forced-downscale-all-clipped.node`
Purpose: tests forced offscreen/downscale path when final visible area is entirely clip-limited; key config: outer `clip` + nested `transform rotate(45)` twice + `shadow` over 1px red line; dependencies: offscreen allocation, transform bounds propagation, clip intersection; integration: catches over-allocation or stale draw when everything should collapse to clipped region; risks/study: rotated bounds inflation bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-forced-downscale-all-clipped.png`
Purpose: golden for fully clipped forced-downscale case; config: indexed PNG (`26x116`); dependencies: image comparator; integration: expected output for prior node; risks/study: palette/alpha encoding differences can mask semantic rendering issues if compare tool is not strict.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-forced-downscale.node`
Purpose: baseline of forced downscale without outer clipping; key config: white background strip + double 45° rotation + `shadow` on thin red primitive; dependencies: transform stack, shadow offscreen path; integration: paired with clipped variant to isolate clip-only effects; risks/study: precision loss in chained transforms.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-forced-downscale.png`
Purpose: golden for forced-downscale baseline; config: RGBA PNG (`102x120`); dependencies: compare pipeline; integration: baseline oracle for previous node; risks/study: compressed visuals hide exact edge logic, so rely on pixel diff.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-fractional-translate.node`
Purpose: validates fractional translation in offscreen composition; key config: `scale(2) translate(0.75,0.25)` and nested `translate(0.25,0.75)` under `color-matrix`; dependencies: subpixel transform math, offscreen sampling, matrix application; integration: catches fractional rounding drift; risks/study: backend-dependent snapping differences.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-fractional-translate.png`
Purpose: golden for fractional offscreen translation case; config: indexed PNG (`14x14`); dependencies: raster compare; integration: expected artifact map for subpixel path; risks/study: 1px differences indicate rounding changes.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-pixel-alignment-nocairo.node`
Purpose: verifies offscreen pixel-grid alignment with non-integer clip and checkerboard repeat pattern; key config: non-aligned `clip: 3.333333 3.4...`, forced offscreen via `shadow`, 1x1 repeated pattern; dependencies: offscreen origin quantization and repeat sampling; integration: non-Cairo backend regression test; risks/study: anti-alias leakage and half-pixel anchoring mistakes.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-pixel-alignment-nocairo.png`
Purpose: golden for non-Cairo pixel alignment test; config: indexed PNG (`50x50`); dependencies: strict diff; integration: detects blur/softening from misalignment; risks/study: palette compression can obscure intent, keep node comments as primary documentation.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-pixel-alignment2.node`
Purpose: second alignment regression under fractional scale (`1.5`) and opacity-induced offscreen; key config: overlapping children where one rect aligns and one doesn’t; dependencies: offscreen extents growth + pixel-aligned origin selection; integration: validates that aligned edges remain crisp after offscreen; risks/study: wrong extent rounding blurs boundaries.

## `sources/desktop/gtk/testsuite/gsk/compare/offscreen-pixel-alignment2.png`
Purpose: golden for second alignment test; config: indexed PNG (`15x15`); dependencies: compare harness; integration: oracle for crisp-vs-blurry boundary behavior; risks/study: very small golden means any filtering change is obvious.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-blocks-clear.node`
Purpose: ensures `opacity` wrapper does not bypass `composite operator: clear`; key config: blue background then opacity(1) over clear-masked red node; dependencies: blend/composite ordering; integration: validates Porter-Duff clear semantics through opacity node; risks/study: optimization passes may incorrectly short-circuit clear.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-blocks-clear.png`
Purpose: golden for opacity+clear semantics; config: indexed PNG (`50x50`); dependencies: pixel compare; integration: expected fully-cleared result behavior; risks/study: clear behavior regressions can appear as faint residual alpha.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-colormatrix-combinations.node`
Purpose: matrix/opacity ordering matrix with color and texture in four quadrants; key config: repeated `color-matrix` with `opacity` before/after for both node types; dependencies: color pipeline, texture sampling, premultiplication rules; integration: ensures equivalent results across orderings where expected; risks/study: backend path divergence between solid and texture.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-colormatrix-combinations.png`
Purpose: golden for opacity/colormatrix combination matrix; config: RGBA (`100x100`); dependencies: comparator; integration: cross-check of operation ordering; risks/study: tiny numeric drift in matrix math may cause widespread diff.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-overdraw.node`
Purpose: checks opacity flattening with overlapping children inside transformed container; key config: `opacity:0.6`, translated container with overlapping blue/red rects; dependencies: offscreen flatten and alpha compositing; integration: prevents double-multiplication or incorrect overlap blending; risks/study: precompose vs direct-render discrepancies.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-overdraw.png`
Purpose: golden for opacity overdraw case; config: RGBA (`30x30`); dependencies: image diff; integration: expected blend result at overlap; risks/study: small area magnifies alpha rounding differences.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-overlapping-children.node`
Purpose: basic regression for opacity over overlapping children at larger size; key config: `opacity:0.4` over blue/red overlapping 100x100 blocks; dependencies: alpha compositing and child order; integration: baseline correctness for opacity subtree flattening; risks/study: ordering bugs change overlap color.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity-overlapping-children.png`
Purpose: golden for overlapping-opacity baseline; config: RGBA (`200x200`); dependencies: compare harness; integration: long-standing reference for blend correctness; risks/study: large solid blocks make subtle gamma differences visible.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity_clip.node`
Purpose: tests interaction of `clip`, `opacity`, and `rounded-clip` plus debug sentinels for clipped-out area; key config: opacity 0.4 red rounded shape clipped to 50x50 region, black debug markers; dependencies: clip intersection, rounded geometry rasterization, alpha clipping; integration: verifies clipped-out area stays untouched; risks/study: clip stack ordering errors.

## `sources/desktop/gtk/testsuite/gsk/compare/opacity_clip.png`
Purpose: golden for opacity+clip+rounded-clip interaction; config: RGBA (`70x70`) with embedded metadata; dependencies: comparator; integration: oracle including debug-marker visibility; risks/study: metadata noise should be ignored by tests, only pixels matter.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-huge-nocairo.node`
Purpose: stress test for huge blur radius on cornered `outset-shadow`; key config: `blur:1000`, extreme rounded outline, clipped to tiny window, alpha boosted via matrix; dependencies: large-kernel blur bounds and numeric stability; integration: non-Cairo backend stress for overflow/perf/regression; risks/study: integer overflow, giant temporary allocations.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-huge-nocairo.png`
Purpose: golden for huge-blur shadow stress; config: indexed PNG (`20x20`); dependencies: compare harness; integration: ensures clipped sample stays stable under huge kernel; risks/study: backend optimizations may clamp differently.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-normal.node`
Purpose: normal-scale counterpart for corner blur behavior; key config: `blur:1`, same cornered outline, small clip; dependencies: standard shadow rasterization; integration: control case against huge/tiny blur variants; risks/study: corner radius handling inconsistencies.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-normal.png`
Purpose: golden for normal corner blur; config: RGBA (`25x25`); dependencies: pixel diff; integration: baseline expected corner softness; risks/study: low blur is sensitive to kernel discretization.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-tiny.node`
Purpose: tests near-zero blur (`0.00001`) edge behavior; key config: transparent base + clipped tiny window over shadow; dependencies: blur thresholding path (blur vs no-blur branch); integration: catches wrong branch selection for tiny positive blur; risks/study: float epsilon handling.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur-tiny.png`
Purpose: golden for tiny-blur threshold case; config: indexed PNG (`100x100`); dependencies: compare tool; integration: reference for blur-nearly-zero semantics; risks/study: platform float differences can flip branch.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur.node`
Purpose: mid/large blur variant (`blur:10`) for same corner geometry; key config: clip 15x15 around corner region; dependencies: blur spread and rounded corner expansion; integration: interpolation point between tiny/normal/huge tests; risks/study: kernel radius-to-bounds expansion bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-corner-blur.png`
Purpose: golden for mid-blur corner case; config: RGBA (`15x15`) with metadata; dependencies: comparator; integration: expected result for blur 10; risks/study: tiny image makes any shift obvious.

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-scale-offset.node`
Purpose: validates shadow placement under large scale transform; key config: `transform scale(30)` around red `outset-shadow` with tiny outline; dependencies: transform-space shadow offset/scaling; integration: ensures shadows are transformed consistently; risks/study: incorrect order (shadow in local vs device space).

## `sources/desktop/gtk/testsuite/gsk/compare/outset-shadow-scale-offset.png`
Purpose: golden for scaled shadow offset behavior; config: RGBA (`90x90`); dependencies: compare harness; integration: reference for transform+shadow composition; risks/study: antialias at enlarged edges can vary.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_both.node`
Purpose: checks simultaneous x/y shadow offsets with spread and no blur; key config: `dx:-100`, `dy:100`, `spread:10`; dependencies: offset vector math and outline expansion; integration: one of axis coverage tests (both/x/y); risks/study: sign mistakes in offset handling.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_both.png`
Purpose: golden for combined-axis shadow offset; config: RGBA (`200x200`); dependencies: pixel compare; integration: validates directional offset semantics; risks/study: large flat areas hide subtle one-pixel translation unless strict diff.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_x.node`
Purpose: x-axis-only offset test; key config: `dx:10`, `dy:0`, spread-only shadow; dependencies: horizontal offset path; integration: complements y/both cases for directional correctness; risks/study: coordinate-space inversion bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_x.png`
Purpose: golden for x-offset case; config: RGBA (`120x120`); dependencies: compare harness; integration: directional oracle; risks/study: backend flips or origin changes immediately visible.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_y.node`
Purpose: y-axis-only offset test; key config: `dx:0`, `dy:10`, spread/no blur; dependencies: vertical offset path; integration: axis-isolation counterpart to x case; risks/study: y-axis sign conventions differ by backend.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_offset_y.png`
Purpose: golden for y-offset case; config: RGBA (`120x120`); dependencies: pixel compare; integration: expected vertical displacement; risks/study: coordinate origin misunderstandings.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_rounded_top.node`
Purpose: validates spread on rounded-top outline and clipping holes via debug red markers; key config: `outline ... / 7 7 0 0`, `spread:1`, debug container marks forbidden pixels; dependencies: rounded-corner inset/outset math; integration: catches corner shrink/grow inaccuracies; risks/study: corner miter/arc quantization.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_rounded_top.png`
Purpose: golden for rounded-top shadow with debug checks; config: RGBA (`400x300`) with metadata; dependencies: comparator; integration: verifies both drawn and clipped regions; risks/study: complex image can mask tiny corner errors without focused diff tooling.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_simple.node`
Purpose: baseline simple outset shadow; key config: square outline, black, spread 10, no blur/offset; dependencies: core outset-shadow rasterization; integration: canonical smoke test for shadow primitive; risks/study: acts as reference when advanced variants fail.

## `sources/desktop/gtk/testsuite/gsk/compare/outset_shadow_simple.png`
Purpose: golden for simple outset shadow baseline; config: RGBA (`120x120`); dependencies: compare pipeline; integration: simplest oracle for outset-shadow; risks/study: if this fails, downstream variants are less informative.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-behind-clip.node`
Purpose: verifies `copy/paste` replay behavior when pasted content is scaled and clipped within a container; key config: background blue, clipped container with yellow/red plus `copy->transform(scale .5)->paste`; dependencies: copy stack, depth-less paste semantics, clip interactions; integration: ensures replay happens in correct z/location under clip; risks/study: stale clip state during paste.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-behind-clip.png`
Purpose: golden for copy/paste behind clip test; config: RGBA (`80x80`); dependencies: compare harness; integration: oracle for paste replay + clip; risks/study: replay bugs can appear only in transformed/padded edges.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-no-porter-duff.node`
Purpose: ensures `paste` does not inherit prior Porter-Duff `clear` state from separate composite; key config: first clears via `composite operator: clear`, then separate `copy` with blue + `paste`; dependencies: render-state isolation between subtrees; integration: regression against leakage of blend operator; risks/study: global state contamination.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-no-porter-duff.png`
Purpose: golden for no-operator-leak paste case; config: indexed PNG (`50x50`); dependencies: comparator; integration: confirms paste output unaffected by prior clear; risks/study: false pass possible if both branches clear accidentally.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-occluded.node`
Purpose: tests occlusion with translucent overlay and copy/paste of full-area red; key config: top semi-transparent blue rect + copied red/pasted red; dependencies: occlusion analyzer with alpha <1, paste pass ordering; integration: checks optimizer doesn’t wrongly drop visible content; risks/study: treating translucent as opaque.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-occluded.png`
Purpose: golden for paste occlusion case; config: indexed PNG (`50x50`); dependencies: compare harness; integration: expected blend under translucent occluder; risks/study: palette image but semantically alpha-sensitive.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-with-depth.node`
Purpose: validates `paste depth` selection across nested copy stack; key config: multi-level color layers (yellow/blue/red/green) and pastes with depth 1/2/3/default; dependencies: copy stack indexing semantics; integration: ensures deterministic retrieval of historical copied layers; risks/study: off-by-one depth indexing and default depth behavior.

## `sources/desktop/gtk/testsuite/gsk/compare/paste-with-depth.png`
Purpose: golden for depth-addressed paste behavior; config: RGBA (`50x50`); dependencies: comparator; integration: oracle for depth semantics; risks/study: nested copy logic regressions are hard to debug without this fixture.

## `sources/desktop/gtk/testsuite/gsk/compare/premul-color.node`
Purpose: checks premultiplied alpha handling through `mask`/`opacity`; key config: source is `rgba(255,0,0,0.3)` masked by opaque white; dependencies: premultiplied color math in mask pipeline; integration: guards against double-premul or unpremul mistakes; risks/study: subtle intensity differences.

## `sources/desktop/gtk/testsuite/gsk/compare/premul-color.png`
Purpose: golden for premul-color mask test; config: RGBA (`50x50`); dependencies: pixel compare; integration: expected linear alpha result; risks/study: gamma-space mistakes can mimic premul bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-pad-color.node`
Purpose: tests edge color padding behavior for radial gradients with repeated stop positions and even-odd fill path holes; key config: duplicated stops at 0 and 1 with different colors, complex path; dependencies: gradient stop resolution + fill-rule rasterization; integration: catches edge-color selection ambiguity; risks/study: stop tie-breaking differs across implementations.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-pad-color.png`
Purpose: golden for radial gradient pad-color behavior; config: indexed PNG (`50x50`); dependencies: compare tool; integration: oracle for stop-edge behavior; risks/study: tiny path features can alias differently if sampling changes.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-premultiplied-nocairo.node`
Purpose: non-Cairo test for radial gradient premultiplication under extreme `color-matrix`; key config: matrix scales RGB by 2 and alpha by 100, gradient to transparent cyan; dependencies: gradient interpolation in premul space; integration: prevents straight-alpha interpolation regressions; risks/study: backend precision/overflow in extreme matrix.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-premultiplied-nocairo.png`
Purpose: golden for premultiplied radial gradient case; config: indexed PNG (`50x50`); dependencies: comparator; integration: oracle for non-Cairo gradient math; risks/study: thresholding may hide low-alpha errors.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-with-64-colorstops.node`
Purpose: stress test for many radial color stops (0..1 in 1/32 increments) under slight 1.01 matrix scale; key config: `repeating-radial-gradient` with dense red stops; dependencies: stop-table handling/performance and precision; integration: ensures large stop lists parse/render correctly; risks/study: stop deduplication or precision collapse.

## `sources/desktop/gtk/testsuite/gsk/compare/radial-gradient-with-64-colorstops.png`
Purpose: golden for dense-stop radial gradient stress; config: indexed PNG (`100x100`) with metadata; dependencies: compare harness; integration: oracle for parser/render stability with many stops; risks/study: metadata noise, but pixel uniformity is expected.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-child-bounds.node`
Purpose: verifies `repeat` uses explicit `child-bounds` instead of child node bounds; key config: repeating texture with child bounds `1x1` while texture bounds are `-1,-1,3,3`; dependencies: repeat tiling origin/extent logic; integration: catches tile-window misinterpretation; risks/study: mismatch between child intrinsic bounds and tile bounds.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-child-bounds.png`
Purpose: golden for repeat child-bounds override; config: RGBA (`10x10`); dependencies: pixel compare; integration: expected tile pattern; risks/study: single-tile misalignment causes obvious checker drift.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-color.node`
Purpose: repeat of linear-color-space solid (`color(srgb-linear ...)`) tile; key config: bounds 40x40 with 10x10 child bounds; dependencies: repeat node + color-space conversion; integration: ensures repeats preserve color semantics; risks/study: color-space mishandling may appear as tone mismatch.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-color.png`
Purpose: golden for repeated linear-color tile; config: RGBA (`40x40`); dependencies: compare harness; integration: oracle for repeat+color-space path; risks/study: backend may quantize linear colors differently.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-empty-child-bounds.node`
Purpose: tests degenerate `child-bounds` (zero width/height) handling; key config: three repeats with `0x0`, `20x0`, `0x20` over base color; dependencies: repeat guard clauses against division-by-zero/infinite tiling; integration: ensures renderer safely no-ops degenerate tiles; risks/study: hangs/crashes if zero-size not handled.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-empty-child-bounds.png`
Purpose: golden for degenerate repeat bounds test; config: indexed PNG (`100x100`); dependencies: compare tool; integration: expected mostly background with no illegal repeats; risks/study: false positives if implementation clamps zeros differently.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-huge-overdraw.node`
Purpose: stress repeat with enormous `child-bounds` (`32768`) and corner markers; key config: tiny viewport bounds `-5..5` sampling four distant colored corners; dependencies: large-coordinate math, clipping, culling; integration: catches overflow and excessive overdraw calculations; risks/study: 32-bit overflow in bounds arithmetic.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-huge-overdraw.png`
Purpose: golden for huge repeat overdraw stress; config: RGBA (`10x10`); dependencies: comparator; integration: validates sampled corner colors under massive coordinates; risks/study: coordinate wrap bugs show as wrong corner color.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-negative-coords.node`
Purpose: checks repeat behavior when child content starts at positive y while repeat area is smaller and origin at 0; key config: two colored rects at y=5 and y=10; dependencies: repeat tile origin with negative/partial coverage; integration: regression for coordinate normalization; risks/study: improper modulo for negative sampling.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-negative-coords.png`
Purpose: golden for negative-coordinates repeat case; config: RGB PNG (`20x10`); dependencies: compare harness; integration: expected clipped/repeated strips; risks/study: off-by-one row errors.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-no-repeat.node`
Purpose: validates that when repeat bounds select only one half, no unintended tiling occurs; key config: container red+blue halves, repeat bounds on blue half only; dependencies: repeat default mode and bounds intersection; integration: sanity check for non-tiling selection; risks/study: accidental wrap into adjacent content.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-no-repeat.png`
Purpose: golden for no-repeat selection case; config: RGB PNG (`50x50`); dependencies: comparator; integration: confirms single selected region; risks/study: mode default changes could alter behavior.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-node-tiling-horizontal.node`
Purpose: horizontal tiling test with linear gradient split at 0.5; key config: repeat bounds `80x100`, child `50x10`; dependencies: repeat period and gradient sampling; integration: verifies x-axis tiling continuity; risks/study: seam at tile boundary.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-node-tiling-horizontal.png`
Purpose: golden for horizontal repeat tiling; config: indexed PNG (`80x100`); dependencies: compare tool; integration: seam detector for x-tiling; risks/study: nearest/linear differences can blur boundary.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-node-tiling-vertical.node`
Purpose: vertical counterpart of repeat tiling; key config: bounds `100x80`, child `10x50`, split gradient at 0.5; dependencies: y-axis period logic; integration: validates vertical seam behavior; risks/study: axis swap bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-node-tiling-vertical.png`
Purpose: golden for vertical repeat tiling; config: indexed PNG (`100x80`); dependencies: comparator; integration: y-axis seam oracle; risks/study: row rounding differences.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-none-child-bounds.node`
Purpose: checks `repeat: none` with explicit child-bounds differing from child geometry; key config: black background, magenta child, child-bounds `10,10,10,10`; dependencies: repeat mode gating; integration: ensures no tiling even with child-bounds present; risks/study: mode parsing fallback errors.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-none-child-bounds.png`
Purpose: golden for `repeat:none` + child-bounds; config: indexed PNG (`100x100`); dependencies: compare harness; integration: oracle for non-repeated clipped sample; risks/study: inconsistent defaults across backends.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-noninteger-nocairo.node`
Purpose: non-Cairo test repeating a non-integer tile (`0.5x0.5`) to ensure no gaps; key config: pure red repeated over 50x50; dependencies: floating repeat period handling; integration: catches accumulated float error seams; risks/study: precision drift across large tile counts.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-noninteger-nocairo.png`
Purpose: golden for non-integer repeat gap test; config: RGBA (`50x50`); dependencies: pixel compare; integration: should be fully solid if no seams; risks/study: one-pixel transparent lines indicate period rounding bug.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeat.node`
Purpose: exhaustive matrix of `repeat` modes (`none`, `pad`, `repeat`, `reflect`) across many coordinate offsets, including huge coordinates; key config: thousands of repeat blocks with controlled 2x2 color quadrants; dependencies: repeat-mode address mapping, modulo/reflect math, large-coordinate stability; integration: broad conformance/stress suite for repeat semantics; risks/study: very large file is hard to maintain and easy to break with parser/perf regressions.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeat.png`
Purpose: golden oracle for exhaustive repeat-mode matrix; config: indexed PNG (`1065x790`); dependencies: compare harness with large image support; integration: master visual checksum for repeat semantics; risks/study: large binary diff is noisy, but indispensable for broad coverage.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeats-nested.node`
Purpose: stress nested repeats at large extents (2048² and 32000 gradient source); key config: repeat-in-repeat-in-repeat with conic gradient source; dependencies: nested tiling performance, large bounds clipping; integration: catches runaway complexity and coordinate precision loss; risks/study: potential quadratic behavior if culling fails.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeats-nested.png`
Purpose: golden for nested-repeat stress; config: indexed PNG (`2048x2048`); dependencies: large-image diff tooling; integration: validates stable output under heavy nesting; risks/study: huge artifact size affects CI runtime/storage.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeats.node`
Purpose: simple alpha-over-alpha repeated 1x1 composite to verify repeat blending stability; key config: stacked red/green(0.8)/blue(0.666...) at same pixel repeated 200x200; dependencies: blend precision and repeat replication; integration: checks deterministic repeated compositing result; risks/study: precision differences can drift the final flat color.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-repeats.png`
Purpose: golden for repeated multi-alpha blend tile; config: RGBA (`200x200`); dependencies: compare tool; integration: expected uniform color result; risks/study: slight color-channel drift indicates blend-order or precision regression.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-scaling.node`
Purpose: verifies repeat behavior under nontrivial transform matrix (swap/scale/shear-like); key config: matrix `(0,4;-8,0)` and fractional child bounds; dependencies: transformed repeat cell computation; integration: catches transformed tiling origin/period bugs; risks/study: negative scaling and axis swap edge cases.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-scaling.png`
Purpose: golden for transformed repeat scaling case; config: RGBA (`20x20`); dependencies: pixel compare; integration: oracle for matrix-transformed tiling; risks/study: backend matrix decomposition differences.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-texture.node`
Purpose: repeat a tiny 1x2 texture over larger area; key config: inline base64 texture, bounds 25x25; dependencies: texture sampling and repeat wrap; integration: baseline texture-repeat correctness; risks/study: filtering/wrap defaults can change stripe orientation.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-texture.png`
Purpose: golden for repeated tiny texture; config: RGBA (`25x25`); dependencies: comparator; integration: expected repeated stripe pattern; risks/study: nearest vs linear mismatch.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-tiny-nocairo.node`
Purpose: tests ultra-tiny tile (`1/1024`) repeat over 20x20; key config: black backdrop + repeated red microscopic tile; dependencies: repeat period under extreme small values; integration: non-Cairo stress for underflow/precision; risks/study: tile period collapse to zero.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat-tiny-nocairo.png`
Purpose: golden for tiny-repeat precision stress; config: indexed PNG (`20x20`); dependencies: compare harness; integration: ensures no crash and stable color outcome; risks/study: backend may optimize tiny tile away incorrectly.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat.node`
Purpose: canonical repeat example with red/blue quadrant tile from container; key config: child has red at top-left and blue at bottom-right, repeated over 100x100; dependencies: repeat base functionality; integration: smoke test for repeat primitive; risks/study: establishes expected phase/origin.

## `sources/desktop/gtk/testsuite/gsk/compare/repeat.png`
Purpose: golden for canonical repeat test; config: RGBA (`100x100`); dependencies: compare tool; integration: baseline visual for repeat node; risks/study: origin shifts break many downstream assumptions.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-gradient-scaled.node`
Purpose: verifies scaled repeating linear gradient edges remain crisp/periodic; key config: outer `scale(10)` and stops with hard boundary at 0.5; dependencies: gradient repeat math under scale transforms; integration: catches gradient period quantization issues; risks/study: stop coalescing blur at hard edge.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-gradient-scaled.png`
Purpose: golden for scaled repeating gradient; config: RGBA (`50x50`); dependencies: comparator; integration: edge/stripe periodicity oracle; risks/study: interpolation changes show as fuzzy bands.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-linear-gradient-edge-colors.node`
Purpose: tests edge color choice when repeating-linear-gradient has coincident stops at 0.5; key config: two stops with same offset red/green; dependencies: stop tie-break and repeat semantics; integration: ensures deterministic edge color rule; risks/study: undefined tie handling across renderers.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-linear-gradient-edge-colors.png`
Purpose: golden for repeating linear edge-color tie; config: RGBA (`50x50`); dependencies: compare harness; integration: edge-color regression oracle; risks/study: tiny algorithmic changes invert stripe color.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-radial-gradient-edge-colors.node`
Purpose: radial counterpart for coincident-stop edge color under repeat; key config: clip around origin, repeating radial gradient centered at 0 with stop tie at 0.5; dependencies: radial repeat wrap + tie-break; integration: verifies consistency with linear case; risks/study: center singularity handling.

## `sources/desktop/gtk/testsuite/gsk/compare/repeating-radial-gradient-edge-colors.png`
Purpose: golden for repeating radial edge-color tie test; config: RGBA (`50x50`); dependencies: comparator; integration: oracle for radial tie behavior; risks/study: sampling near center can vary with precision.

## `sources/desktop/gtk/testsuite/gsk/compare/reuse-of-texture-nested-in-offscreens.node`
Purpose: validates reusing named offscreen subtree (`node1`) containing shadow+texture across multiple clips; key config: named nodes (`node1/2/3`), repeated clips sampling same subtree; dependencies: resource caching, texture reuse, offscreen replay correctness; integration: catches lifetime/reference bugs in reused offscreen textures; risks/study: stale cache or double-free style renderer issues.

## `sources/desktop/gtk/testsuite/gsk/compare/reuse-of-texture-nested-in-offscreens.png`
Purpose: golden for reused offscreen texture test; config: indexed PNG (`20x20`); dependencies: pixel compare; integration: validates consistent replay across clips; risks/study: cache-key bugs may only affect repeated uses.

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-in-clip-nocairo.node`
Purpose: deep-stack stress for nested clips/transforms ending in large textured `rounded-clip`; key config: many nested `transform/container/clip` levels and giant inline texture; dependencies: clip-stack accumulation, rounded clip mask generation, parser robustness; integration: non-Cairo stress for complex scene graphs; risks/study: stack depth, transform precision, and maintenance complexity.

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-in-clip-nocairo.png`
Purpose: golden for deep nested rounded-clip stress; config: RGBA (`200x51`); dependencies: compare harness; integration: oracle for compounded clip+transform behavior; risks/study: dense setup makes root-cause localization harder when diff fails.

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-intersection-background.node`
Purpose: tests intersection of two rounded clips with `composite clear` masked center; key config: red background, nested rounded clips (`/100 0` and `/0 100`), clear via clipped mask; dependencies: clip intersection + clear compositing; integration: ensures clear applies only in intersected region; risks/study: wrong clip combination (union vs intersection).

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-intersection-background.png`
Purpose: golden for rounded-clip intersection+clear; config: indexed PNG (`100x100`); dependencies: compare tool; integration: oracle for clip boolean semantics; risks/study: minor rasterization differences at arc boundaries.

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-with-huge-bounds.node`
Purpose: stress huge rounded-clip bounds (`32768`) constrained by outer clip; key config: large-radius rounded clip and giant mask/source bounds; dependencies: large-coordinate clipping, mask bounds handling; integration: protects against overflow while clipping to 50x50 viewport; risks/study: 16-bit/32-bit bound truncation.

## `sources/desktop/gtk/testsuite/gsk/compare/rounded-clip-with-huge-bounds.png`
Purpose: golden for huge-bounds rounded-clip stress; config: indexed PNG (`50x50`); dependencies: comparator; integration: expected clipped result; risks/study: if large bounds leak, image becomes obviously wrong.

## `sources/desktop/gtk/testsuite/gsk/compare/scale-textures-negative-ngl.node`
Purpose: checks texture rendering under negative scale combinations (flip X/Y) with opacity; key config: four transformed blocks: `(1,1)`, `(1,-1)`, `(-1,-1)`, `(-1,1)` each textured; dependencies: texture coordinate orientation under negative determinant transforms; integration: NGL backend regression for mirrored sampling; risks/study: upside-down or swapped winding bugs.

## `sources/desktop/gtk/testsuite/gsk/compare/scale-textures-negative-ngl.png`
Purpose: golden for negative-scale texture flips; config: RGBA (`100x100`); dependencies: compare harness; integration: validates all four orientation quadrants; risks/study: backend-specific UV conventions.

## `sources/desktop/gtk/testsuite/gsk/compare/scale-up-down.node`
Purpose: validates clip/rounded behavior under nested scale down then up (`0.5` then `8`) and debug sentinels for clipped-out area; key config: clipped teal shape plus black debug blocks; dependencies: transform composition and clip rasterization in scaled spaces; integration: ensures scale chains preserve clipping topology; risks/study: rounding in inverse transforms.

## `sources/desktop/gtk/testsuite/gsk/compare/scale-up-down.png`
Purpose: golden for scale-up/down clip test; config: RGBA (`200x200`); dependencies: comparator; integration: checks visible boundary and debug markers; risks/study: aliased border shifts by 1px under precision changes.

## `sources/desktop/gtk/testsuite/gsk/compare/scale0-crash.node`
Purpose: crash regression for `transform: scale(0)` containing text under blend; key config: `blend mode:difference`, top subtree scales to zero; dependencies: degenerate transform handling and text path guards; integration: ensures renderer safely handles zero-scale nodes; risks/study: divide-by-zero or invalid bbox.

## `sources/desktop/gtk/testsuite/gsk/compare/scale0-crash.png`
Purpose: golden for scale(0) crash regression; config: RGBA (`50x50`); dependencies: compare tool; integration: confirms stable non-crashing output; risks/study: output may be mostly empty, so crash prevention is main value.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-cairo.node`
Purpose: tests Cairo node rendering under parent scale transform; key config: transparent base, `transform scale(0.5)`, cairo script paints color in bounds 50..150; dependencies: Cairo backend integration + transformed bounds mapping; integration: checks that script content scales/positions correctly; risks/study: mismatch between logical and device-space Cairo surfaces.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-cairo.png`
Purpose: golden for scaled Cairo node; config: indexed PNG (`100x100`); dependencies: compare harness; integration: oracle for Cairo transform interop; risks/study: Cairo/non-Cairo backend divergence.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture-scale-clip-nocairo.node`
Purpose: non-Cairo test for clipped region sampling after large color-matrix amplification and `scale(8)` texture-scale nearest; key config: tiny 2x1 texture, clip `35 1 2 2`; dependencies: nearest-neighbor sampling, clip in transformed space, matrix application; integration: catches single-pixel sampling drift; risks/study: off-by-one in clip/sample coordinate.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture-scale-clip-nocairo.png`
Purpose: golden for clipped scaled texture sampling; config: RGBA (`2x2`); dependencies: strict pixel compare; integration: pinpoint oracle for sampler correctness; risks/study: any coordinate rounding change flips output immediately.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture-scale.node`
Purpose: baseline for scaled `texture-scale` nearest with color-matrix amplification; key config: `scale(4)` and same 2x1 texture; dependencies: nearest scaling path; integration: control case for clipped variant; risks/study: sampler/filter path regressions.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture-scale.png`
Purpose: golden for baseline scaled texture-scale; config: RGBA (`40x40`); dependencies: compare harness; integration: expected repeated nearest block structure; risks/study: filter default changes break result.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture.node`
Purpose: large nearest-scaled texture from embedded PNG with profile metadata; key config: `texture-scale` to 100x100, `filter: nearest`; dependencies: texture decode (PNG/ICC) + nearest resample; integration: baseline for texture scaling fidelity; risks/study: color-profile handling and nearest-edge behavior.

## `sources/desktop/gtk/testsuite/gsk/compare/scaled-texture.png`
Purpose: golden for large nearest-scaled texture; config: RGBA (`100x100`); dependencies: comparator; integration: oracle for decode+scale pipeline; risks/study: profile-aware decode differences may alter colors.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-behind.node`
Purpose: checks shadow layering behind semi-transparent child color; key config: red shadow (0,0) under blue alpha 0.6 rect; dependencies: shadow compositing order; integration: ensures shadow drawn as separate layer behind child; risks/study: if composited wrong, color mix is incorrect.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-behind.png`
Purpose: golden for shadow-behind layering; config: RGBA (`50x50`); dependencies: compare tool; integration: shadow ordering oracle; risks/study: premul mistakes shift purple tone.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-clip-contents.node`
Purpose: ensures clipping applies to shadowed content placement (child mostly outside clip); key config: clip 50x50, shadow offset -20,-20 on magenta rect at 40,40; dependencies: clip vs shadow bounds interaction; integration: catches incorrect clipping of either source or shadow; risks/study: double-clip vs insufficient clip.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-clip-contents.png`
Purpose: golden for shadow clipping case; config: RGBA (`30x30`); dependencies: comparator; integration: expected partial visible region; risks/study: small offsets easy to regress.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-dont-double-clip.node`
Purpose: regression that shadow should not be clipped twice; key config: gray backdrop, maroon source + maroon shadow offset down; dependencies: shadow bbox expansion and clip logic; integration: validates single clip application; risks/study: double clipping truncates shadow unexpectedly.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-dont-double-clip.png`
Purpose: golden for no-double-clip shadow behavior; config: indexed PNG (`15x30`); dependencies: compare harness; integration: oracle for shadow extent; risks/study: one-pixel trim indicates reintroduced double-clip.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-huge-offset.node`
Purpose: tests huge shadow offset (`-20000`) with matching clip window far away; key config: shadow red, source blue at origin, clip at x=-20000; dependencies: large translation bounds and culling; integration: catches overflow/culling bugs for far offsets; risks/study: coordinate range issues.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-huge-offset.png`
Purpose: golden for huge-offset shadow case; config: RGBA (`50x50`); dependencies: comparator; integration: expected remotely shifted shadow visibility; risks/study: wrong signed offset makes blank/wrong color.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-in-opacity.node`
Purpose: verifies `opacity:0` nullifies both shadow and shadow child content; key config: opacity wraps shadow wraps cross-fade with far-offset green shadow; dependencies: opacity flatten ordering; integration: ensures complete transparency propagation through shadow node; risks/study: shadow might bypass opacity if implemented separately.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-in-opacity.png`
Purpose: golden for shadow-under-zero-opacity (expected empty); config: RGBA (`500x200`); dependencies: compare harness; integration: confirms fully transparent output; risks/study: any non-zero pixel indicates serious opacity leak.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-offset-clip.node`
Purpose: tests shadow visibility when offset pushes blur mostly outside directional clips (four cardinal cases); key config: four clipped shadow scenes + border to cover blur fringe; dependencies: clip-shadow interaction for positive/negative offsets; integration: checks clip correctness in all directions; risks/study: asymmetric clip math.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-offset-clip.png`
Purpose: golden for directional shadow offset clipping; config: indexed PNG (`100x100`); dependencies: comparator; integration: multi-direction oracle; risks/study: blur kernel radius handling near clip edges.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-offset-to-outside-clip.node`
Purpose: stress where multiple large-offset blurred shadows are mostly outside clip; key config: color-matrix amplification, clip `-52 44 80 80`, four shadows offset ±65 with blur 17; dependencies: shadow culling and partial contribution near clip boundary; integration: prevents dropping near-edge blur contributions; risks/study: aggressive cull can remove valid fringe.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-offset-to-outside-clip.png`
Purpose: golden for outside-clip shadow offset stress; config: RGBA (`80x80`); dependencies: compare harness; integration: fringe visibility oracle; risks/study: performance optimizations may alter fringe sampling.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-opacity.node`
Purpose: checks opacity applied to subtree containing shadow; key config: `opacity:0.6` wrapping red shadow + blue rect; dependencies: combined alpha scaling of both source and shadow; integration: validates uniform opacity across generated shadow and child; risks/study: applying opacity only to child or only shadow.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-opacity.png`
Purpose: golden for shadow-under-opacity; config: RGBA (`60x60`); dependencies: comparator; integration: expected attenuated colors; risks/study: double attenuation or missed attenuation.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-replay-nocairo.node`
Purpose: complex non-Cairo replay test mixing transformed shadows, named offscreen (`larry`), clips, and blur coverage checks; key config: multiple shadow scenes + clipped replays expected to cover/ not cover specific regions; dependencies: shadow replay cache, clip correctness, transform interactions; integration: catches replay bounds and blur coverage regressions; risks/study: multi-stage interactions make failures non-local.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-replay-nocairo.png`
Purpose: golden for shadow replay stress; config: RGBA (`70x60`); dependencies: pixel compare; integration: oracle for replayed blur coverage; risks/study: small-region assertions encoded visually can be easy to misread without node comments.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-texture-formats.node`
Purpose: broad compatibility test for shadowing many embedded texture encodings/formats and bit depths under matrix alpha clamp; key config: large container with many `shadow{texture}` entries at grid positions, offset to allow ±2 tolerance; dependencies: texture decoders, format conversion, shadow blur generation; integration: validates that all supported texture formats shadow consistently; risks/study: format-specific decode/alpha bugs, very dense fixture maintenance cost.

## `sources/desktop/gtk/testsuite/gsk/compare/shadow-texture-formats.png`
Purpose: golden for texture-format shadow matrix; config: indexed PNG (`358x258`); dependencies: compare harness; integration: aggregate oracle across texture formats; risks/study: one failing format affects localized tiles only, so diff tooling should highlight regions.

## `sources/desktop/gtk/testsuite/gsk/compare/shrink-rounded-border.node`
Purpose: validates inner shrink math for rounded borders by clipping to transparent interior checkpoint region; key config: rounded border outline `150x150 /150 0 150 0`, width 40, clip tuned via sqrt(2) comment; dependencies: rounded-border inset geometry; integration: catches incorrect inner-arc shrink computation; risks/study: integer rounding at 45° arc intersections.

## `sources/desktop/gtk/testsuite/gsk/compare/shrink-rounded-border.png`
Purpose: golden for rounded-border shrink geometry; config: RGBA (`28x28`); dependencies: comparator; integration: tiny focused oracle for interior clip correctness; risks/study: minimal image amplifies one-pixel math differences.

## `sources/desktop/gtk/testsuite/gsk/compare/small-cairo-node-fractional-edge-case.node`
Purpose: edge-case crash/regression with fractional app scale and Cairo node near precision boundary; key config: precise scale `1.6999999...`, clip 1025-wide strip, cairo node at offset causing prior failures; dependencies: Cairo node placement after float transforms and downsizing logic; integration: protects against fractional rounding crashes/artefacts; risks/study: high-precision constants are brittle but necessary.

## `sources/desktop/gtk/testsuite/gsk/compare/small-cairo-node-fractional-edge-case.png`
Purpose: golden for fractional Cairo edge case; config: RGBA (`1071x10`); dependencies: compare harness; integration: ensures stable red strip with no crash; risks/study: long-thin image exposes horizontal rounding issues.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-clipped.node`
Purpose: verifies huge stroked path is properly clipped to viewport; key config: giant path/extents (`32768`) with `line-width:50` under clip 50x50; dependencies: stroke tessellation bounds + clip culling; integration: prevents massive stroke from overflowing output or performance path; risks/study: overflow in stroke bounds.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-clipped.png`
Purpose: golden for clipped huge-stroke case; config: indexed PNG (`50x50`); dependencies: comparator; integration: oracle for stroke clipping correctness; risks/study: if clip ignored image becomes mostly filled.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-fractional-translate-gradient.node`
Purpose: stroke rasterization under fractional translation with gradient fill as stroke source; key config: translate `2.6,2`, 1px miter stroke around 9x9 path, two-color vertical gradient split at 0.5; dependencies: stroke alignment + gradient sampling at subpixel coords; integration: catches subpixel stroke jitter with shader source; risks/study: backend AA and sample origin differences.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-fractional-translate-gradient.png`
Purpose: golden for fractional translated gradient stroke; config: RGBA (`15x15`); dependencies: compare tool; integration: oracle for crisp edge and gradient boundary; risks/study: tiny image, high sensitivity to sampling shifts.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-fractional-translate.node`
Purpose: same fractional stroke alignment test with flat color source; key config: translate `2.5,2`, 1px stroke on rectangle path; dependencies: stroke pixel snapping in fractional coords; integration: control case for gradient variant; risks/study: half-pixel stroke placement ambiguity.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-fractional-translate.png`
Purpose: golden for flat-color fractional stroke case; config: RGBA (`15x15`); dependencies: comparator; integration: baseline for stroke alignment; risks/study: AA policy changes cause thin-line differences.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-huge-path.node`
Purpose: stress huge polygon stroke coordinates (~25k) plus clipped overlay stroke; key config: large star-like path, thick line `1000`, red base and clipped blue overlay; dependencies: large-coordinate tessellation/clipping robustness; integration: checks stability and proper clipping under huge path data; risks/study: numeric precision and winding issues.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-huge-path.png`
Purpose: golden for huge-path stroke stress; config: RGBA (`100x50`); dependencies: compare harness; integration: expected mixed red/blue stroke sample; risks/study: precision regressions change intersection color.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-opacity.node`
Purpose: validates opacity interaction when stroke child itself has opacity and parent opacity wrapper; key config: outer `opacity` + inner `opacity:0.4` red fill used as stroke source; dependencies: alpha propagation through stroke source sampling; integration: catches double/missed alpha multiplication in stroke pipeline; risks/study: premul mismatch at joins.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-opacity.png`
Purpose: golden for stroke+opacity composition; config: indexed PNG (`50x50`); dependencies: comparator; integration: opacity correctness oracle for stroked shape; risks/study: small alpha errors visible at corners.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-scale-alignment-nocairo.node`
Purpose: non-Cairo test for stroke alignment under large scale with tiny translation (`1/1024`); key config: `scale(16) translate(0.000976...)`, thin square stroke (`line-width 0.125`, square caps); dependencies: transformed stroke snapping and subpixel precision; integration: catches tiny translation loss under scaling; risks/study: float-to-fixed conversion errors.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-scale-alignment-nocairo.png`
Purpose: golden for scaled stroke alignment precision; config: indexed PNG (`16x16`); dependencies: compare harness; integration: pinpoint oracle for micro-translation preservation; risks/study: one-bit rounding differences.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-with-3d-contents-nocairo.node`
Purpose: ensures stroke source can be a 3D-transformed child (`translate3d`) without breaking 2D stroke output; key config: stroke path with child wrapped in `translate3d(...,1)`; dependencies: 3D transform flattening in stroke content sampling; integration: non-Cairo regression for mixed 2D/3D node handling; risks/study: z-component incorrectly affecting color fetch.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke-with-3d-contents-nocairo.png`
Purpose: golden for stroke with 3D contents; config: indexed PNG (`50x50`); dependencies: comparator; integration: confirms same visible result as 2D equivalent; risks/study: backend may reject 3D child in stroke path.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke.node`
Purpose: canonical stroke rendering baseline on black background; key config: red stroke of square path with width 2, butt/miter; dependencies: core stroke tessellation/rasterization; integration: fundamental stroke correctness reference; risks/study: if this regresses, advanced stroke tests lose interpretability.

## `sources/desktop/gtk/testsuite/gsk/compare/stroke.png`
Purpose: golden for canonical stroke baseline; config: RGBA (`100x100`); dependencies: pixel compare; integration: baseline oracle for stroke engine; risks/study: anti-alias policy changes may alter edge pixels.

## `sources/desktop/gtk/testsuite/gsk/compare/subpixel-positioning-hidpi-nocairo.node`
Purpose: extensive hidpi subpixel text-positioning sweep; key config: global `scale(2)` and dense grid of text glyph draws at offsets stepped by 9.05/18.05 etc with `hint-style:none`; dependencies: text rasterizer fractional positioning, font decode, transform scaling; integration: non-Cairo precision regression detector for glyph placement stability; risks/study: very large declarative fixture is difficult to edit and backend/font differences can produce widespread diffs.

## `sources/desktop/gtk/testsuite/gsk/compare/subpixel-positioning-hidpi-nocairo.png`
Purpose: golden for hidpi subpixel text grid test; config: indexed PNG (`378x744`); dependencies: compare harness + deterministic font behavior; integration: oracle for glyph subpixel consistency across many positions; risks/study: any font/rendering engine update can invalidate broad regions, so version pinning matters.

