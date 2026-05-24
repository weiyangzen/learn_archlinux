# Research: sources/desktop/qtbase/tests/baseline/painting/images/dome_indexed_mask.png

Source group: `group-016853-e3c9102b5d73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/baseline/painting/images/alpha.png`
- **Purpose:** Baseline for alpha blending/transparency behavior in painting tests.
- **Key format/config:** PNG, `IHDR` shows ~`100x100`, 8-bit RGBA (`color type 6`).
- **Integration role:** Expected-output asset for `QImage/QPainter` composition comparisons.
- **Risks/study notes:** Alpha-premultiplication or color-management differences can cause small pixel diffs.

### `sources/desktop/qtbase/tests/baseline/painting/images/alpha2x2.png`
- **Purpose:** Minimal transparency edge-case image.
- **Key format/config:** PNG, `2x2`, 8-bit RGBA.
- **Integration role:** Useful for exact per-pixel alpha math checks.
- **Risks/study notes:** Tiny images are sensitive to scaling/interpolation being accidentally enabled.

### `sources/desktop/qtbase/tests/baseline/painting/images/bitmap.png`
- **Purpose:** Baseline for 1-bit indexed bitmap rendering.
- **Key format/config:** PNG, `50x50`, bit depth `1`, indexed (`color type 3`), `PLTE`, GIMP comment metadata.
- **Integration role:** Exercises monochrome/palette decode and paint paths.
- **Risks/study notes:** Palette interpretation and bit-order handling are common regression points.

### `sources/desktop/qtbase/tests/baseline/painting/images/border.png`
- **Purpose:** Border-pattern baseline (likely tile/stretch edge behavior).
- **Key format/config:** PNG, small square (IHDR bytes indicate a very small dimension), RGB (`color type 2`).
- **Integration role:** Input for border painting logic.
- **Risks/study notes:** Off-by-one sampling at edges can show immediately on small border assets.

### `sources/desktop/qtbase/tests/baseline/painting/images/borderimage.png`
- **Purpose:** Larger border-image baseline for patch/tile behavior.
- **Key format/config:** PNG, `64x64`, RGBA.
- **Integration role:** Supports border-image slicing/repeat verification.
- **Risks/study notes:** Slice coordinates and repeat/stretch policy changes break this quickly.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_argb32.png`
- **Purpose:** High-detail ARGB dome reference.
- **Key format/config:** PNG, `100x100`, 8-bit RGBA; includes color-related chunks (`bKGD`, `pHYs`).
- **Integration role:** Golden image for ARGB path and antialias/blend validation.
- **Risks/study notes:** Compression doesn’t matter, but any pixel-level edits invalidate many tests.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_indexed.png`
- **Purpose:** Indexed-color dome variant baseline.
- **Key format/config:** PNG, `100x100`, indexed (`color type 3`) with large `PLTE`.
- **Integration role:** Verifies palette decode and indexed painting correctness.
- **Risks/study notes:** Palette reorder/optimization would change rendered output.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_indexed_mask.png`
- **Purpose:** Indexed dome with mask/transparency semantics.
- **Key format/config:** PNG, `100x100`, indexed + `PLTE`; includes transparency signaling (`tRNS` present in stream).
- **Integration role:** Tests mask handling on indexed sources.
- **Risks/study notes:** `tRNS` handling differences across decoders are a known mismatch source.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_mono.png`
- **Purpose:** Monochrome dome baseline.
- **Key format/config:** PNG, `100x100`, bit depth `1`, indexed palette (black/white style).
- **Integration role:** Exercises 1-bit paint/decode conversions.
- **Risks/study notes:** Dither/threshold behavior and expansion to RGB can drift.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_mono_128.png`
- **Purpose:** Larger mono/grayscale dome variant.
- **Key format/config:** PNG, roughly `128x128` from IHDR, grayscale-oriented profile (non-palette path).
- **Integration role:** Stresses scale/convert behavior at larger size than `100x100` set.
- **Risks/study notes:** Keep exact bit depth/color type; format conversion will change baselines.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_mono_palette.png`
- **Purpose:** Monochrome-content dome with explicit custom palette.
- **Key format/config:** PNG, `100x100`, 1-bit indexed + non-default `PLTE`.
- **Integration role:** Distinguishes palette mapping behavior from pure mono decode.
- **Risks/study notes:** Palette chunk stripping/normalization will alter expected colors.

### `sources/desktop/qtbase/tests/baseline/painting/images/dome_rgb32.png`
- **Purpose:** Opaque RGB dome baseline (Qt “rgb32”-style scenario).
- **Key format/config:** PNG, `100x100`, 8-bit truecolor (`color type 2`, no alpha channel).
- **Integration role:** Checks opaque rendering path separately from ARGB path.
- **Risks/study notes:** Accidentally introducing alpha channel changes comparison semantics.

### `sources/desktop/qtbase/tests/baseline/painting/images/dot.png`
- **Purpose:** Small dot-pattern baseline.
- **Key format/config:** PNG, `32x32`, grayscale (`color type 0`), GIMP metadata.
- **Integration role:** Likely used for point/brush/pattern sampling checks.
- **Risks/study notes:** Single-pixel shifts are highly visible with dot textures.

### `sources/desktop/qtbase/tests/baseline/painting/images/face.png`
- **Purpose:** Detailed RGBA test sprite.
- **Key format/config:** PNG, `32x32`, 8-bit RGBA, GIMP metadata.
- **Integration role:** Useful for alpha + color detail validation in small-icon rendering.
- **Risks/study notes:** Any resave through color-managed pipeline can shift pixel values.

### `sources/desktop/qtbase/tests/baseline/painting/images/gam030.png`
- **Purpose:** Gamma-handling baseline at low gamma.
- **Key format/config:** PNG with `gAMA` chunk; filename implies gamma `0.30`.
- **Integration role:** Verifies gamma chunk interpretation in decode/render path.
- **Risks/study notes:** Gamma conversion policy differences produce systematic brightness diffs.

### `sources/desktop/qtbase/tests/baseline/painting/images/gam045.png`
- **Purpose:** Gamma baseline near `0.45`.
- **Key format/config:** PNG with `gAMA` chunk.
- **Integration role:** Part of gamma sweep set.
- **Risks/study notes:** Keep chunk intact; stripping metadata breaks test intent.

### `sources/desktop/qtbase/tests/baseline/painting/images/gam056.png`
- **Purpose:** Gamma baseline near `0.56`.
- **Key format/config:** PNG with `gAMA` chunk.
- **Integration role:** Intermediate point in gamma behavior verification.
- **Risks/study notes:** Platform color-management toggles can affect expected output.

### `sources/desktop/qtbase/tests/baseline/painting/images/gam100.png`
- **Purpose:** Neutral gamma reference (`1.0`).
- **Key format/config:** PNG with `gAMA` chunk.
- **Integration role:** Control image for gamma tests.
- **Risks/study notes:** Serves as anchor; don’t re-encode with tools that rewrite gamma.

### `sources/desktop/qtbase/tests/baseline/painting/images/gam200.png`
- **Purpose:** High gamma baseline (`2.0`).
- **Key format/config:** PNG with `gAMA` chunk.
- **Integration role:** Upper-bound case in gamma handling.
- **Risks/study notes:** Biggest perceptual drift case if gamma pipeline changes.

### `sources/desktop/qtbase/tests/baseline/painting/images/image.png`
- **Purpose:** Large, complex painting baseline.
- **Key format/config:** PNG, `300x300`, 8-bit RGBA; includes `bKGD`, `pHYs`, text metadata.
- **Integration role:** High-coverage golden image for multiple paint operations.
- **Risks/study notes:** Even minor antialias/composition changes will diff broadly.

### `sources/desktop/qtbase/tests/baseline/painting/images/mask.png`
- **Purpose:** Small mask source.
- **Key format/config:** PNG, `50x50`, 1-bit indexed, palette-based monochrome.
- **Integration role:** Input for mask-application tests.
- **Risks/study notes:** Bit-depth expansion rules must stay stable.

### `sources/desktop/qtbase/tests/baseline/painting/images/mask_100.png`
- **Purpose:** Larger mask source variant.
- **Key format/config:** PNG, `100x100`, 1-bit indexed.
- **Integration role:** Same mask semantics as `mask.png` at larger resolution.
- **Risks/study notes:** Good detector for stride/alignment bugs in mono paths.

### `sources/desktop/qtbase/tests/baseline/painting/images/masked.png`
- **Purpose:** Expected result after applying mask/composition.
- **Key format/config:** PNG, `100x100`, 8-bit RGBA.
- **Integration role:** Golden output paired with mask-related inputs.
- **Risks/study notes:** If either mask semantics or blend mode changes, this is first to fail.

### `sources/desktop/qtbase/tests/baseline/painting/images/sign.png`
- **Purpose:** Color-profile/chromaticity-sensitive baseline.
- **Key format/config:** PNG, `80x80`, RGB; includes `gAMA` and `cHRM` chunks.
- **Integration role:** Exercises color/chromaticity metadata interpretation.
- **Risks/study notes:** Color-management behavior across platforms may cause subtle diffs.

### `sources/desktop/qtbase/tests/baseline/painting/images/solid.png`
- **Purpose:** Uniform/flat-color baseline (and/or simple pattern reference).
- **Key format/config:** PNG, `100x100`, RGB.
- **Integration role:** Sanity check for fill and no-alpha rendering.
- **Risks/study notes:** Should remain pixel-stable; any noise/compression artifacts indicate bad regeneration.

### `sources/desktop/qtbase/tests/baseline/painting/images/solid2x2.png`
- **Purpose:** Minimal solid-color tile.
- **Key format/config:** PNG, `2x2`, RGB.
- **Integration role:** Used for tiny-tile repeat/scale behavior.
- **Risks/study notes:** Interpolation defaults can change appearance when scaled.

### `sources/desktop/qtbase/tests/baseline/painting/images/struct-image-01.jpg`
- **Purpose:** JPEG-encoded structured image baseline (non-PNG decode path).
- **Key format/config:** JFIF JPEG, SOF indicates about `150x150`, 3-channel color.
- **Integration role:** Ensures painting tests cover JPEG decode and subsequent rendering.
- **Risks/study notes:** JPEG is lossy; re-saving at different quality/subsampling will invalidate baseline quickly.

**Cross-file study note:** These assets are effectively test vectors. Their exact bytes/chunks (especially `gAMA`, `cHRM`, `PLTE`, `tRNS`, bit depth, and color type) are part of test intent, not just image appearance.

