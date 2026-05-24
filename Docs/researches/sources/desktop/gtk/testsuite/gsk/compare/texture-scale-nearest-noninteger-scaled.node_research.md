# Research: sources/desktop/gtk/testsuite/gsk/compare/texture-scale-nearest-noninteger-scaled.node

Source group: `group-010750-980d29c38150`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/testsuite/gsk/compare/subpixel-positioning.node`
- **Purpose:** Stress-test text rasterization stability under dense subpixel offsets.
- **Key symbols/config:** `text` nodes on a 2D offset grid (`x` increments ~9.05, `y` ~18.05), `hint-style: none`, embedded minimal font (`Font 9` data URL), repeated `glyphs: 0 0`.
- **Dependencies:** GSK text node parser, font loading from data URLs, glyph positioning math.
- **Integration role:** Golden-scene generator for compare tests targeting fractional positioning behavior.
- **Risks:** Very large node count can expose batching/precision regressions; dependence on tiny custom font behavior.
- **Study notes:** Good file for debugging subpixel jitter, hinting bypass, and fallback/font consistency.

### `sources/desktop/gtk/testsuite/gsk/compare/subpixel-positioning.png`
- **Purpose:** Golden output for `subpixel-positioning.node` (~189×378).
- **Key symbols/config:** Static PNG baseline image.
- **Dependencies:** Compare harness image diffing.
- **Integration role:** Pass/fail oracle for subpixel text placement.
- **Risks:** Pixel-level sensitivity across backends/drivers.
- **Study notes:** Use as reference when tuning text snapping/antialias.

### `sources/desktop/gtk/testsuite/gsk/compare/text-color-mix.node`
- **Purpose:** Validate color glyph composition mixed with explicit color overlay.
- **Key symbols/config:** COLRv1 test font (`text-mixed-color-colrv1`), `glyphs: 1 20`, plus a red `color` strip (`bounds: 0 5 20 5`).
- **Dependencies:** COLRv1 rendering path, text+shape compositing order.
- **Integration role:** Ensures color-font rendering and flat color nodes blend predictably.
- **Risks:** Backend differences in color-font support.
- **Study notes:** Useful minimal repro for text/color overlap behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/text-color-mix.png`
- **Purpose:** Golden output for mixed color-font test (~20×30).
- **Key symbols/config:** RGBA PNG baseline.
- **Dependencies:** Snapshot comparison pipeline.
- **Integration role:** Detects regressions in glyph/color blending.
- **Risks:** Small image can still fail on tiny antialias shifts.
- **Study notes:** Compare against COLRv1-only tests to isolate overlay effects.

### `sources/desktop/gtk/testsuite/gsk/compare/text-glyph-lsb.node`
- **Purpose:** Exercise glyph left-side-bearing / spacing with mixed glyph sequence.
- **Key symbols/config:** Embedded `text-mixed-color` font at 30px; sequence `1,1,8,1` with advances.
- **Dependencies:** Text shaping/layout advance handling.
- **Integration role:** Catches spacing regressions in glyph metric interpretation.
- **Risks:** Custom test font metrics are critical; parser/layout mismatch can hide issues.
- **Study notes:** Good target when debugging unexpected glyph overlap/gaps.

### `sources/desktop/gtk/testsuite/gsk/compare/text-glyph-lsb.png`
- **Purpose:** Golden output for glyph-LSB test (~150×40).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** Image diff runner.
- **Integration role:** Verifies metric-sensitive rendering.
- **Risks:** Minor AA changes may appear as false positives.
- **Study notes:** Check with pixel diff heatmap for metric drift.

### `sources/desktop/gtk/testsuite/gsk/compare/text-missing-glyph.node`
- **Purpose:** Validate missing-glyph fallback rendering.
- **Key symbols/config:** `font: "Cantarell 50px"`, very large glyph ID `268435576` plus advance.
- **Dependencies:** Font fallback/notdef handling path.
- **Integration role:** Guards against crashes or invalid memory access on absent glyph IDs.
- **Risks:** Font availability differences can alter fallback appearance.
- **Study notes:** Important robustness test for untrusted glyph indices.

### `sources/desktop/gtk/testsuite/gsk/compare/text-missing-glyph.png`
- **Purpose:** Golden output for missing-glyph behavior (~44×50).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Font rendering and fallback.
- **Integration role:** Confirms stable fallback glyph visuals.
- **Risks:** Host font/version drift.
- **Study notes:** Pair with logs on glyph lookup failures.

### `sources/desktop/gtk/testsuite/gsk/compare/text-mixed-color-colrv1.node`
- **Purpose:** End-to-end COLRv1 mixed glyph rendering test.
- **Key symbols/config:** Embedded COLRv1 font; glyph run includes normal and `color`-flagged glyph entries (`4/5/6 ... color`).
- **Dependencies:** COLRv1 paint graph support in text renderer.
- **Integration role:** Verifies colored glyph layers and plain glyphs render in one run.
- **Risks:** Incomplete COLRv1 support on some backends.
- **Study notes:** Compare with non-COLRv1 variant to isolate color-font path.

### `sources/desktop/gtk/testsuite/gsk/compare/text-mixed-color-colrv1.png`
- **Purpose:** Golden output for COLRv1 mixed-color run (~110×20).
- **Key symbols/config:** RGBA baseline.
- **Dependencies:** Compare harness.
- **Integration role:** Detects color-font regressions.
- **Risks:** Subtle layer-compositing differences.
- **Study notes:** Useful for backend parity checks.

### `sources/desktop/gtk/testsuite/gsk/compare/text-mixed-color-nocairo.node`
- **Purpose:** Same mixed-color text test through non-cairo path with transform wrapper.
- **Key symbols/config:** `transform: translate(0,100)` around text run with color glyph flags.
- **Dependencies:** GPU/non-cairo text path, transform stack.
- **Integration role:** Ensures parity with cairo-independent rendering.
- **Risks:** Backend-specific text batching differences.
- **Study notes:** Good A/B with cairo-enabled environments.

### `sources/desktop/gtk/testsuite/gsk/compare/text-mixed-color-nocairo.png`
- **Purpose:** Golden output for nocairo mixed-color test (~110×20).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Non-cairo renderer snapshot path.
- **Integration role:** Backend-specific regression guard.
- **Risks:** Driver precision differences.
- **Study notes:** Track alongside identical COLRv1 baseline.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-coords.node`
- **Purpose:** Validate texture coordinate handling under extreme color-matrix scaling.
- **Key symbols/config:** `color-matrix` with 1000 scale factors; child `texture` from tiny embedded PNG.
- **Dependencies:** Texture sampling, matrix application.
- **Integration role:** Detects coordinate normalization/overflow bugs.
- **Risks:** Numeric overflow/precision in shader or CPU fallback.
- **Study notes:** Minimal case for UV/matrix instability.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-coords.png`
- **Purpose:** Golden output for texture coordinate stress (~32×32).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** Texture pipeline.
- **Integration role:** Oracle for matrix+texture correctness.
- **Risks:** Small deviations at boundaries.
- **Study notes:** Check edge texels first when diffing.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-offscreen-mipmap.node`
- **Purpose:** Reproduce/guard offscreen+mipmap texture reuse behavior.
- **Key symbols/config:** Named texture `"texture1"` reused directly, via `color-matrix`, and through `debug { message: "magic bugfix" }`.
- **Dependencies:** Offscreen render targets, mipmap generation/reuse, node caching.
- **Integration role:** Regression test for texture lifetime/state across passes.
- **Risks:** Cache invalidation bugs, hidden dependency on debug node.
- **Study notes:** “magic bugfix” marker suggests historical bug workaround coverage.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-offscreen-mipmap.png`
- **Purpose:** Golden output for offscreen/mipmap reuse (~75×25).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Multi-pass renderer.
- **Integration role:** Detects sampling/state divergence across repeated draws.
- **Risks:** Backend-dependent mip filtering.
- **Study notes:** Useful when touching offscreen cache logic.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-filters-nocairo.node`
- **Purpose:** Compare texture scaling filters in non-cairo path.
- **Key symbols/config:** `texture-scale` with `nearest`, default (linear), and `trilinear`; repeated quadrants.
- **Dependencies:** Filter kernels, repeat node, sampler state.
- **Integration role:** Verifies filter selection and fallback behavior.
- **Risks:** Trilinear availability varies by backend.
- **Study notes:** Clear quadrant-based visual diagnostics.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-filters-nocairo.png`
- **Purpose:** Golden output for filter comparison (~64×64).
- **Key symbols/config:** Baseline image.
- **Dependencies:** Sampler/filter implementation.
- **Integration role:** Regression oracle for filtering.
- **Risks:** Precision/platform differences near edges.
- **Study notes:** Compare quadrants independently.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-magnify-10000x.node`
- **Purpose:** Stress extreme magnification and large coordinates.
- **Key symbols/config:** `texture-scale` to `32640×32640`, clipped at high coordinates, `nearest` filter.
- **Dependencies:** Large-float coordinate math, clipping.
- **Integration role:** Guards against overflow and precision loss.
- **Risks:** Integer overflow, clipping artifacts.
- **Study notes:** Good canary for coordinate range regressions.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-magnify-10000x.png`
- **Purpose:** Golden output for extreme magnification (~10×10).
- **Key symbols/config:** Baseline patch extracted via clip.
- **Dependencies:** Clip + nearest sampler.
- **Integration role:** Verifies stable result at huge scales.
- **Risks:** Single-pixel drift due to rounding.
- **Study notes:** Pair with rotated variant below.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-magnify-rotate.node`
- **Purpose:** Same extreme magnification, plus rotation around large pivot.
- **Key symbols/config:** `translate -> rotate(90) -> translate` around `16320`.
- **Dependencies:** Transform composition precision.
- **Integration role:** Ensures rotation doesn’t break huge-coordinate sampling.
- **Risks:** Catastrophic precision loss in matrix multiplication.
- **Study notes:** Useful for debugging transform order/pivot math.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-magnify-rotate.png`
- **Purpose:** Golden output for rotated magnification (~10×10).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** Transform + sampler path.
- **Integration role:** Rotation-specific oracle.
- **Risks:** Backend matrix precision differences.
- **Study notes:** Compare directly with non-rotated baseline.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-nearest-noninteger-scaled.node`
- **Purpose:** Test nearest sampling under non-integer scaling.
- **Key symbols/config:** Black background + scaled `texture-scale` (`bounds 1.5×1`, parent `scale(2)`).
- **Dependencies:** Nearest rounding rules.
- **Integration role:** Detects half-pixel/rounding regressions.
- **Risks:** Different rounding conventions across implementations.
- **Study notes:** Smallest possible reproducer for nearest rounding semantics.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-nearest-noninteger-scaled.png`
- **Purpose:** Golden output for non-integer nearest test (~3×2).
- **Key symbols/config:** Tiny baseline PNG.
- **Dependencies:** Pixel-exact diffing.
- **Integration role:** Strict oracle for rounding behavior.
- **Risks:** Any off-by-one instantly visible.
- **Study notes:** Use with nearest-vs-linear test for context.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-nearest-vs-linear.node`
- **Purpose:** Side-by-side comparison of default linear vs explicit nearest.
- **Key symbols/config:** Two `texture-scale` draws at different Y; shared texture; wrapped in `color-matrix`.
- **Dependencies:** Default filter config and explicit `nearest`.
- **Integration role:** Validates filter default selection.
- **Risks:** Backend default may differ if misconfigured.
- **Study notes:** Good regression check after sampler state refactors.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-nearest-vs-linear.png`
- **Purpose:** Golden output for nearest-vs-linear scene (~20×25).
- **Key symbols/config:** Baseline image.
- **Dependencies:** Filter implementation.
- **Integration role:** Confirms visual separation between filters.
- **Risks:** Subtle differences may be drowned by post-processing.
- **Study notes:** Inspect top/bottom rows separately.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-offset.node`
- **Purpose:** Ensure texture-scale respects non-zero destination origin.
- **Key symbols/config:** `bounds: 0 50 50 50` for a 50×50 texture.
- **Dependencies:** Node bounds -> target coordinate mapping.
- **Integration role:** Catches offset handling regressions.
- **Risks:** Off-by-offset or clipped-at-origin bugs.
- **Study notes:** Simple placement test; useful as sanity baseline.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-offset.png`
- **Purpose:** Golden output for offset placement (~50×50).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** Placement and clipping.
- **Integration role:** Oracle for destination offset correctness.
- **Risks:** Coordinate-space confusion across transforms.
- **Study notes:** Compare with non-offset version if available.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-stripes.node`
- **Purpose:** Stress nearest sampling pattern preservation on huge upscales.
- **Key symbols/config:** `memory` texture (`BGRA8p`, 10×10, gzipped bytes), scaled to `19991×19991`, clipped region.
- **Dependencies:** Memory texture upload path, nearest sampling.
- **Integration role:** Detects striped-pattern corruption under large scaling.
- **Risks:** Stride/data interpretation errors, precision loss.
- **Study notes:** Strong test for low-level texture memory decoding.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-scale-stripes.png`
- **Purpose:** Golden output for stripe scaling test (~100×100).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Memory-texture sampler path.
- **Integration role:** Pixel oracle for pattern fidelity.
- **Risks:** Compression/decode mismatch could alter pattern.
- **Study notes:** Useful with shader and CPU renderer comparisons.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-url.node`
- **Purpose:** Test memory texture from data URL with explicit bounds against larger background.
- **Key symbols/config:** White `color` 50×50 plus `texture` at `10,10` size `30×30`; embedded gzip memory data.
- **Dependencies:** Data URL decode, memory texture parser, bounds clipping.
- **Integration role:** Basic URL-fed texture ingestion test.
- **Risks:** Provided snippet appears truncated (missing closing braces), so parser expectations should be verified against real file.
- **Study notes:** Good candidate to confirm manifest/source extraction integrity.

### `sources/desktop/gtk/testsuite/gsk/compare/texture-url.png`
- **Purpose:** Golden output for texture URL ingestion (~50×50).
- **Key symbols/config:** Indexed-color PNG baseline.
- **Dependencies:** Decode + compositing path.
- **Integration role:** Detects ingestion or bounds regressions.
- **Risks:** If `.node` is malformed in source snapshot, test intent may be obscured.
- **Study notes:** Validate source file completeness before deeper debugging.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-huge-child-3d-nocairo.node`
- **Purpose:** Validate clipping/offscreen behavior with huge 3D-transformed child.
- **Key symbols/config:** Outer clip `50×50`, `rotateX(1)`, huge `rounded-clip`/`color` bounds (`±30000`).
- **Dependencies:** 3D transform, offscreen allocation, clipping culling.
- **Integration role:** Guards against overflow/memory blowup when giant content is clipped small.
- **Risks:** Offscreen size miscalculation, precision issues.
- **Study notes:** Nocairo variant targets GPU path robustness.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-huge-child-3d-nocairo.png`
- **Purpose:** Golden output for huge-child 3D clip test (~50×50).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** 3D transform clipping path.
- **Integration role:** Regression oracle for safe clipping.
- **Risks:** Backend-dependent 3D raster differences.
- **Study notes:** Compare with 2D huge-child variant.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-huge-child.node`
- **Purpose:** 2D analog of huge-child clipping stress.
- **Key symbols/config:** `rotate(1)`, huge rounded clip/color inside `50×50` clip.
- **Dependencies:** 2D transform and clip stack.
- **Integration role:** Baseline for large bounds handling without 3D.
- **Risks:** Bounding-box inflation bugs.
- **Study notes:** Useful control when 3D variant fails.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-huge-child.png`
- **Purpose:** Golden output for huge-child 2D test (~50×50).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** 2D clip/transform pipeline.
- **Integration role:** Confirms clipped result remains stable.
- **Risks:** Matrix precision drift.
- **Study notes:** Expect near-identical output to 3D nocairo test.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-in-transform-in-transform.node`
- **Purpose:** Verify nested transform composition order.
- **Key symbols/config:** Triple `transform` nesting: inner translate, middle rotate(90), outer translate(300,200).
- **Dependencies:** Matrix multiplication order and origin handling.
- **Integration role:** Catches regression in hierarchical transform flattening.
- **Risks:** Pre/post-multiply confusion.
- **Study notes:** Good symbolic test for transform debugging.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-in-transform-in-transform.png`
- **Purpose:** Golden output for deep nested transforms (~20×20).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Transform evaluator.
- **Integration role:** Visual assertion of transform composition.
- **Risks:** Tiny output can conceal small offsets.
- **Study notes:** Pair with matrix dumps when investigating.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-in-transform.node`
- **Purpose:** Simpler nested transform composition test.
- **Key symbols/config:** Inner translate + outer `scale(2) rotate(90)`.
- **Dependencies:** Combined affine transform handling.
- **Integration role:** Mid-complexity transform regression guard.
- **Risks:** Operation-order mistakes.
- **Study notes:** Serves as stepping stone before triple-nested case.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-in-transform.png`
- **Purpose:** Golden output for two-level transform test (~40×40).
- **Key symbols/config:** Baseline image.
- **Dependencies:** Affine pipeline.
- **Integration role:** Validates transform stack behavior.
- **Risks:** Backend rounding differences.
- **Study notes:** Compare against analytical expected coordinates.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-scale-too-small-nocairo.node`
- **Purpose:** Robustness test for tiny/non-invertible transforms and state cleanup.
- **Key symbols/config:** Multiple `transform` blocks with scales down to `1e-6`, dihedral/3D combos, non-invertible `matrix3d`, interleaved colored marker rectangles.
- **Dependencies:** Matrix invertibility checks, error handling, cairo node fallback, state reset.
- **Integration role:** Ensures renderer skips invalid transforms safely and continues rendering subsequent nodes correctly.
- **Risks:** Silent state leakage after errors; backend-specific failure paths.
- **Study notes:** Marker colors/positions indicate which stages still render after each failure case.

### `sources/desktop/gtk/testsuite/gsk/compare/transform-scale-too-small-nocairo.png`
- **Purpose:** Golden output for tiny-scale/non-invertible handling (~100×100).
- **Key symbols/config:** Indexed PNG with marker colors.
- **Dependencies:** Error recovery and draw continuation.
- **Integration role:** Oracle for “recover and continue” semantics.
- **Risks:** Minor behavior changes can invalidate many markers.
- **Study notes:** Diff by region to identify failing transform case.

### `sources/desktop/gtk/testsuite/gsk/compare/unaligned-offscreen.node`
- **Purpose:** Test offscreen compositing when transformed by half-pixel offsets.
- **Key symbols/config:** Nested `blend` and text layers, `transform: translate(1.5, 15.5)`, red background.
- **Dependencies:** Offscreen allocation, subpixel translation, blend correctness.
- **Integration role:** Captures alignment-sensitive offscreen bugs.
- **Risks:** Snapping policy differences across backends.
- **Study notes:** File snippet appears formatting-irregular; verify brace integrity in repository copy.

### `sources/desktop/gtk/testsuite/gsk/compare/unaligned-offscreen.png`
- **Purpose:** Golden output for unaligned offscreen blend (~100×30).
- **Key symbols/config:** Baseline raster.
- **Dependencies:** Text + blend + transform pipeline.
- **Integration role:** Detects half-pixel offscreen alignment regressions.
- **Risks:** Font raster variability may amplify diffs.
- **Study notes:** Focus on text edges over red background.

### `sources/desktop/gtk/testsuite/gsk/compare/upside-down-label-nocairo.node`
- **Purpose:** Validate flipped text rendering under negative scale transform.
- **Key symbols/config:** `scale(-1,-1) translate(-100,-100)` applied to `"ABC"` at 20pt.
- **Dependencies:** Negative-scale transform handling for glyph quads.
- **Integration role:** Ensures proper orientation and placement with mirrored coordinates.
- **Risks:** Winding/culling issues in GPU pipelines.
- **Study notes:** Nocairo path specifically exercises non-cairo glyph rendering.

### `sources/desktop/gtk/testsuite/gsk/compare/upside-down-label-nocairo.png`
- **Purpose:** Golden output for flipped-label test (~53×21).
- **Key symbols/config:** Baseline image.
- **Dependencies:** Text transform rasterization.
- **Integration role:** Oracle for mirrored text correctness.
- **Risks:** Font/render backend differences.
- **Study notes:** Useful when touching negative-scale logic.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-d3d12.node`
- **Purpose:** Exhaustive YUV matrix/color-state conversion test using `d3d12` textures.
- **Key symbols/config:** Multiple `@cicp` definitions (matrix 0/1/5/9; narrow/full ranges), large 4×8 tile grid of textures (`format: 103`), global slight `color-matrix` scale/offset.
- **Dependencies:** D3D12 texture import, YUV->RGB conversion, CICP interpretation.
- **Integration role:** Backend-specific correctness matrix for color conversion across metadata variants.
- **Risks:** Misinterpreting matrix/range flags or plane layout causes systematic color errors.
- **Study notes:** Tile positions encode expected variant groups; keep mapping notes when debugging.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-d3d12.png`
- **Purpose:** Golden output for D3D12 YUV matrix sweep (~1024×512, paletted).
- **Key symbols/config:** Shared expected pattern used across YUV backend variants.
- **Dependencies:** Large-image comparison path.
- **Integration role:** Main oracle for conversion parity.
- **Risks:** Palette/index handling in diff tools.
- **Study notes:** Compare per-tile rather than full-frame averages.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-nv12.node`
- **Purpose:** Same CICP matrix sweep via `dmabuf` NV12 import path.
- **Key symbols/config:** `fourcc: "NV12"`, two-plane offsets/strides, same tile matrix and CICP states.
- **Dependencies:** DMA-BUF import, multi-plane NV12 sampling, color-state metadata.
- **Integration role:** Validates Linux dma-buf NV12 conversion parity with D3D12/memory paths.
- **Risks:** Plane offset/stride interpretation bugs.
- **Study notes:** Useful cross-check against `memory-nv12` for importer-specific issues.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-nv12.png`
- **Purpose:** Golden output for dmabuf NV12 matrix sweep (~1024×512).
- **Key symbols/config:** Same visual oracle pattern.
- **Dependencies:** Dmabuf NV12 conversion.
- **Integration role:** Regression baseline for dmabuf color conversion.
- **Risks:** Platform/importer variability.
- **Study notes:** Should match other YUV matrix PNGs closely.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-rgba.node`
- **Purpose:** Color-state conversion matrix using `dmabuf` packed RGBA (`AB24`).
- **Key symbols/config:** `premultiplied: true`, stride 1024, many CICP variants plus unset color-state cases.
- **Dependencies:** Dmabuf RGBA import, color-state application even on RGB formats.
- **Integration role:** Ensures metadata-driven conversion pipeline works for packed RGB sources too.
- **Risks:** Incorrectly bypassing color transforms for RGB formats.
- **Study notes:** Includes explicit “no color-state” tiles to validate default behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-rgba.png`
- **Purpose:** Golden output for dmabuf RGBA color-state sweep (~1024×512).
- **Key symbols/config:** Shared baseline pattern.
- **Dependencies:** RGBA import + color pipeline.
- **Integration role:** Oracle for packed RGB color-state handling.
- **Risks:** Premultiplied alpha interaction bugs.
- **Study notes:** Compare with memory-rgba variant for importer parity.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-yuyv.node`
- **Purpose:** CICP conversion test via `dmabuf` packed YUYV path.
- **Key symbols/config:** `fourcc: "YUYV"`, stride 512, CICP variants with/without explicit range.
- **Dependencies:** Packed 4:2:2 sampling and conversion.
- **Integration role:** Validates packed YUV importer and matrix selection.
- **Risks:** Chroma siting/packing interpretation mistakes.
- **Study notes:** Cross-compare with `memory-yuyv` to isolate import vs conversion logic.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-dmabuf-yuyv.png`
- **Purpose:** Golden output for dmabuf YUYV sweep (~1024×512).
- **Key symbols/config:** Same expected palette-style reference.
- **Dependencies:** YUYV unpack/conversion.
- **Integration role:** Baseline for packed YUV path.
- **Risks:** Backend-specific channel ordering issues.
- **Study notes:** Tile-wise diffing is essential.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-nv12.node`
- **Purpose:** CICP conversion matrix using in-memory NV12 textures.
- **Key symbols/config:** `memory { format: NV12; offset/stride planes }`, same variant grid and global color-matrix.
- **Dependencies:** Memory texture loader, NV12 plane handling.
- **Integration role:** Reference software-style path for NV12, independent of external importers.
- **Risks:** Data decode/stride bugs.
- **Study notes:** Acts as control for dmabuf/d3d12 NV12 behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-nv12.png`
- **Purpose:** Golden output for memory NV12 matrix sweep (~1024×512).
- **Key symbols/config:** Shared oracle.
- **Dependencies:** Memory NV12 conversion path.
- **Integration role:** Baseline for in-memory YUV conversion.
- **Risks:** Any conversion refactor impacts many tiles.
- **Study notes:** Compare against dmabuf NV12 first when triaging.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-rgba.node`
- **Purpose:** CICP metadata behavior for in-memory packed RGBA.
- **Key symbols/config:** `format: RGBA8p`, numerous CICP states and default-state rows.
- **Dependencies:** Memory RGBA upload and optional color-state transform.
- **Integration role:** Confirms consistent color pipeline on CPU-managed textures.
- **Risks:** Incorrect assumptions that RGB skips CICP logic.
- **Study notes:** Important for color-management consistency across source types.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-rgba.png`
- **Purpose:** Golden output for memory RGBA CICP sweep (~1024×512).
- **Key symbols/config:** Baseline pattern.
- **Dependencies:** Memory RGBA + color conversion path.
- **Integration role:** Oracle for color-state correctness on RGBA textures.
- **Risks:** Precision drift in matrix math.
- **Study notes:** Validate against dmabuf-rgba for parity.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-yuyv.node`
- **Purpose:** CICP conversion matrix for in-memory YUYV packed format.
- **Key symbols/config:** `format: YUYV`, stride 512, repeated CICP set and default rows.
- **Dependencies:** Packed YUYV decode in memory texture backend.
- **Integration role:** Reference packed-YUV path without external buffer import.
- **Risks:** Channel interleave and chroma handling errors.
- **Study notes:** Pair with dmabuf-yuyv to isolate importer vs shader issues.

### `sources/desktop/gtk/testsuite/gsk/compare/yuv-matrix-memory-yuyv.png`
- **Purpose:** Golden output for memory YUYV sweep (~1024×512).
- **Key symbols/config:** Same compare baseline family.
- **Dependencies:** YUYV conversion pipeline.
- **Integration role:** Final oracle for memory-packed YUV.
- **Risks:** Minor math differences can propagate across all tiles.
- **Study notes:** Use tile index mapping from `.node` during debug.

### `sources/desktop/gtk/testsuite/gsk/compare/z-transform-clipping-bounds-nocairo.node`
- **Purpose:** Test clipping bounds behavior near extreme Z translations.
- **Key symbols/config:** Four colored quadrants at `z = ±10000` and `±10001`.
- **Dependencies:** 3D clipping limits, depth/visibility handling.
- **Integration role:** Detects threshold/off-by-one behavior in Z-bound clipping.
- **Risks:** Precision and clipping-plane convention mismatches.
- **Study notes:** Designed to expose boundary-condition differences exactly at cutoff.

### `sources/desktop/gtk/testsuite/gsk/compare/z-transform-clipping-bounds-nocairo.png`
- **Purpose:** Golden output for Z-clipping threshold test (~100×100).
- **Key symbols/config:** Four-color quadrant baseline.
- **Dependencies:** 3D transform clipping.
- **Integration role:** Oracle for depth-bound correctness.
- **Risks:** Backend depth precision.
- **Study notes:** Quadrant color presence/absence maps directly to threshold behavior.

### `sources/desktop/gtk/testsuite/gsk/compare/zero-length-path-stroke.node`
- **Purpose:** Validate stroke rendering for zero-length segments with different caps.
- **Key symbols/config:** Three translated `stroke` nodes on `M 10 10 L 10 10`, `line-width: 10`, caps `round/square/butt`.
- **Dependencies:** Path stroker edge-case handling.
- **Integration role:** Prevents regressions in degenerate path rasterization.
- **Risks:** Cap-style semantics can differ if not spec-aligned.
- **Study notes:** Clean minimal case to verify cap behavior independent of joins.

### `sources/desktop/gtk/testsuite/gsk/compare/zero-length-path-stroke.png`
- **Purpose:** Golden output for degenerate-stroke cap behavior (~53×20).
- **Key symbols/config:** Baseline PNG.
- **Dependencies:** Stroke rasterizer.
- **Integration role:** Oracle for zero-length path cap rendering.
- **Risks:** AA and cap-rule interpretation differences.
- **Study notes:** Compare each cap segment independently for targeted debugging.

