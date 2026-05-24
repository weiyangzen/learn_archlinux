# Research: sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt-pixel-count.xpm

Source group: `group-016154-b21601047047`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/colorful.bmp`
- **Purpose:** Known-good BMP fixture for positive decode/render checks.
- **Key format/config:** `BM` header; appears to be paletted (`8bpp`) with a full color table and large pixel payload.
- **Dependencies:** Qt BMP image plugin via `QImageReader`.
- **Integration role:** Baseline reference against malformed BMP inputs (notably `corrupt.bmp`).
- **Risks:** Palette/stride interpretation differences across decoders can hide regressions.
- **Study notes:** Useful as a “control” sample when validating BMP error handling tests.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt-colors.xpm`
- **Purpose:** Negative XPM fixture targeting color-definition parsing.
- **Key format/config:** `static const char *marble_xpm[]`; header says `240x240`, `223` colors, `2` chars/pixel; color/pixel data is clearly incomplete/corrupt.
- **Dependencies:** Qt XPM reader.
- **Integration role:** Ensures parser rejects malformed/incomplete color tables safely.
- **Risks:** Undefined color symbol handling can trigger OOB lookups if not guarded.
- **Study notes:** Good for checking “unknown symbol” and premature-EOF paths.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt-pixel-count.xpm`
- **Purpose:** XPM header numeric validation test.
- **Key format/config:** Header line `"2 2 2 -2"` has invalid negative `chars_per_pixel`.
- **Dependencies:** Qt XPM reader integer parsing.
- **Integration role:** Verifies strict header validation and failure without crash.
- **Risks:** Signed/unsigned conversion bugs in header parsing.
- **Study notes:** Minimal repro fixture for malformed header fields.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt-pixels.xpm`
- **Purpose:** XPM pixel-matrix structure corruption test.
- **Key format/config:** Declares `256x256 1 1`; pixel rows are inconsistent in length/count.
- **Dependencies:** Qt XPM row decoder.
- **Integration role:** Tests mismatch handling between declared dimensions and actual rows.
- **Risks:** Row-length trust can cause buffer overruns.
- **Study notes:** Useful for fuzz-like row/column boundary assertions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.bmp`
- **Purpose:** Truncated BMP negative fixture.
- **Key format/config:** Starts as normal BMP but file ends very early.
- **Dependencies:** Qt BMP reader stream/bounds checks.
- **Integration role:** Ensures graceful failure on short reads.
- **Risks:** Partial-header acceptance leading to invalid offset/palette reads.
- **Study notes:** Pair with `colorful.bmp` to isolate truncation behavior.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.gif`
- **Purpose:** Corrupted GIF fixture for decoder robustness.
- **Key format/config:** `GIF87a` with substantial payload that appears malformed for expected structure.
- **Dependencies:** Qt GIF handler.
- **Integration role:** Negative path for LZW/frame parsing error handling.
- **Risks:** Decoder state-machine desync and OOB decode tables.
- **Study notes:** Compare behavior with valid GIF fixtures (`earth.gif`, `four-frames.gif`).

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.jpg`
- **Purpose:** Truncated JPEG fixture.
- **Key format/config:** Only initial `JFIF` bytes are present.
- **Dependencies:** Qt JPEG plugin/libjpeg error propagation.
- **Integration role:** Verifies early reject of incomplete JPEG streams.
- **Risks:** Weak EOI/segment validation can lead to undefined reads.
- **Study notes:** Minimal input for “header-only JPEG” failure path.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.png`
- **Purpose:** Corrupted/truncated PNG negative sample.
- **Key format/config:** PNG signature + basic chunks shown, but data is not a normal complete image stream.
- **Dependencies:** Qt PNG plugin/libpng validation.
- **Integration role:** Tests CRC/chunk-length/IDAT robustness.
- **Risks:** Chunk-length trust and incomplete-IDAT handling.
- **Study notes:** Good for asserting clean error reporting from libpng-backed reader.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.svg`
- **Purpose:** Malformed SVG fixture.
- **Key format/config:** XML/SVG document is cut off mid-element (`namedview` section).
- **Dependencies:** Qt SVG parser/renderer.
- **Integration role:** Ensures XML parse failure is handled non-fatally.
- **Risks:** Partial DOM construction and null-node access.
- **Study notes:** Useful for parser error-surface checks distinct from raster codecs.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.svgz`
- **Purpose:** Compressed SVG (`.svgz`) corruption test.
- **Key format/config:** Gzip-wrapped SVG payload; intended malformed/invalid content path.
- **Dependencies:** Decompression + SVG parsing stack.
- **Integration role:** Validates chained failure handling (inflate + parse).
- **Risks:** Inflate boundary handling and parser invocation on partial buffers.
- **Study notes:** Important for multi-stage decoder resilience.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt.xbm`
- **Purpose:** Truncated XBM fixture.
- **Key format/config:** Declares `271x273` but provides only a tiny byte array.
- **Dependencies:** Qt XBM parser.
- **Integration role:** Confirms declared-size vs provided-data checks.
- **Risks:** Bit-array overread if decoder trusts dimensions.
- **Study notes:** Direct boundary-check test for monochrome bitmap loaders.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/corrupt_clut.bmp`
- **Purpose:** BMP color-table/CLUT corruption fixture.
- **Key format/config:** BMP-like structure with unusual table/metadata bytes.
- **Dependencies:** Qt BMP palette handling.
- **Integration role:** Exercises palette/index validation under malformed CLUT data.
- **Risks:** Invalid palette size/index mapping causing OOB reads.
- **Study notes:** Targeted at palette logic, not just file truncation.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/crash-signed-char.bmp`
- **Purpose:** Regression fixture for signedness-related BMP crash.
- **Key format/config:** Large 8-bit BMP-style data with crafted byte values likely stressing signed `char` assumptions.
- **Dependencies:** Qt BMP decoder internals (index math, RLE/palette paths).
- **Integration role:** Guards against reintroduction of signed-char indexing bugs.
- **Risks:** Negative index / sign-extension in table access.
- **Study notes:** High-value security/stability regression artifact.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/earth.gif`
- **Purpose:** Valid GIF sample for positive decoding.
- **Key format/config:** `GIF87a` with full palette/image payload.
- **Dependencies:** Qt GIF decoder.
- **Integration role:** Baseline functional fixture vs corrupt GIF inputs.
- **Risks:** Large legacy GIFs can expose timing/palette edge behavior.
- **Study notes:** Good comparator for animation/frame integrity checks.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/endless-anim.gif`
- **Purpose:** Animation-loop behavior fixture.
- **Key format/config:** `GIF89a`; includes `NETSCAPE2.0` extension with loop count `0` (infinite loop).
- **Dependencies:** GIF animation extension parsing.
- **Integration role:** Verifies loop metadata handling and frame iteration behavior.
- **Risks:** Endless-loop metadata can cause UI/test hangs if playback control is wrong.
- **Study notes:** Useful for distinguishing decode success from playback policy.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/font.bmp`
- **Purpose:** Small indexed BMP fixture (glyph-like pattern).
- **Key format/config:** BMP with compact dimensions and low bit depth (palette-based).
- **Dependencies:** Qt BMP low-bpp decode path.
- **Integration role:** Tests small/packed bitmap decoding.
- **Risks:** Packed nibble/bit unpacking regressions.
- **Study notes:** Complementary to large 8bpp BMP fixtures.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/four-frames.gif`
- **Purpose:** Multi-frame GIF timing/frame-order fixture.
- **Key format/config:** `GIF89a`, `64x64`, four image blocks with per-frame graphic control extensions.
- **Dependencies:** GIF frame decoder + delay/disposal handling.
- **Integration role:** Confirms frame count/order and animated read semantics.
- **Risks:** Incorrect frame delay/disposal interpretation.
- **Study notes:** Strong fixture for animated reader API expectations.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/gnus.xbm`
- **Purpose:** Large valid XBM sample.
- **Key format/config:** `#define noname_width 271`, `noname_height 273`, long `noname_bits[]`.
- **Dependencies:** Qt XBM parser/bit unpacker.
- **Integration role:** Positive-control XBM baseline.
- **Risks:** Bit-order assumptions and large monochrome allocation behavior.
- **Study notes:** Pairs naturally with `corrupt.xbm`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/image.pbm`
- **Purpose:** PBM ASCII format parsing fixture.
- **Key format/config:** `P1`, declared `16 6`; pixel tokens are irregularly grouped (`10`, `000`, etc.) but whitespace-delimited.
- **Dependencies:** Netpbm ASCII token parser.
- **Integration role:** Tests tolerant tokenization/whitespace handling.
- **Risks:** Parsers that require single-digit tokens may mis-handle this.
- **Study notes:** Good input for strict-vs-lenient PBM parser behavior.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/image.pgm`
- **Purpose:** Valid grayscale Netpbm fixture.
- **Key format/config:** `P2`, `24x7`, max value `15`, structured grayscale pattern.
- **Dependencies:** Netpbm PGM ASCII reader.
- **Integration role:** Positive baseline for grayscale loading.
- **Risks:** Maxval scaling logic regressions.
- **Study notes:** Easy visual sanity-check pattern.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/image.png`
- **Purpose:** Valid PNG positive-control fixture.
- **Key format/config:** PNG with `IHDR` showing small RGBA image (`0x16 x 0x16`), includes text metadata chunk.
- **Dependencies:** Qt PNG/libpng decode path.
- **Integration role:** Baseline PNG correctness and metadata tolerance.
- **Risks:** Gamma/text-chunk handling differences across versions.
- **Study notes:** Useful control vs `corrupt.png`.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/image.ppm`
- **Purpose:** Valid RGB Netpbm fixture.
- **Key format/config:** `P3`, `4x4`, max `15`, sparse color pattern.
- **Dependencies:** Netpbm PPM ASCII parser.
- **Integration role:** Positive test for RGB ASCII Netpbm loading.
- **Risks:** Channel scaling and token read-order bugs.
- **Study notes:** Small deterministic matrix, ideal for exact pixel assertions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/image16.pgm`
- **Purpose:** 16-bit grayscale Netpbm fixture.
- **Key format/config:** `P2`, `16x16`, max `65535`; includes multiple intensity bands (`0`, `32767`, `65535`).
- **Dependencies:** High-bit-depth PGM parsing and scaling.
- **Integration role:** Verifies 16bpc handling rather than 8-bit-only behavior.
- **Risks:** Truncation/clamping/endianness assumptions in conversion to internal formats.
- **Study notes:** Good regression input for HDR/16-bit grayscale support.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/kollada-16bpc.png`
- **Purpose:** High bit-depth PNG fixture (likely from “Kollada” sample set).
- **Key format/config:** PNG `IHDR` indicates `16-bit` RGBA (`bit depth 16`, color type 6), includes EXIF/raw profile metadata.
- **Dependencies:** 16bpc PNG decode path in libpng/Qt.
- **Integration role:** Exercises high-precision channel decode and metadata coexistence.
- **Risks:** Down-conversion bugs and memory/stride mistakes at 16bpc.
- **Study notes:** Critical fixture for non-8bit PNG regressions.

### FILE: `sources/desktop/qtbase/tests/auto/gui/image/qimagereader/images/kollada-noext`
- **Purpose:** Extension-less image sniffing fixture.
- **Key format/config:** Content starts with PNG signature/chunks but filename has no extension.
- **Dependencies:** `QImageReader` format auto-detection (magic bytes) vs extension-based detection.
- **Integration role:** Verifies codec selection by content, not suffix.
- **Risks:** Incorrect MIME sniffing fallback.
- **Study notes:** Strong integration test for format probing logic.

