# Research: sources/multimedia/ffmpeg/libavcodec/jpegquanttables.h

Source group: `group-023347-2583bbbc44fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/jpeglsenc.c`
- **Purpose:** FFmpeg JPEG-LS encoder implementation (grayscale/RGB/BGR, 8/16-bit gray).
- **Important symbols/config:** `JPEGLSContext` (`pred`, `comps`, temp bit buffer); core coding paths `ls_encode_regular`, `ls_encode_runterm`, `ls_encode_run`, `ls_encode_line`; packet builder `encode_picture_ls`; codec option `pred` (`0..2`).
- **Dependencies:** `jpegls.h` state helpers (`ff_jpegls_*`), bit/byte writers, Golomb coding, `mjpeg.h` markers.
- **Integration role:** Registered as `ff_jpegls_encoder`; does full scan coding then writes JPEG-LS markers (SOI/SOF55/SOS/LSE/EOI), including `0xFF` escape packing.
- **Risks:** `pred` option naming is confusing (used as JPEG-LS `near` tolerance in bitstream/state); many manual size/bitcount paths can regress on overflow/edge dimensions.
- **Study notes:** Focus on run-vs-regular mode switching and the final escape-coding loop from temporary bitstream to output packet.

### `sources/multimedia/ffmpeg/libavcodec/jpegquanttables.c`
- **Purpose:** Defines standard JPEG quantization tables from spec K.1.
- **Important symbols/config:** `ff_mjpeg_std_luminance_quant_tbl[64]`, `ff_mjpeg_std_chrominance_quant_tbl[64]`.
- **Dependencies:** Declared by `jpegquanttables.h`.
- **Integration role:** Shared defaults for MJPEG/JPEG encoders/decoders that need baseline quant matrices.
- **Risks:** 8-bit-era defaults; misuse with nonstandard precision/quality logic can produce unexpected quality.
- **Study notes:** Data-only file; behavior is determined by callers’ scaling/reordering.

### `sources/multimedia/ffmpeg/libavcodec/jpegquanttables.h`
- **Purpose:** Public internal declarations for standard MJPEG quant tables.
- **Important symbols/config:** `extern` declarations for the two 64-entry tables, hidden visibility macros.
- **Dependencies:** `<stdint.h>`, `attributes_internal.h`.
- **Integration role:** Single source of declarations for table users.
- **Risks:** None beyond ABI/visibility mismatch if declarations diverge.
- **Study notes:** Keep in sync with `jpegquanttables.c`.

### `sources/multimedia/ffmpeg/libavcodec/jpegtables.c`
- **Purpose:** Translation unit that materializes JPEG Huffman tables by including `jpegtabs.h`.
- **Important symbols/config:** No functions; include side-effect defines globals.
- **Dependencies:** `jpegtabs.h`.
- **Integration role:** Provides one compiled object containing canonical MJPEG Huffman arrays.
- **Risks:** Pattern is fragile if header gets included elsewhere with definitions active.
- **Study notes:** This file exists mainly for build/link ownership of table symbols.

### `sources/multimedia/ffmpeg/libavcodec/jpegtables.h`
- **Purpose:** Declarations of JPEG/MJPEG standard Huffman table arrays.
- **Important symbols/config:** `ff_mjpeg_bits_dc_*`, `ff_mjpeg_val_*`, `ff_mjpeg_bits_ac_*`, `ff_mjpeg_val_ac_*`.
- **Dependencies:** `<stdint.h>`, visibility macros.
- **Integration role:** Consumer-facing declarations used by encoders/decoders.
- **Risks:** Declaration/definition drift would break decoding/encoding tables.
- **Study notes:** Acts as API front for data defined in `jpegtabs.h` (via `jpegtables.c`).

### `sources/multimedia/ffmpeg/libavcodec/jpegtabs.h`
- **Purpose:** Defines standard JPEG Huffman tables (spec K.3).
- **Important symbols/config:** Concrete array definitions for DC/AC luminance/chrominance codes/values.
- **Dependencies:** Includes `jpegtables.h`.
- **Integration role:** Static table source consumed by `jpegtables.c`.
- **Risks:** Header contains non-`static` definitions; accidental direct inclusion in multiple C files would duplicate symbols.
- **Study notes:** Comment explicitly says validity is for 8-bit precision tables.

### `sources/multimedia/ffmpeg/libavcodec/jpegxl.h`
- **Purpose:** Common JPEG XL constants/enums for parser/decoder code.
- **Important symbols/config:** Codestream/container signatures; enums for frame encoding/type, blend modes, extra channels, color space, WP/primaries/TRC.
- **Dependencies:** None beyond basic C.
- **Integration role:** Shared semantic constants across JPEG XL parsing modules.
- **Risks:** Enum values must track spec; wrong constants cause silent misparse.
- **Study notes:** TRC uses a special gamma flag bit (`1<<24`) convention used downstream.

### `sources/multimedia/ffmpeg/libavcodec/jpegxl_parse.c`
- **Purpose:** Parses JPEG XL codestream header and extracts metadata; also collects codestream bytes from ISOBMFF (`jxlc`/`jxlp`) boxes.
- **Important symbols/config:** `ff_jpegxl_parse_codestream_header`, `ff_jpegxl_collect_codestream_header`, helper decoders `jxl_u32/jxl_u64`, size/preview/extra-channel readers.
- **Dependencies:** `get_bits`, `bytestream`, `jpegxl.h`, `jpegxl_parse.h`.
- **Integration role:** Low-level metadata parser used by higher-level JPEG XL parser logic.
- **Risks:** Many variable-length fields and bounds checks; validate-level-dependent acceptance (`validate < 10`) can mask strictness assumptions.
- **Study notes:** Good entry points: size header parsing, color-encoding bundle, extension skipping, ISOBMFF chunk collection behavior.

### `sources/multimedia/ffmpeg/libavcodec/jpegxl_parse.h`
- **Purpose:** Declares JPEG XL metadata struct and parsing/collection APIs.
- **Important symbols/config:** `FFJXLMetadata` (dimensions, bit depth, alpha, animation offset/timebase, color descriptors).
- **Dependencies:** `AVRational`, `jpegxl.h`.
- **Integration role:** Interface contract between header parser and parser/decoder frontends.
- **Risks:** Struct field semantics must stay aligned with parser fill logic.
- **Study notes:** `animation_offset` is bit-offset within codestream header context.

### `sources/multimedia/ffmpeg/libavcodec/jpegxl_parser.c`
- **Purpose:** Full JPEG XL frame parser: AU boundary detection, container handling, entropy/table parsing, frame-header length computation, and parser-side metadata/pixfmt inference.
- **Important symbols/config:** `JXLParseContext`; entropy types (`JXLDistributionBundle`, `JXLEntropyDecoder`); main flows `try_parse`, `parse_frame_header`, `jpegxl_parse`.
- **Dependencies:** `jpegxl_parse.*`, `get_bits`, `vlc`, parser framework, FFmpeg color/pixfmt enums.
- **Integration role:** FFmpeg `FFCodecParser` for `AV_CODEC_ID_JPEGXL` / `_ANIM`, feeding demux/decode pipeline with framed packets and inferred stream properties.
- **Risks:** Very complex bitstream logic; CPU-heavy paths (TOC permutation entropy decode); boundary/overflow handling is critical.
- **Study notes:** Separate concerns: codestream header parse, optional ICC skip decode, then repeated frame-header size accumulation.

### `sources/multimedia/ffmpeg/libavcodec/jpegxs.h`
- **Purpose:** JPEG XS marker code definitions.
- **Important symbols/config:** `JPEGXS_MARKER_*` enum (SOC/EOC/PIH/CDT/etc.).
- **Dependencies:** None.
- **Integration role:** Shared constants for JPEG XS parser/decoder modules.
- **Risks:** Marker value mismatch would break sync/parsing.
- **Study notes:** Maps directly to codestream marker grammar.

### `sources/multimedia/ffmpeg/libavcodec/jpegxs_parser.c`
- **Purpose:** JPEG XS parser for frame boundary detection and lightweight header-derived stream info.
- **Important symbols/config:** `jpegxs_find_frame_end`, `jpegxs_parse_frame`, parser context with `eoc_found`.
- **Dependencies:** `bytestream`, `get_bits`, parser framework, `jpegxs.h`.
- **Integration role:** Produces packetized JPEG XS frames and sets `width/height/format` from PIH/CDT.
- **Risks:** EOC false-positive handling is heuristic; limited format mapping and strict assumptions (`components` 1 or 3).
- **Study notes:** CDT parsing drives pixel format inference via bit depth + chroma subsampling logs.

### `sources/multimedia/ffmpeg/libavcodec/jrevdct.c`
- **Purpose:** IJG-style integer inverse DCT implementations (8x8, 4x4, 2x2, 1x1) plus clamp helpers.
- **Important symbols/config:** `ff_j_rev_dct*`, many precomputed `FIX_*` constants, `PASS1_BITS`, `DESCALE`.
- **Dependencies:** `dct.h`, `idctdsp.h`, `intreadwrite`.
- **Integration role:** Software IDCT backend used by JPEG/MPEG-related decode paths and reference operations.
- **Risks:** Dense branchy math is hard to maintain; precision/overflow changes can introduce drift/artifacts.
- **Study notes:** Two-pass row/column structure with sparse AC short-circuiting is central optimization.

### `sources/multimedia/ffmpeg/libavcodec/jvdec.c`
- **Purpose:** Decoder for Bitmap Brothers JV paletted video.
- **Important symbols/config:** Block decoders `decode2x2/4x4/8x8`; `video_type` modes; palette conversion to ARGB.
- **Dependencies:** `BlockDSPContext`, `get_bits`, FFmpeg decode buffer APIs.
- **Integration role:** Produces `AV_PIX_FMT_PAL8` frames with optional palette updates.
- **Risks:** Bitstream-size assumptions in block traversal; unsupported frame types hard-fail.
- **Study notes:** Compression is hierarchical block coding with tiny mode fields per block.

### `sources/multimedia/ffmpeg/libavcodec/kbdwin.c`
- **Purpose:** Generates Kaiser-Bessel Derived windows (float and fixed-point).
- **Important symbols/config:** `kbd_window_init`, exported `ff_kbd_window_init` and `_fixed`; `FF_KBD_WINDOW_MAX` bound check.
- **Dependencies:** Bessel (`av_bessel_i0`), math helpers, assertions.
- **Integration role:** Utility used by audio codecs needing KBD windows (typically transform windows).
- **Risks:** Numeric behavior/rounding differences matter for bitexact paths.
- **Study notes:** Builds cumulative normalized window from Bessel samples, mirrored across `n`.

### `sources/multimedia/ffmpeg/libavcodec/kbdwin.h`
- **Purpose:** API for KBD window generation.
- **Important symbols/config:** `FF_KBD_WINDOW_MAX`, float/fixed init function prototypes.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared utility header for codec modules.
- **Risks:** Misread comment (“half window”) vs actual caller expectations can cause misuse.
- **Study notes:** Keep `n <= FF_KBD_WINDOW_MAX`.

### `sources/multimedia/ffmpeg/libavcodec/kgv1dec.c`
- **Purpose:** Kega Game Video (KGV1) decoder (RGB555).
- **Important symbols/config:** Dynamic `frame_buffer` + `last_frame_buffer`; mixed literal/copy/backref coding with optional previous-frame references.
- **Dependencies:** `intreadwrite`, `imgutils`, `av_memcpy_backptr`.
- **Integration role:** Stateful intra/inter decoding with frame-size embedded in packet.
- **Risks:** Complex bounds checks around copy ranges/offset tables; partial decode on malformed packets.
- **Study notes:** Width/height come from first two bytes as `(v+1)*8`; decoder reallocates on size change.

### `sources/multimedia/ffmpeg/libavcodec/kmvc.c`
- **Purpose:** Decoder for Karl Morton’s Video Codec (paletted, up to 320x200).
- **Important symbols/config:** `KMVC_*` flags/methods; recursive-ish block decode (`kmvc_decode_intra_8x8`, `kmvc_decode_inter_8x8`); palette update logic.
- **Dependencies:** `bytestream`, `decode.h`, `ff_copy_palette`.
- **Integration role:** Produces `PAL8` frames with motion/copy modes using previous frame buffer.
- **Risks:** Fixed internal stride 320/200 assumptions; many MV validity checks guard against OOB.
- **Study notes:** Header low nibble selects compression method; `blocksize==127` signals palette event path.

### `sources/multimedia/ffmpeg/libavcodec/lagarith.c`
- **Purpose:** Main Lagarith lossless decoder supporting multiple frame types (RGB/YUV/solid/alpha).
- **Important symbols/config:** Frame type enum, probability/VLC tables, arithmetic-plane decode (`lag_decode_arith_plane`), custom predictor logic.
- **Dependencies:** `lagarithrac.h`, `lossless_videodsp`, `thread` helpers.
- **Integration role:** Full codec implementation mapping bitstream modes to FFmpeg planar formats.
- **Risks:** Entropy/probability scaling and zero-run paths are brittle; malformed offsets can break per-plane decode.
- **Study notes:** Decode is bottom-up for some formats; post-process performs channel reconstruction/swaps for GBR output.

### `sources/multimedia/ffmpeg/libavcodec/lagarithrac.c`
- **Purpose:** Initializes Lagarith range coder state from bitstream/probability table.
- **Important symbols/config:** `ff_lag_rac_init` sets byte pointers, initial `low/range`, and `range_hash`.
- **Dependencies:** `get_bits`, `lagarithrac.h`.
- **Integration role:** Setup phase consumed by inline `lag_get_rac` decoder.
- **Risks:** Assumes alignment/bitstream layout conventions from legacy encoder.
- **Study notes:** `length` parameter is unused in init; decode safety relies on `overread` checks elsewhere.

### `sources/multimedia/ffmpeg/libavcodec/lagarithrac.h`
- **Purpose:** Range coder struct and inline decode operations for Lagarith.
- **Important symbols/config:** `lag_rac` fields (`low`, `range`, `prob`, `range_hash`, `overread`), `lag_rac_refill`, `lag_get_rac`.
- **Dependencies:** `intreadwrite`, `get_bits`.
- **Integration role:** Performance-critical entropy decode hot path used per pixel byte.
- **Risks:** Inline arithmetic is sensitive to overflow/order; overread handling must be policed by caller.
- **Study notes:** Fast path special-cases symbol `0`; symbol search uses hashed approximate index.

### `sources/multimedia/ffmpeg/libavcodec/latm_parser.c`
- **Purpose:** AAC LATM parser that finds frame boundaries using LATM sync+length.
- **Important symbols/config:** `LATM_HEADER/MASK/SIZE_MASK`, `latm_find_frame_end`, `LATMParseContext.count`.
- **Dependencies:** parser framework.
- **Integration role:** Packetizes LATM stream for decoder input.
- **Risks:** Relies on header size field correctness; sync false positives possible in noisy streams.
- **Study notes:** `count` tracks relative position since sync and converts 13-bit length to next-frame offset.

### `sources/multimedia/ffmpeg/libavcodec/lcevc.h`
- **Purpose:** LCEVC syntax constants (NAL types, payload types, chroma/depth enums).
- **Important symbols/config:** `LCEVC_*_NUT`, `LCEVC_PAYLOAD_TYPE_*`, sampling/depth enum values.
- **Dependencies:** None.
- **Integration role:** Shared by LCEVC parser/decoder/cbs logic.
- **Risks:** Must stay spec-aligned; wrong IDs break payload interpretation.
- **Study notes:** Enumerations map directly to ISO/IEC 23094-2 tables.

### `sources/multimedia/ffmpeg/libavcodec/lcevc_parse.h`
- **Purpose:** Helper for reading variable-length multi-byte integer (`get_mb`).
- **Important symbols/config:** `get_mb(GetBitContext*)` loops up to 10 bytes with MSB continuation.
- **Dependencies:** `get_bits`.
- **Integration role:** Used by LCEVC parser for payload size type 7.
- **Risks:** No explicit overflow signaling; caller must validate resulting size.
- **Study notes:** Encodes 7-bit chunks big-endian within the assembled value.

### `sources/multimedia/ffmpeg/libavcodec/lcevc_parser.c`
- **Purpose:** LCEVC bitstream parser: frame boundary detection, NAL splitting, and extraction of profile/level/format/dimensions.
- **Important symbols/config:** `LCEVCParserContext`; `lcevc_find_frame_end`; `parse_nal_unit(s)` for sequence/global config; Annex-B vs length-prefixed handling from extradata.
- **Dependencies:** `h2645_parse`, `lcevc_parse.h`, `lcevctab.h`, parser framework.
- **Integration role:** FFmpeg parser for `AV_CODEC_ID_LCEVC`, sets parser metadata before decode.
- **Risks:** `parse_nal_units` ignores return value of `parse_nal_unit`; payload type 6 returns `PATCHWELCOME`; partial syntax skip logic is brittle.
- **Study notes:** Resolution type `<63` uses lookup table; `63` path parses custom dimension fields after several conditional skips.

### `sources/multimedia/ffmpeg/libavcodec/lcevcdec.c`
- **Purpose:** Glue layer integrating external liblcevc decoder with FFmpeg frames/side data.
- **Important symbols/config:** Format mapping (`map_format`), send/receive pipeline (`lcevc_send_frame`, `generate_output`), lifecycle (`ff_lcevc_alloc`, `lcevc_init`, `ff_lcevc_process`).
- **Dependencies:** liblcevc API (`LCEVC_*`), FFmpeg CBS LCEVC parser, refstruct pools.
- **Integration role:** Post-process enhancement path using `AV_FRAME_DATA_LCEVC`; allocates external picture wrappers around FFmpeg planes.
- **Risks:** External-library error propagation; ownership/userdata cleanup correctness is critical; processing skipped if no side data or unknown format.
- **Study notes:** Uses cloned base frame as LCEVC picture user data, then restores props onto enhanced output.

### `sources/multimedia/ffmpeg/libavcodec/lcevcdec.h`
- **Purpose:** Public internal declarations for LCEVC integration context and APIs.
- **Important symbols/config:** `FFLCEVCContext`, `FFLCEVCFrame`, conditional `LCEVC_DecoderHandle` typedef when library absent.
- **Dependencies:** `config.h`, optional `<LCEVC/lcevc_dec.h>`.
- **Integration role:** Bridge header between generic decode pipeline and LCEVC helper implementation.
- **Risks:** Build-time ABI differences when `CONFIG_LIBLCEVC_DEC` toggles.
- **Study notes:** `frame_pool` ownership/reset lifecycle is central for safe reuse.

### `sources/multimedia/ffmpeg/libavcodec/lcevctab.c`
- **Purpose:** Static lookup tables for LCEVC resolution IDs and depth/chroma to `AVPixelFormat`.
- **Important symbols/config:** `ff_lcevc_resolution_type[63]`, `ff_lcevc_depth_type[4][4]`.
- **Dependencies:** `lcevc.h`, `lcevctab.h`.
- **Integration role:** Used by parser/decoder to derive dimensions/pixfmt from compact syntax fields.
- **Risks:** Table incompleteness/mismatch propagates wrong stream properties.
- **Study notes:** Only a subset of array entries are explicitly initialized; index 0 is `{0,0}` sentinel.

### `sources/multimedia/ffmpeg/libavcodec/lcevctab.h`
- **Purpose:** Declarations for LCEVC resolution/depth lookup tables.
- **Important symbols/config:** `struct FFLCEVCDim` extern array and `ff_lcevc_depth_type` extern.
- **Dependencies:** `pixfmt.h`, internal visibility macro usage (`EXTERN`).
- **Integration role:** Shared include for table consumers.
- **Risks:** Declaration form with inline struct typedef-like pattern can be easy to misuse in refactors.
- **Study notes:** Header-only declarations; semantics are defined entirely in `lcevctab.c`.

### `sources/multimedia/ffmpeg/libavcodec/lcl.h`
- **Purpose:** Constant definitions for LCL/MSZH/ZLIB-related legacy codec modes/flags.
- **Important symbols/config:** image types (`IMGTYPE_*`), compression ids (`COMP_*`, `CODEC_*`), frame flags.
- **Dependencies:** None.
- **Integration role:** Shared macro definitions for LCL family encoder/decoder modules.
- **Risks:** Macro namespace is broad and unscoped; easy collision if reused carelessly.
- **Study notes:** Pure definitions file; behavior lies in consumers not included here.

