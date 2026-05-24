# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qtbug13653-no_eoi.jpg

Source group: `group-016155-eb4e0daf88d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/kollada.png`
- **Purpose:** Baseline/real-world PNG decode sample.
- **Key format details:** PNG with `IHDR` + large `IDAT` stream; RGBA-style payload (color type suggests alpha present).
- **Dependencies:** Qt PNG reader path (`QImageReader` via PNG plugin/libpng integration).
- **Integration role:** Valid decode regression anchor for size/format handling and full-image decompression.
- **Risks/edge cases:** Large compressed payload exercises chunk parsing and decompression robustness.
- **Study note:** Good control file when comparing behavior against malformed PNG cases.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/longcomment.pgm`
- **Purpose:** PGM parser stress for long comment handling.
- **Key format details:** ASCII PGM (`P2`), many `#` comments including one very long line, image `24x7`, max value `15`.
- **Dependencies:** Qt PNM/PGM reader path.
- **Integration role:** Verifies tokenizer/comment skipping without truncation or mis-parse.
- **Risks/edge cases:** Long comment line can expose fixed-buffer/line-length assumptions.
- **Study note:** Useful for checking header parsing before pixel data begins.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/marble.xpm`
- **Purpose:** Large valid XPM sample.
- **Key format details:** `240x240`, `223` colors, `2` chars/pixel, very large color table + pixel body.
- **Dependencies:** Qt XPM parser.
- **Integration role:** Exercises high color-count symbol table and large text-based raster decode.
- **Risks/edge cases:** Memory/performance pressure in symbol lookup and row parsing.
- **Study note:** Good benchmark for XPM map construction correctness.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/namedcolors.xpm`
- **Purpose:** Named-color and multi-key color spec parsing test.
- **Key format details:** `8x8`, `3` colors, `1` char/pixel; color lines include keys like `c`, `g`, `g4`, `m` and named colors.
- **Dependencies:** Qt XPM color-spec parser.
- **Integration role:** Validates precedence/selection among XPM color keys and named color resolution.
- **Risks/edge cases:** Incorrect key precedence can map wrong colors.
- **Study note:** Small, deterministic file for focused color-token tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/negativeheight.bmp`
- **Purpose:** BMP top-down orientation handling test.
- **Key format details:** BMP with negative DIB height (top-down row order), 24-bit style payload.
- **Dependencies:** Qt BMP reader.
- **Integration role:** Confirms signed height interpretation and row-order logic.
- **Risks/edge cases:** Common bug is treating negative height as unsigned or flipping incorrectly.
- **Study note:** Pair with normal BMP to verify orientation-specific decode output.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/noclearcode.bmp`
- **Purpose:** Reference/output companion for `noclearcode.gif`.
- **Key format details:** Small indexed BMP representation of same image content.
- **Dependencies:** Qt BMP reader; test harness may use it as expected-image baseline.
- **Integration role:** Golden comparison target for GIF LZW edge-case decode.
- **Risks/edge cases:** If baseline mismatches palette/index interpretation, comparison can be misleading.
- **Study note:** Typically used alongside GIF regression for pixel-equivalence assertions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/noclearcode.gif`
- **Purpose:** GIF LZW edge-case regression (“no clear code” stream style).
- **Key format details:** GIF87a, minimal palette, compressed image data crafted for decoder corner behavior.
- **Dependencies:** Qt GIF reader/LZW decoder.
- **Integration role:** Guards against regressions in permissive/robust LZW stream handling.
- **Risks/edge cases:** Decoder state-machine bugs, out-of-bounds table growth, error-path differences.
- **Study note:** Compare output against `noclearcode.bmp` baseline.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/nontransparent.xpm`
- **Purpose:** XPM high-color-count, no-transparency case.
- **Key format details:** `8x8`, **`777`** colors, `2` chars/pixel; pixel rows all `Qt`, and no `None` transparency token.
- **Dependencies:** Qt XPM parser.
- **Integration role:** Stress-tests color-table loading and confirms opaque rendering path.
- **Risks/edge cases:** Large palette in tiny image can expose parser scaling bugs.
- **Study note:** Good for ensuring transparency is not inferred accidentally.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/oss-fuzz-23988.xpm`
- **Purpose:** Fuzz-found malformed XPM regression fixture.
- **Key format details:** Truncated/corrupt XPM declaration text.
- **Dependencies:** Qt XPM parser error handling.
- **Integration role:** Ensures parser rejects safely (no crash/hang) for known fuzz case.
- **Risks/edge cases:** Parser robustness, bounds checks, invalid token recovery.
- **Study note:** Negative test; expected outcome is controlled failure.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt-gif-anim.gif`
- **Purpose:** Animated GIF handling test.
- **Key format details:** GIF89a with `NETSCAPE2.0` application extension (looping), plus frame control/image blocks.
- **Dependencies:** Qt GIF animation/frame reader.
- **Integration role:** Verifies frame iteration, delays, loop extension support.
- **Risks/edge cases:** Frame disposal, timing, and loop count interpretation.
- **Study note:** Use with `qt-gif-noanim.gif` to isolate extension-dependent behavior.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt-gif-noanim.gif`
- **Purpose:** Non-loop/app-extension GIF variant.
- **Key format details:** Similar visual data to animated sample but without Netscape loop extension.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Confirms behavior when animation metadata/extensions are absent.
- **Risks/edge cases:** Misclassification as animated or incorrect frame playback defaults.
- **Study note:** Useful A/B with `qt-gif-anim.gif`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt.gif`
- **Purpose:** Main Qt-branded GIF sample used in decode tests.
- **Key format details:** GIF89a, large palette/indexed data, includes metadata/extensions.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Broad regression asset for standard GIF decoding/rendering.
- **Risks/edge cases:** Large palette + long compressed stream exercises memory and LZW decoding paths.
- **Study note:** Canonical “normal” GIF for comparison against malformed/fuzz fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt1.gif`
- **Purpose:** Frame/sample variant in Qt GIF sequence set.
- **Key format details:** GIF89a, same theme/palette family as `qt.gif`.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Multi-file corpus for repeated decode consistency checks.
- **Risks/edge cases:** Subtle per-file compression differences can expose state-reset bugs.
- **Study note:** Treat `qt1`–`qt8` as a grouped regression corpus.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt2.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Additional corpus diversity for decoder stability.
- **Risks/edge cases:** Parser must reset cleanly between many similar files.
- **Study note:** Good for batch-run reproducibility checks.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt3.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Same-family regression input to catch non-deterministic decode issues.
- **Risks/edge cases:** Rare code paths in LZW/extension handling may differ by stream layout.
- **Study note:** Keep in set-level coverage rather than single-file analysis.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt4.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Corpus extension for robust GIF test breadth.
- **Risks/edge cases:** Long compressed payload and many blocks can stress incremental readers.
- **Study note:** Useful in leak/ASAN runs due to repetitive decode patterns.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt5.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Additional regression diversity in same visual family.
- **Risks/edge cases:** Off-by-one block parsing and trailer handling.
- **Study note:** Include in “all GIF fixtures” smoke tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt6.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Stress for repeated decode and state cleanup.
- **Risks/edge cases:** Stateful decoder contamination across files.
- **Study note:** Best evaluated in batch with `qt1`–`qt8`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt7.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Same-series regression to widen compressed-stream patterns.
- **Risks/edge cases:** Minor stream differences may trigger distinct dictionary evolution.
- **Study note:** Good for fuzz-minimization comparisons against valid corpus.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qt8.gif`
- **Purpose:** Qt GIF sequence variant.
- **Key format details:** GIF89a indexed image.
- **Dependencies:** Qt GIF reader.
- **Integration role:** Completes sequence corpus for consistency checks.
- **Risks/edge cases:** End-of-stream/trailer correctness under large block chains.
- **Study note:** Keep as last-file sanity in sequence decode tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qtbug13653-no_eoi.jpg`
- **Purpose:** JPEG robustness regression for missing EOI marker (Qt bug 13653).
- **Key format details:** JPEG stream intentionally lacking terminal `EOI` (`FFD9`).
- **Dependencies:** Qt JPEG reader backend.
- **Integration role:** Confirms graceful handling of truncated/unterminated JPEG data.
- **Risks/edge cases:** Infinite read loops, partial decode corruption, inconsistent error signaling.
- **Study note:** Negative test; expected result is safe failure or controlled partial decode behavior per policy.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qticon16.png`
- **Purpose:** Small PNG icon decode baseline.
- **Key format details:** `16x16` RGBA PNG with embedded ICC profile chunk.
- **Dependencies:** Qt PNG + color profile handling path.
- **Integration role:** Verifies tiny-image decode and ICC metadata tolerance.
- **Risks/edge cases:** ICC parsing errors, color management fallback issues.
- **Study note:** Pair with `qticon16@2x.png` for DPI/size variant checks.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/qticon16@2x.png`
- **Purpose:** High-DPI companion icon sample.
- **Key format details:** `32x32` RGBA PNG (2x asset) with ICC profile chunk.
- **Dependencies:** Qt PNG + metadata path.
- **Integration role:** Ensures decode parity across size-scaled assets and naming conventions.
- **Risks/edge cases:** Asset-selection logic outside decoder may assume suffix semantics.
- **Study note:** Useful for verifying that image content decode is independent of filename DPI suffix.

