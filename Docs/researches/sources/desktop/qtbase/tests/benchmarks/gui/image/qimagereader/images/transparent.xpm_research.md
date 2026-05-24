# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/transparent.xpm

Source group: `group-016963-db75e63f9666`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/test.xpm`

- **Purpose:** Synthetic XPM fixture for decode benchmark paths; tests handling of a large, uniform image payload.
- **Important symbols/configuration:** `static char * test_xpm[]`; header is `256 256 1 1` (256x256, 1 color, 1 char/pixel); palette maps space (`" "`) to `grey`; all rows are spaces.
- **Dependencies:** Parsed by Qt’s XPM reader path used by `QImageReader` benchmarks.
- **Integration role:** Baseline “easy content, large text body” case to isolate parser/string-processing overhead from color complexity.
- **Risks:** Legacy non-`const` pointer type; fixture is visually trivial so it underrepresents real XPM complexity.
- **Study notes:** Useful control case when comparing against palette-heavy XPM assets (like `transparent.xpm`).

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/transparent.xpm`

- **Purpose:** Stress-style XPM fixture focused on palette size and transparency token handling.
- **Important symbols/configuration:** `static char *dummy[]`; header `8 8 777 2` (8x8, 777 colors, 2 chars/pixel); includes `#R c none` transparency; pixel rows use `Qt` with transparent corners (`#R...#R`).
- **Dependencies:** Qt XPM decoder and `QImageReader` format detection/alpha handling.
- **Integration role:** Exercises color-table parsing cost disproportionate to image dimensions; validates `none` transparency semantics.
- **Risks:** Highly synthetic (huge palette for tiny image); many palette entries appear unused; larger parse overhead can dominate benchmark timing.
- **Study notes:** Good for profiling parser startup/allocation behavior rather than raster complexity.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/trolltech.gif`

- **Purpose:** GIF fixture for benchmark coverage of GIF decoding (likely animated path).
- **Important symbols/configuration:** Starts with `GIF89a`; contains `NETSCAPE2.0` application extension (looping animation marker); repeated graphic-control/image blocks indicate multi-frame content.
- **Dependencies:** Qt GIF handler used via `QImageReader`.
- **Integration role:** Provides realistic compressed binary workload vs text-based XPM fixtures; likely used to benchmark frame decode and stream parsing behavior.
- **Risks:** Binary blob is hard to diff/review manually; benchmark outcomes may vary with GIF plugin/build configuration.
- **Study notes:** If deeper analysis is needed, inspect frame count/disposal/transparency with a GIF inspection tool.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/tst7.bmp`

- **Purpose:** BMP fixture for indexed-color decode benchmarking.
- **Important symbols/configuration:** `BM` signature; DIB header size `40`; dimensions `31x31`; bit depth `4` (indexed/paletted); uncompressed (`BI_RGB` implied).
- **Dependencies:** Qt BMP reader path through `QImageReader`.
- **Integration role:** Covers palette-indexed BMP parsing, row alignment/padding behavior, and odd-size dimensions (31x31).
- **Risks:** Binary test image is opaque to review; palette/index interpretation bugs can be subtle.
- **Study notes:** Good companion to `tst7.png` for cross-format output consistency checks.

## `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/tst7.png`

- **Purpose:** PNG fixture for compressed RGBA decode benchmarking.
- **Important symbols/configuration:** PNG signature; `IHDR` shows `31x31`, bit depth `8`, color type `6` (RGBA); includes `pHYs` chunk.
- **Dependencies:** Qt PNG handler and `QImageReader`.
- **Integration role:** Provides a compact alpha-capable raster case in a common compressed format; likely paired with other formats for comparative benchmark coverage.
- **Risks:** Small asset may emphasize fixed decoder overhead more than steady-state throughput.
- **Study notes:** Compare visual/pixel output and decode timing against `tst7.bmp` to separate format overhead from geometry effects.

