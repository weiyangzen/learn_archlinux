# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/negativeheight.bmp

Source group: `group-016961-416fa5ce73c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/marble.xpm`
- **Purpose:** Large XPM decode fixture (240×240) for stressing text-based image parsing and indexed-color expansion.
- **Important symbols/config:** `static const char *marble_xpm[]`; header `"240 240 223 2"` means 223 palette entries, 2 chars/pixel; grayscale-heavy palette.
- **Dependencies:** Consumed by Qt XPM reader path via `QImageReader`/`QImage` (no external plugin needed).
- **Integration role:** Included directly in benchmark image list (`tst_bench_qimagereader.cpp`) and heavily reused in `tests/auto/gui/image/qimagereader` / `qimagewriter`.
- **Risks:** Very large inline string table is easy to corrupt during edits; accidental whitespace/quote damage breaks parsing; high fixture size can affect compile/object size.
- **Study notes:** Also used in format/assertion tests (e.g., image format expectations and XPM behavior), so changes ripple beyond benchmark timing.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/namedcolors.xpm`
- **Purpose:** Minimal XPM that validates parsing of multi-word named colors and alternate keys in color specs.
- **Important symbols/config:** `static char *xman[]`; `"8 8 3 1"`; color lines like `c pale turquoise 4`, `c light golden rod yellow`, `c lemon chiffon`.
- **Dependencies:** XPM color-name resolver in Qt image stack.
- **Integration role:** Used by auto test `multiWordNamedColorXPM()` to assert exact RGB values at specific pixels.
- **Risks:** Tiny fixture but semantically dense; changing spacing/wording can invalidate the exact parser edge case it targets.
- **Study notes:** This file is not on the benchmark constructor list, but is part of the same shared `images/` corpus.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/negativeheight.bmp`
- **Purpose:** BMP edge-case fixture for top-down bitmap handling.
- **Important symbols/config:** Header starts `BM`; BITMAPINFOHEADER (`0x28`), width `127`, height `-64` (negative), `24bpp`, `BI_RGB` (compression `0`), pixel offset `0x36`.
- **Dependencies:** Qt BMP handler’s DIB header parsing (signed height semantics).
- **Integration role:** Included in benchmark list and auto tests (`"BMP: negative height"` / read-from-resources size checks).
- **Risks:** Binary blob is brittle under text encoding conversions; any byte mutation can silently change sign/compression and invalidate intended regression coverage.
- **Study notes:** Negative height is the key test signal; expected decoded size in tests is `127x64`.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/noclearcode.bmp`
- **Purpose:** Reference BMP for validating GIF decoder behavior on `noclearcode.gif` (legacy “missing clear code” bug case).
- **Important symbols/config:** `BM` file; width `29`, height `18`, `4bpp`, `BI_RLE4` (compression `2`), image size `0x100`, 4-color palette.
- **Dependencies:** Qt BMP/RLE4 decoder and cross-format pixel equivalence logic in tests.
- **Integration role:** Used in auto tests as ground truth image when comparing against `noclearcode.gif`.
- **Risks:** RLE4 streams are sensitive to byte edits; palette/order drift breaks GIF-vs-BMP equivalence assertions.
- **Study notes:** This fixture is intentionally paired with `noclearcode.gif`; treat as a locked pair.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/noclearcode.gif`
- **Purpose:** GIF regression fixture for decoder robustness (historical Task 9994: no clear code behavior).
- **Important symbols/config:** `GIF87a`; logical screen `29x18`; global color table with 4 entries; single image block; LZW minimum code size `0x02`.
- **Dependencies:** GIF plugin/handler (`QTEST_HAVE_GIF` contexts) and LZW state-machine correctness.
- **Integration role:** Auto test `gifHandlerBugs()` compares decoded GIF pixels against `noclearcode.bmp` after ARGB conversion; also appears in read-from-resources size checks.
- **Risks:** Highly specialized compressed stream; “cleanup” rewrites can remove the exact malformed-yet-supported pattern and lose regression protection.
- **Study notes:** Keep byte-exact unless intentionally regenerating both GIF and its BMP oracle.

## FILE: `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/nontransparent.xpm`
- **Purpose:** XPM fixture to ensure non-transparent XPM data yields opaque image format.
- **Important symbols/config:** `static char *dummy[]`; `"8 8 777 2"` (huge palette table), pixel rows all `Qt...`; `Qt` maps to an opaque color (`#ececec`), no `None` transparency key.
- **Dependencies:** XPM parser and Qt format selection logic (`RGB32` vs `ARGB32`).
- **Integration role:** Auto test `transparentXPM()` loads this and asserts `QImage::Format_RGB32` (compared against `transparent.xpm` expecting ARGB32).
- **Risks:** Massive color table with tiny pixel payload is intentionally odd; format behavior could regress if transparency detection logic changes.
- **Study notes:** Not benchmark-listed, but important for format-classification correctness in the shared image corpus.

