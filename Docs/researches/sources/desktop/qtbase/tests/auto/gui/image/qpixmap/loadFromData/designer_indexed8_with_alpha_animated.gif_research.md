# Research: sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_with_alpha_animated.gif

Source group: `group-016174-25205f60b0af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_argb32.png`
- **Purpose:** PNG fixture for `QPixmap::loadFromData` in a truecolor+alpha path.
- **Important symbols/configuration:** PNG signature; `IHDR` with color type `6` (RGBA/ARGB32-class), compressed `IDAT`, `IEND`.
- **Dependencies:** Qt PNG decoder path (`QImageReader`/PNG handler; typically libpng-backed).
- **Integration role:** Baseline for “32-bit with alpha” decode correctness in memory-buffer loading tests.
- **Risks:** Silent alpha premultiplication/format conversion differences across platforms/backends.
- **Study notes:** Compare behavior against `designer_rgb32.png/.jpg` and indexed variants to isolate alpha-handling logic.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_no_alpha.gif`
- **Purpose:** Indexed-color GIF fixture without alpha/transparency.
- **Important symbols/configuration:** `GIF87a`; global palette; no obvious transparency extension; single-image (non-animated in this file).
- **Dependencies:** Qt GIF reader availability.
- **Integration role:** Exercises palette-indexed decode path without transparency in `loadFromData`.
- **Risks:** GIF support can be build/distribution dependent; palette mapping/dithering differences may vary rendering.
- **Study notes:** Paired with PNG indexed/no-alpha to separate container effects from palette effects.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_no_alpha.png`
- **Purpose:** Indexed PNG fixture without alpha.
- **Important symbols/configuration:** PNG with `IHDR` color type `3` (indexed), `PLTE` present, no `tRNS` chunk visible.
- **Dependencies:** Qt PNG handler indexed-color decode.
- **Integration role:** Validates indexed PNG decode from bytes where no alpha channel exists.
- **Risks:** Palette interpretation differences (gamma/color management) can affect pixel-compare style assertions.
- **Study notes:** Useful control against `designer_indexed8_with_alpha.png` to validate only transparency delta.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_no_alpha_animated.gif`
- **Purpose:** Animated indexed GIF fixture without alpha emphasis.
- **Important symbols/configuration:** `GIF89a`; `NETSCAPE2.0` loop extension; multiple frames.
- **Dependencies:** Qt GIF animation/frame parser.
- **Integration role:** Checks how `QPixmap::loadFromData` handles animated GIF input (typically first-frame/static pixmap outcome).
- **Risks:** Decoder differences on frame disposal/timing; tests must avoid timing-sensitive assumptions unless explicitly covered.
- **Study notes:** Compare with non-animated no-alpha GIF to isolate animation-specific decode path.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_with_alpha.gif`
- **Purpose:** Indexed GIF fixture with transparency path.
- **Important symbols/configuration:** `GIF89a`; graphic control extensions indicate transparency support.
- **Dependencies:** Qt GIF transparency handling.
- **Integration role:** Verifies palette-indexed + transparent-index decode behavior from in-memory data.
- **Risks:** Transparent-index handling can differ if palette/nearest-color fallback occurs.
- **Study notes:** Direct pair with `designer_indexed8_no_alpha.gif` for alpha-vs-no-alpha behavior.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_with_alpha.png`
- **Purpose:** Indexed PNG fixture with transparency.
- **Important symbols/configuration:** PNG indexed (`IHDR` type `3`) + `PLTE` + `tRNS` (palette transparency).
- **Dependencies:** Qt PNG decoder handling of indexed transparency.
- **Integration role:** Covers non-truecolor alpha path in `loadFromData`.
- **Risks:** `tRNS` interpretation bugs can surface as wrong matte/edge artifacts.
- **Study notes:** Critical complement to ARGB32 PNG to ensure both “explicit RGBA” and “palette alpha” paths are tested.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_indexed8_with_alpha_animated.gif`
- **Purpose:** Animated indexed GIF fixture with transparency.
- **Important symbols/configuration:** `GIF89a`; `NETSCAPE2.0` loop block; multiple frames; transparency-enabled control blocks.
- **Dependencies:** GIF animation + transparency decode in Qt.
- **Integration role:** Stress case combining palette, animation, and transparency in one `loadFromData` input.
- **Risks:** Frame disposal + transparency compositing can be backend-sensitive.
- **Study notes:** Best candidate when diagnosing regressions that only appear in animated transparent assets.

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_rgb32.jpg`
- **Purpose:** JPEG fixture for opaque truecolor decode.
- **Important symbols/configuration:** JFIF JPEG stream; lossy compressed RGB; no alpha channel by format.
- **Dependencies:** Qt JPEG plugin/handler (often libjpeg-backed).
- **Integration role:** Ensures `loadFromData` works for common lossy format and opaque conversion path.
- **Risks:** Lossy codec means exact pixel matching is brittle; ICC/EXIF handling differences may alter output slightly.
- **Study notes:** Use as opaque-format comparator against `designer_rgb32.png` (lossless).

### `sources/desktop/qtbase/tests/auto/gui/image/qpixmap/loadFromData/designer_rgb32.png`
- **Purpose:** PNG fixture for opaque truecolor decode.
- **Important symbols/configuration:** PNG `IHDR` color type `2` (RGB), no alpha chunk expected for opacity.
- **Dependencies:** Qt PNG decoder.
- **Integration role:** Lossless opaque baseline for `loadFromData` truecolor path.
- **Risks:** Color-management differences (gamma/sRGB handling) can affect strict comparisons.
- **Study notes:** Useful reference fixture when isolating JPEG-loss artifacts vs loader bugs.



