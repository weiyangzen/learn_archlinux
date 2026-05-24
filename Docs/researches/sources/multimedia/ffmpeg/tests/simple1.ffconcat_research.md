# Research: sources/multimedia/ffmpeg/tests/simple1.ffconcat

Source group: `group-023628-880d46c03cf2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/tests/rotozoom.c`

- **Purpose**: Generates deterministic synthetic RGB frames from a 256x256 source image via rotating/zooming transform, then emits YUV420 test output through shared test utilities.
- **Important symbols/configuration**:
  - `FIXP`, `MY_PI`: fixed-point math constants (`16.16` style).
  - `int_pow`, `int_sin`: polynomial sine approximation without libm floats.
  - `tab_r/tab_g/tab_b[256*256]`: source texture planes loaded from input PNM-like data.
  - `h_cos[360]`, `h_sin[360]`: per-degree motion/scale table.
  - `ipol(...)`: bilinear interpolation with wrap-around (`& 255`) sampling.
  - `gen_image(num,w,h)`: per-frame rotozoom render.
- **Dependencies**:
  - Includes local `utils.c` directly for `put_pixel`, `pgmyuv_save`, globals (`rgb_tab`, `wrap`, `width`, `height`) and defaults.
  - Uses stdio/stdlib/inttypes only.
- **Integration role**: Standalone test generator used to create codec stress/input streams with predictable geometric motion and interpolation behavior.
- **Risks/quirks**:
  - Assumes 256x256 RGB input and minimally validates header (`fread(...,15)` only).
  - Uses `char line[...]` for binary pixel bytes; signedness may be platform-sensitive before assignment to `unsigned char`.
  - If `freopen` fails, treats output as directory prefix (`isdir=1`), which is unusual error signaling.
- **Study notes**:
  - Compare with `videogen.c`: both produce frame sequences but this one exercises interpolation/rotation path.
  - `ipol` arithmetic shifts (`>>8`, then `>>24`) encode fixed-point normalization; useful for bitexact-output reasoning.

---

## `sources/multimedia/ffmpeg/tests/simple1.ffconcat`

- **Purpose**: Minimal ffconcat script exercising repeated file entries plus `inpoint`/`outpoint` and packet metadata.
- **Important symbols/configuration**:
  - `ffconcat version 1.0` header required by concat demuxer.
  - `%SRCFILE%` placeholder used by test harness substitution.
  - One segment has `inpoint 00:00.80`; another has `inpoint/outpoint 00:00.20..00:00.40`.
  - `file_packet_meta dummy 1` tests packet-level metadata injection.
- **Dependencies**: Parsed by FFmpeg concat demuxer; relies on harness replacing `%SRCFILE%`.
- **Integration role**: Regression test vector for timeline cutting and metadata propagation across concatenated segments.
- **Risks/quirks**:
  - Time precision/parsing behavior can vary with demuxer changes; this file is sensitive to timestamp rounding regressions.
- **Study notes**:
  - Good baseline for validating concat edits because syntax is intentionally sparse.

---

## `sources/multimedia/ffmpeg/tests/simple2.ffconcat`

- **Purpose**: Expanded concat test including explicit stream mapping metadata and segment duration/inpoint/outpoint combinations.
- **Important symbols/configuration**:
  - `stream 0/1`, `exact_stream_id 257/256`: forces stream-ID matching behavior.
  - `stream_meta dummy 'this is stream X'`: stream-level metadata parsing.
  - Segment directives: full file, `duration 0.5`, `inpoint 00:02.20`, and clipped `00:01.80..00:02.00`.
- **Dependencies**: FFmpeg concat demuxer + test substitution of `%SRCFILE%`.
- **Integration role**: Validates stream declaration semantics and timestamp slicing in multi-entry concat scripts.
- **Risks/quirks**:
  - `exact_stream_id` assumptions may fail if source container stream IDs differ from expected test fixture.
- **Study notes**:
  - Complements `simple1.ffconcat` by stressing stream metadata path, not just temporal cutting.

---

## `sources/multimedia/ffmpeg/tests/test.ffmeta`

- **Purpose**: Metadata fixture for ffmetadata parser/serializer edge cases.
- **Important symbols/configuration**:
  - Header `;FFMETADATA1`.
  - Global tags include special characters and escaping: CSV/XML/JSON-like chars, escaped quotes.
  - Unicode content (`I ♥ Üñîçød€`, `E=mc²`) tests non-ASCII handling.
  - Two `[STREAM]` sections, including deliberate field/tag collision attempt (`duration_ts=field-and-tags-conflict-attempt`).
- **Dependencies**: FFmpeg metadata parser/muxer behavior.
- **Integration role**: Regression corpus for metadata round-trip, escaping, and stream-scoped tag parsing.
- **Risks/quirks**:
  - Encoding/locale handling can break comparisons if pipeline assumes strict ASCII.
  - Conflict-like keys may expose parser precedence ambiguities.
- **Study notes**:
  - Useful for checking whether reserved field names are protected from tag overwrite semantics.

---

## `sources/multimedia/ffmpeg/tests/tiny_psnr.c`

- **Purpose**: Small CLI tool computing PSNR/stddev/max-diff between two sample streams (integer and float sample modes), with optional alignment shift search.
- **Important symbols/configuration**:
  - Sample modes: `u8`, `s16`, `f32`, `f64` (`len` bytes).
  - `run_psnr(...)`: core loop, optional WAV header skip, shift/skip-byte support.
  - Integer math helpers: `log16`, `int_sqrt`, precomputed `exp16_table` for float-free PSNR path (`u8/s16`).
  - Output includes `stddev`, `PSNR`, `MAXDIFF`, `bytes`.
- **Dependencies**:
  - `libavutil/intfloat.h`, `libavutil/intreadwrite.h` for endian-safe float/double conversion.
  - stdlib/stdio/math headers.
- **Integration role**: Lightweight quality metric utility for FFmpeg tests and codec comparisons, especially where bitexact-ish deterministic reporting is desired.
- **Risks/quirks**:
  - WAV parsing is minimal (`data` chunk scan) and may not handle uncommon RIFF layouts robustly.
  - Return type/value mixing (`int` return for float-mode PSNR) is coarse.
  - For unknown `len`, code currently permits only `1..2` via numeric path despite named support for 4/8 through tokens.
- **Study notes**:
  - Shift search logic (`shift_first/shift_last`) intentionally biases to include negative shifts; check this when interpreting “best PSNR”.

---

## `sources/multimedia/ffmpeg/tests/tiny_ssim.c`

- **Purpose**: Computes per-frame and aggregate SSIM + PSNR for two raw YV12 streams using fast overlapped block approximation.
- **Important symbols/configuration**:
  - `BIT_DEPTH=8`, `PIXEL_MAX`.
  - Core kernels: `ssim_4x4x2_core`, `ssim_end1`, `ssim_end4`, `ssim_plane`.
  - Also computes `ssd_plane` and converts SSD to PSNR (`ssd_to_psnr`).
  - CLI: `tiny_ssim file1 file2 WxH [seek]`.
- **Dependencies**: std C libs (`math`, `stdio`, etc.); no FFmpeg-internal headers.
- **Integration role**: External-ish test utility for objective visual quality tracking in raw-video pipelines.
- **Risks/quirks**:
  - Assumes YV12 4:2:0 layout and even dimensions; no chroma-format negotiation.
  - Minimal error checking for allocations/file opens.
  - `ssim_plane` ignores `cnt` output (commented), so API looks partially legacy.
- **Study notes**:
  - Implementation emphasizes speed and deterministic block math over canonical Gaussian-window SSIM; results are approximation by design.

---

## `sources/multimedia/ffmpeg/tests/utils.c`

- **Purpose**: Shared helper module for test video generators: RGB buffer handling, RGB24→YUV420P conversion, and PGM/YUV emission.
- **Important symbols/configuration**:
  - Defaults: `DEFAULT_WIDTH=352`, `DEFAULT_HEIGHT=288`, `DEFAULT_NB_PICT=50`.
  - `rgb24_to_yuv420p(...)`: fixed-point conversion and 2x2 chroma subsampling.
  - `pgmyuv_save(...)`: writes luma then chroma (interleaved Cb/Cr for file mode, planar split for stdout mode).
  - Global state used by generators: `rgb_tab`, `width`, `height`, `wrap`; pixel write helper `put_pixel`.
- **Dependencies**: std C only.
- **Integration role**: Included directly by generators (`videogen.c`, `rotozoom.c`) to avoid separate linkage in tiny test programs.
- **Risks/quirks**:
  - Direct `#include "utils.c"` pattern can cause symbol duplication if combined incorrectly.
  - `err_if` exits process; no recovery path.
  - Output chroma ordering differs between named-file and stdout branches, which is intentional but easy to misuse.
- **Study notes**:
  - Central place to verify color-space math and output layout assumptions across multiple test generators.

---

## `sources/multimedia/ffmpeg/tests/videogen.c`

- **Purpose**: Produces synthetic moving test video (background gradients, noise patch, moving noisy objects) with integer-only math for bitexact reproducibility.
- **Important symbols/configuration**:
  - PRNG `myrnd(seed,n)` with deterministic seed progression.
  - Motion/noise constants: `NOISE_X/Y/W`, `NB_OBJS=10`, fixed-point `FRAC_BITS`.
  - `int_cos` approximation (`1 - x^2`) for cheap periodic motion.
  - `gen_image(...)` initializes objects on frame 0 then updates motion each frame.
  - CLI: `file|dir [w] [h]`; defaults from `utils.c`.
- **Dependencies**:
  - Includes `utils.c` for framebuffer/output helpers.
  - stdlib/stdint/stdio.
- **Integration role**: Core FFmpeg test pattern generator for codec testing, motion estimation stress, saturation/noise behavior checks.
- **Risks/quirks**:
  - If output path cannot be `freopen`’d, falls back to directory-output mode (same pattern as `rotozoom.c`).
  - No bounds clipping on object movement beyond `put_pixel` guard (off-frame writes dropped).
  - Approximate cosine is intentionally non-physical; motion is synthetic, not analytically sinusoidal.
- **Study notes**:
  - Designed to trigger multiple codec behaviors in one stream: smooth motion, sharp random noise, moving textured blocks.

