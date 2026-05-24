# Research: sources/multimedia/v4l-utils/lib/libv4lconvert/spca561-decompress.c

Source group: `group-026289-67eb52dbc60e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/lib/libv4lconvert/pac207.c`

- **Purpose**: Decodes PAC207 compressed Bayer rows into 8-bit Bayer output (`v4lconvert_decode_pac207`).
- **Important symbols/config**
  - `table[256]` + `init_pixart_decoder()`: precomputed variable-length code map (`is_abs`, `len`, `val`).
  - `pac_decompress_row(...)`: row-level decode with mode-dependent `step_size` / `abs_bits`.
  - Row headers: `0x0FF0` (raw row), `0x1EE1/0x2DD2/0x3CC3` (compressed variants), `0x4BB4` (repeat previous row).
  - `CLIP` clamps reconstructed pixel.
- **Dependencies / integration role**
  - Uses `libv4lconvert-priv.h` for logging (`V4LCONVERT_ERR`) and framework integration.
  - Feeds later Bayer demosaic/conversion stages by producing linear Bayer rows.
- **Risks**
  - Static decoder init flag/table marked “not threadsafe”.
  - Limited corruption handling: unknown row header aborts whole frame.
  - `0x4BB4` copies previous line via `outp - 2*width`; unsafe if first row malformed.
- **Study notes**
  - Bitstream is MSB-first via `getByte`.
  - First two pixels in compressed rows are literal, rest are deltas or truncated absolute values.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/rgbyuv.c`

- **Purpose**: Core pixel-format conversion hub among RGB/BGR/YUV packed/planar/greyscale and some 10/16-bit and HSV paths.
- **Important symbols/config**
  - Macros: `RGB2Y`, `RGB2UV`, `YUV2R/G/B`, `CLIP`.
  - Major APIs: `v4lconvert_*_to_*` for YUYV/UYVY/YVYU/NV12/NV16/RGB565/RGB24/RGB32/Y16/GREY/HSV.
  - `convert_packed_to_16bit(...)`: generic bit-unpack used by `y10b` converters.
  - `yvu` flag controls UV plane order (I420 vs YV12-like ordering).
- **Dependencies / integration role**
  - Uses `struct v4l2_format` geometry/stride; uses `v4lconvert_alloc_buffer` and OOM helpers for temporary unpacking.
  - This is the bridge between decoded camera-native formats and app-consumable RGB/YUV formats.
- **Risks**
  - Many routines assume even width/height for 4:2:0 logic.
  - Some conversions use fast approximate math (quality/perf tradeoff).
  - Multiple `*(unsigned short *)src` loads can be alignment/endianness sensitive on strict platforms.
- **Study notes**
  - Stride-aware loops are pervasive; correctness depends on `bytesperline/stride` consistency.
  - Good candidate for SIMD modernization; functionality is broad but repetitive.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/se401.c`

- **Purpose**: Decodes SE401 compressed frames to RGB24 (`v4lconvert_se401_to_rgb24`).
- **Important symbols/config**
  - `SE401_QUANT_FACT` must match driver operating mode high nibble.
  - `decode_JangGu(...)`: bitstate machine (`get_len`, `sign_bit`, `other_bits`) for entropy decode.
  - `wr_pixel(...)`: differential reconstruction; first 3 pixels/line absolute-ish, then relative to pixel `-3`.
- **Dependencies / integration role**
  - Uses `V4LCONVERT_ERR`; sets `errno = EIO` on failures.
  - Converts device-specific compressed transport into RGB stream for standard downstream handling.
- **Risks**
  - Strict packet framing assumptions (`info` field ordering: SOF/inter/EOF).
  - Hard fail on short packets/overflow; no concealment.
  - Tight coupling to quantization constant can break output if firmware mode diverges.
- **Study notes**
  - Decoder processes `pixels * 3` units, effectively handling RGB channel stream rather than luminance-only.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/sn9c10x.c`

- **Purpose**: Huffman-like decompression for SN9C10x Bayer-compressed frames.
- **Important symbols/config**
  - Static `table[256]` built by `sonix_decompress_init()` with `is_abs/len/val/unk`.
  - `unk` codes are skipped (likely mode-shift/control codes).
  - Reconstruction uses top/left predictors depending on border position.
- **Dependencies / integration role**
  - Produces Bayer byte stream expected by later color conversion/demosaic pipeline.
  - Integrated via `libv4lconvert-priv.h`.
- **Risks**
  - Static init table marked not thread-safe.
  - No explicit input-size bounds in decode loop; caller must guarantee valid buffer length.
  - Unknown control code semantics reduce confidence for edge firmware variants.
- **Study notes**
  - First two pixels of first two rows are raw 8-bit seeds for predictor startup.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/sn9c2028-decomp.c`

- **Purpose**: Decompresses SN9C2028 camera data to Bayer-like output with column-pair correction.
- **Important symbols/config**
  - Bit macros: `PEEK_BITS`, `EAT_BITS`, `PARSE_PIXEL`.
  - `PUT_PIXEL_PAIR`: writes `(c1val,c2val)` as 16-bit pair.
  - Strips 12-byte header (`src += 12`).
- **Dependencies / integration role**
  - Standalone decode routine invoked by libv4lconvert format dispatcher.
  - No external alloc/logging; expects destination buffer pre-sized.
- **Risks**
  - No explicit source length parameter, so no in-function bounds checks.
  - Cast write `*((unsigned short *)(dst + dst_index))` may be alignment/endianness sensitive.
- **Study notes**
  - Algorithm explicitly compensates for even/odd column reversal in compressed representation.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/sn9c20x.c`

- **Purpose**: Rearranges SN9C20x raw block layout into planar YUV420.
- **Important symbols/config**
  - `Y_coords_624x[128][2]`: maps 16x8 block-local Y positions.
  - `do_write_u/do_write_v` + function pointers switch UV order by `yvu`.
  - Block size logic: consumes 192-byte blocks (128Y + 32U + 32V).
- **Dependencies / integration role**
  - Converts transport block tiling to canonical I420/YV12 layout for generic consumers.
- **Risks**
  - `DO_SANITY_CHECKS` disabled by default; relies on valid width/height and block completeness.
  - Geometry assumptions tightly coupled to codec block structure.
- **Study notes**
  - Efficiently writes directly into output planes without intermediate buffers.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/spca501.c`

- **Purpose**: Converts several SPCA-family quirky YUV packings into YUV420.
- **Important symbols/config**
  - Functions for `spca501`, `spca505`, `spca508`, plus CIT/Konica/M420 special formats.
  - Uses wide XOR (`^ 0x8080808080808080ULL`) to remap signed chroma/luma range `[-128,127]` to `[0,255]`.
  - `yvu` toggles UV plane destination order.
- **Dependencies / integration role**
  - Pure format-shuffle/plane-split layer feeding standard conversion paths.
- **Risks**
  - Uses `unsigned long *` and 64-bit constants; assumes compatible word size/alignment/endianness behavior.
  - Even dimensions and expected block sizes are implicit assumptions.
- **Study notes**
  - File groups “funny yuv formats” beyond strict SPCA scope, acting as a normalization toolbox.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/spca561-decompress.c`

- **Purpose**: Full entropy/predictive decoder for SPCA561 compressed Bayer-like frames.
- **Important symbols/config**
  - Global decode state (`bit_bucket`, `input_ptr`) and many static lookup tables (`nbits_*`, `tab_*`, `a_curve`, `diff_encoding`, etc.).
  - `internal_spca561_decode(...)`: main adaptive decode with context model (`accum`, `i_hits`) and predictor corrections.
  - Public wrapper `v4lconvert_decode_spca561(...)` decodes into oversized temp buffer then crops borders.
- **Dependencies / integration role**
  - Called from libv4lconvert format handlers for SPCA561 compressed payloads.
- **Risks**
  - Marked non-reentrant; uses static mutable globals and static temp buffers.
  - Hardcoded `tmpbuf[650*490]` imposes implicit max-resolution constraints.
  - Very complex legacy algorithm; maintainability and auditability are difficult.
- **Study notes**
  - Decoder relies on synthetic border (`width+6`, offset +3) for predictor neighborhood safety.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/sq905c.c`

- **Purpose**: Two-stage SQ905C decompression into Bayer-like output.
- **Important symbols/config**
  - `sq905c_first_decompress(...)`: bit/nibble entropy expansion.
  - `sq905c_second_decompress(...)`: delta-table predictive reconstruction by color line context.
  - Input starts after 0x50-byte header.
- **Dependencies / integration role**
  - Uses dynamic temp buffers and feeds decompressed mosaic into subsequent processing.
- **Risks**
  - Caller `v4lconvert_decode_sq905c` ignores return codes from both stages; silent decode failures possible.
  - Width/height parity assumptions (`height/2`, `width/2`) not validated.
  - Multiple heap allocations per frame in second stage.
- **Study notes**
  - Maintains per-color previous-line state arrays (`templine_red/green/blue`) initialized to 0x80.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/stv0680.c`

- **Purpose**: Reorders STV0680 line data into standard RGGB Bayer byte order.
- **Important symbols/config**
  - `v4lconvert_decode_stv0680(...)` interleaves two half-line sources (`src1`, `src2`).
- **Dependencies / integration role**
  - Lightweight shuffle step before demosaic/conversion.
- **Risks**
  - Assumes `width` even and source layout exactly “RG half then GB half” per line.
  - No bounds checks.
- **Study notes**
  - Very simple deterministic mapping; low algorithmic risk compared to entropy decoders.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/tinyjpeg-internal.h`

- **Purpose**: Internal ABI for embedded tinyjpeg decoder implementation.
- **Important symbols/config**
  - Core structs: `huffman_table`, `component`, `jdec_private`.
  - Limits/constants: `HUFFMAN_HASH_NBITS=9`, `JPEG_MAX_WIDTH/HEIGHT=2048`, `COMPONENTS=3`.
  - Function pointer types for MCU decode and colorspace conversion.
- **Dependencies / integration role**
  - Shared private state contract for `tinyjpeg.c` and IDCT implementation (`tinyjpeg_idct_float`).
- **Risks**
  - Fixed max dimensions may reject larger inputs.
  - Internal structure is large and stateful; misuse can cause subtle decode errors.
- **Study notes**
  - Includes restart-marker and Pixart-specific fields, signaling support for non-standard JPEG camera streams.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/tinyjpeg.c`

- **Purpose**: Complete baseline JPEG decoder (with MJPEG/Pixart/planar variants) plus output conversion to RGB/BGR/GREY/YUV420P.
- **Important symbols/config**
  - Marker parsers: `parse_SOF/DQT/DHT/SOS/DRI`, `parse_JFIF`.
  - Huffman machinery: `build_huffman_table`, `get_next_huffman_code`, `process_Huffman_data_unit`.
  - MCU decode variants for sampling modes (1x1, 2x1, 1x2, 2x2), plus Pixart-specific path.
  - Colorspace converters (`YCrCB_to_*` families) and planar decode path (`tinyjpeg_decode_planar`).
  - Error handling via `setjmp/longjmp` and `error_string`.
- **Dependencies / integration role**
  - Depends on `tinyjpeg-internal.h`, `tinyjpeg.h`, and `v4lconvert_alloc_buffer`.
  - Provides JPEG decode backend used by libv4lconvert for MJPEG and vendor-specific JPEG-ish streams.
- **Risks**
  - Many assumptions: 8-bit precision, limited sampling combinations, dimensions multiple of 8/16.
  - Macro-heavy bitstream logic is performance-focused but harder to verify.
  - Pixart filtering/marker behavior is non-standard and fragile to format drift.
  - Uses longjmp for control flow; resource cleanup paths must stay carefully structured.
- **Study notes**
  - Strongly optimized for webcam-era constraints; modern hardening would target fuzzing, bounds audits, and sanitizer passes.

---

## `sources/multimedia/v4l-utils/lib/libv4lconvert/tinyjpeg.h`

- **Purpose**: Public tinyjpeg API surface used by libv4lconvert and potential external callers.
- **Important symbols/config**
  - Flags: `TINYJPEG_FLAGS_MJPEG_TABLE`, `TINYJPEG_FLAGS_PIXART_JPEG`, `TINYJPEG_FLAGS_PLANAR_JPEG`.
  - Output enum: `TINYJPEG_FMT_GREY/BGR24/RGB24/YUV420P`.
  - Lifecycle/API: `tinyjpeg_init/free/parse_header/decode/get_size/get_components/set_components/set_flags`.
- **Dependencies / integration role**
  - Declares opaque `struct jdec_private`; implementation hidden in `tinyjpeg.c`.
  - Defines integration contract for JPEG decode configuration and output retrieval.
- **Risks**
  - API exposes mutable component pointers via `set/get_components`; caller misuse can corrupt decode outputs.
  - Flag combinations can enable specialized paths with stricter format assumptions.
- **Study notes**
  - BSD-licensed component embedded within predominantly LGPL libv4lconvert codebase; licensing is intentionally mixed but explicit.

