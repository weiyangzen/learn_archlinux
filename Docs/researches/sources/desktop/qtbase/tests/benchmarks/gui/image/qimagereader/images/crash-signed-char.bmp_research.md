# Research: sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/crash-signed-char.bmp

Source group: `group-016960-da0672a5d947`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/colorful.bmp`
- **Purpose:** Likely a valid, palette-based BMP benchmark asset for normal decode paths.
- **Important symbols/config:** `BM` header; DIB header indicates ~`320x240`, `8bpp` indexed color with palette entries.
- **Dependencies:** BMP handler in Qt image stack (`QImageReader` + BMP plugin/handler).
- **Integration role:** Baseline “non-corrupt BMP” for timing/throughput and color-table decode behavior.
- **Risks:** Palette indexing and row-stride handling bugs can skew benchmark or produce subtle color mismatch.
- **Study notes:** Verify exact DIB variant and palette size via `file`/`identify`/hex dump if needed.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt-colors.xpm`
- **Purpose:** Corrupt XPM input focused on color-table parsing robustness.
- **Important symbols/config:** `static const char *marble_xpm[]`; declares `240x240`, `223` colors, `2` chars/pixel; table appears incomplete/inconsistent in snippet.
- **Dependencies:** XPM parser path used by `QImageReader`.
- **Integration role:** Negative test/benchmark input for malformed color definitions.
- **Risks:** Bad token-to-color mapping may trigger fallback paths, parse errors, or boundary bugs.
- **Study notes:** Check whether corruption is missing colors, invalid keys, or truncated array termination.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt-pixels.xpm`
- **Purpose:** Corrupt XPM input targeting pixel-row validation.
- **Important symbols/config:** Declares `256 256 1 1`; pixel rows shown with mismatched lengths/count (and likely far fewer than 256 rows).
- **Dependencies:** XPM loader.
- **Integration role:** Exercises malformed pixel-matrix handling.
- **Risks:** Row-length/count mismatches are classic OOB/read-overrun vectors if validation is weak.
- **Study notes:** Confirm exact expected/actual row counts and whether parser rejects early.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt.bmp`
- **Purpose:** Truncated/malformed BMP sample.
- **Important symbols/config:** Starts with `BM` and partial BMP metadata but clearly cut off.
- **Dependencies:** BMP decoder path.
- **Integration role:** Measures error-path handling/perf for invalid BMP.
- **Risks:** Partial headers/palette can expose unchecked offsets or integer math issues.
- **Study notes:** Confirm truncation point (header vs palette vs pixel data).

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt.gif`
- **Purpose:** Corrupt GIF sample for robustness testing.
- **Important symbols/config:** `GIF87a` header with large canvas and long data stream; file name indicates intentional corruption despite substantial payload.
- **Dependencies:** GIF handler (LZW decode path).
- **Integration role:** Negative-case GIF decode benchmark.
- **Risks:** LZW stream corruption and block-chain inconsistencies can stress decoder safety checks.
- **Study notes:** Validate whether corruption is in image data, block terminators, or metadata structure.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt.jpg`
- **Purpose:** Minimal/truncated JPEG corruption case.
- **Important symbols/config:** Begins with JPEG/JFIF markers (`FF D8 FF E0 ... JFIF`) but appears extremely short.
- **Dependencies:** JPEG handler (libjpeg-backed path in Qt builds that enable it).
- **Integration role:** Quick failure-path test for malformed JPEG.
- **Risks:** Marker parsing on incomplete buffers must fail safely without stale state.
- **Study notes:** Good candidate for “header-only” failure timing.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt.png`
- **Purpose:** Corrupt PNG sample.
- **Important symbols/config:** PNG signature + `IHDR` (`320x240`, RGBA8) visible; corruption likely chunk payload/CRC/length-level.
- **Dependencies:** PNG handler (typically libpng-backed).
- **Integration role:** PNG negative decode case in benchmark set.
- **Risks:** Chunk validation and decompression error handling must be strict.
- **Study notes:** Check chunk CRC/length integrity to classify corruption type.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/corrupt.xbm`
- **Purpose:** Corrupt XBM sample (C-source bitmap format).
- **Important symbols/config:** `noname_width 271`, `noname_height 273`, but bit array shown is far too short.
- **Dependencies:** XBM parser.
- **Integration role:** Tests parser behavior on under-sized bit arrays.
- **Risks:** Underflow/EOF handling in ASCII-hex token consumption.
- **Study notes:** Compare required bytes (`ceil(271/8)*273`) vs provided count.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/crash-signed-char.bmp`
- **Purpose:** Crafted BMP to reproduce signed/unsigned char crash regressions.
- **Important symbols/config:** BMP with atypical palette/data patterns; name explicitly signals signed-char edge case.
- **Dependencies:** BMP decode internals (palette index, RLE/index math, byte promotion rules).
- **Integration role:** Regression guard for historical crash class.
- **Risks:** `char` signedness differences across platforms/compilers can reintroduce UB/out-of-range indexing.
- **Study notes:** Prioritize code paths where byte values are cast through `char` before indexing.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/earth.gif`
- **Purpose:** Large valid GIF baseline.
- **Important symbols/config:** `GIF87a` with full global palette and substantial LZW payload.
- **Dependencies:** GIF decoder.
- **Integration role:** “Good” GIF counterpart to corrupt GIF for perf/behavior comparison.
- **Risks:** Large palette/LZW workloads can hide perf cliffs in benchmark interpretation.
- **Study notes:** Useful control sample for error-vs-success timing deltas.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/font.bmp`
- **Purpose:** Small BMP targeting low-bit-depth decoding.
- **Important symbols/config:** `BM`; appears `4bpp` indexed image with compact dimensions and tiny palette.
- **Dependencies:** BMP indexed-color decode path.
- **Integration role:** Exercises nibble unpacking/palette lookup behavior.
- **Risks:** 4bpp nibble ordering and row padding bugs are common.
- **Study notes:** Validate expected glyph/pattern rendering against known output.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/gnus.xbm`
- **Purpose:** Large valid XBM sample.
- **Important symbols/config:** `noname_width 271`, `noname_height 273`, long `noname_bits[]` bitmap array.
- **Dependencies:** XBM parser.
- **Integration role:** Success-path XBM benchmark/control image.
- **Risks:** Large ASCII bitmap parsing can be CPU-heavy; affects benchmark comparability.
- **Study notes:** Pair with `corrupt.xbm` for parser robustness/perf contrast.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/image.pbm`
- **Purpose:** Minimal valid PBM (Netpbm ASCII monochrome) fixture.
- **Important symbols/config:** `P1`, `16x6`, explicit `0/1` matrix.
- **Dependencies:** PNM/PBM parser path.
- **Integration role:** Small deterministic sanity fixture.
- **Risks:** Mostly low risk; useful for parser regressions in whitespace/token reading.
- **Study notes:** Good “known-output” reference image.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/image.pgm`
- **Purpose:** Minimal valid PGM grayscale fixture.
- **Important symbols/config:** `P2`, `24x7`, max value `15`, structured grayscale blocks.
- **Dependencies:** PNM/PGM parser.
- **Integration role:** Deterministic grayscale decode sample.
- **Risks:** Maxval scaling logic (non-255 max) is a common subtle bug source.
- **Study notes:** Verify grayscale normalization behavior in reader output.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/image.png`
- **Purpose:** Small valid PNG control image.
- **Important symbols/config:** PNG signature, `IHDR` `22x22` RGBA8, `gAMA`, `tEXt Software=Adobe ImageReady`.
- **Dependencies:** PNG decoder.
- **Integration role:** Baseline PNG success case with metadata chunk presence.
- **Risks:** Metadata chunk handling can affect parsing overhead in microbenchmarks.
- **Study notes:** Useful for checking metadata-preserving vs decode-only paths.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/image.ppm`
- **Purpose:** Minimal valid PPM color fixture.
- **Important symbols/config:** `P3`, `4x4`, max `15`, explicit RGB triples.
- **Dependencies:** PNM/PPM parser.
- **Integration role:** Tiny deterministic RGB parse test.
- **Risks:** Token parsing and maxval scaling consistency.
- **Study notes:** Good for exact pixel-value assertions.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/kollada-noext`
- **Purpose:** Valid PNG payload without extension (format sniffing test).
- **Important symbols/config:** PNG signature and chunks present; filename intentionally lacks suffix.
- **Dependencies:** `QImageReader` auto-detection by content (magic bytes), not extension.
- **Integration role:** Verifies extension-independent format detection in benchmarks/tests.
- **Risks:** Reader-selection regressions if detection relies too heavily on suffix.
- **Study notes:** Compare behavior with `kollada.png` for identical-content differential.

### `sources/desktop/qtbase/tests/benchmarks/gui/image/qimagereader/images/kollada.png`
- **Purpose:** Extension-bearing counterpart to `kollada-noext`.
- **Important symbols/config:** Same PNG structure/payload style (`IHDR` ~`320x240`, RGBA8) as no-extension variant.
- **Dependencies:** PNG decoder + suffix-based hinting path.
- **Integration role:** Control case for extension-assisted format resolution.
- **Risks:** Divergent code path between sniffing vs hinted loading can produce inconsistent timing/errors.
- **Study notes:** Strong candidate for A/B benchmark of suffix hint impact on reader init.

