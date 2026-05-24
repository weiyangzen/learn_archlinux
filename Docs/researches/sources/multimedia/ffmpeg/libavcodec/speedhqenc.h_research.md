# Research: sources/multimedia/ffmpeg/libavcodec/speedhqenc.h

Source group: `group-023381-53bccb5766eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/snow.h`
- **Purpose:** Core Snow codec shared definitions: codec context (`SnowContext`), block/subband/plane models, constants, and key inline prediction helpers.
- **Important symbols/config:** `BlockNode`, `SubBand`, `Plane`, `SnowContext`; limits like `MAX_REF_FRAMES`, `MAX_DECOMPOSITIONS`, `FRAC_BITS`; block flags `BLOCK_INTRA`/`BLOCK_OPT`; OBMC constants/tables (`ff_obmc_tab`).
- **Dependencies:** AVCodec/AVFrame types, range coder, DWT API (`snow_dwt.h`), HPEL/QPEL and `VideoDSP`.
- **Integration role:** Interface contract used by both `snowdec.c` and `snowenc.c`; inline routines (`pred_mv`, `add_yblock`, `predict_slice`, `set_blocks`) are the hot path glue between motion compensation and wavelet-domain reconstruction.
- **Risks:** Many assumptions are implicit (square chroma shifts, block depth bounds, stride safety); fixed-size buffers and bit-shift math are error-prone; heavy inlining complicates auditing/debugging.
- **Study notes:** Trace `add_yblock()` first to understand OBMC blending and decode/encode symmetry.

### `sources/multimedia/ffmpeg/libavcodec/snow_dwt.c`
- **Purpose:** Implements Snow’s wavelet pipeline: forward spatial DWT, inverse DWT (buffered/non-buffered), slice-buffer memory caching, and wavelet-based motion-estimation cost functions.
- **Important symbols/config:** `ff_spatial_dwt`, `ff_spatial_idwt[_buffered_*]`, `ff_slice_buffer_*`; 5/3 and 9/7 lifting paths; `w_c()` and `ff_w53_32_c`/`ff_w97_32_c`; `ff_dwt_init`.
- **Dependencies:** `snow_dwt.h`, `libavutil` alloc/assert/mirror helpers, ME compare context (`me_cmp.h`), optional x86 init.
- **Integration role:** Shared compute backend used by Snow encoder and decoder; buffered IDWT supports slice-wise reconstruction with reduced memory.
- **Risks:** Border mirroring + slice progression has many edge conditions; integer lifting/scaling must match encoder/decoder exactly; function-pointer DSP overrides can hide platform-specific divergences.
- **Study notes:** Compare `spatial_decompose*` vs `spatial_compose*` pairs to verify exact inverse behavior.

### `sources/multimedia/ffmpeg/libavcodec/snow_dwt.h`
- **Purpose:** Public/internal DWT header for Snow: types, constants, function declarations, and small inline helpers used by C and SIMD paths.
- **Important symbols/config:** `DWTELEM`/`IDWTELEM`, `DWTCompose`, `slice_buffer`, `SnowDWTContext` function pointers, `DWT_97`/`DWT_53`, lifting constants `W_*`.
- **Dependencies:** `libavutil/attributes.h`; forward declaration for `MPVEncContext`.
- **Integration role:** ABI/API bridge between Snow core, DWT C implementation, and arch-optimized implementations.
- **Risks:** Macro-based helpers and implicit assumptions (`line_num` validity, widths) can hide misuse; function pointer wiring must be initialized before use.
- **Study notes:** `slice_buffer_get_line` macro is central to buffered decode correctness/performance.

### `sources/multimedia/ffmpeg/libavcodec/snowdata.h`
- **Purpose:** Snow static data tables and globals: OBMC kernels, quant helper table, qexp lookup, and MV reference-scale matrix storage.
- **Important symbols/config:** `obmc32/16/8/4`, `ff_obmc_tab`, `ff_quant3bA`, `ff_qexp`, `ff_scale_mv_ref`.
- **Dependencies:** `snow.h`, alignment macro from `mem_internal.h`.
- **Integration role:** Read-only constants consumed in prediction, entropy contexts, and quantization/dequantization paths; `ff_scale_mv_ref` filled at runtime and then queried by `pred_mv`.
- **Risks:** Large hardcoded tables are fragile to accidental edits; runtime table initialization order matters for MV scaling.
- **Study notes:** OBMC tables are weighted blending kernels; comments include approximation error hints.

### `sources/multimedia/ffmpeg/libavcodec/snowdec.c`
- **Purpose:** Snow video decoder implementation: range-coded header/block/coefficient parsing, buffered subband reconstruction, IDWT, and motion-compensated output.
- **Important symbols/config:** `decode_header`, `decode_blocks`/`decode_q_branch`, `unpack_coeffs`, `decode_subband_slice_buffered`, `predict_slice_buffered`, `decode_frame`; motion-vector side-data export.
- **Dependencies:** `snow.h`, `snow_dwt.h`, range coder, AVCodec decode API.
- **Integration role:** Consumes Snow bitstream and produces `AVFrame`; orchestrates block tree + wavelet planes and maintains reference-frame state.
- **Risks:** Many malformed-stream checks but still dense integer/state logic; recursive block decode and slice state restoration are subtle; bytestream bounds and context adaptation errors can cascade quickly.
- **Study notes:** Start from `decode_frame()` control flow, then inspect per-plane slice loop (`mb_y`) where entropy decode, dequant, IDWT, and prediction interleave.

### `sources/multimedia/ffmpeg/libavcodec/snowenc.c`
- **Purpose:** Snow encoder implementation: motion estimation, block decision (intra/inter/split), wavelet transform, quantization, entropy coding, and rate-control integration.
- **Important symbols/config:** `SnowEncContext`; `encode_init`, `encode_frame`, `encode_q_branch`/`encode_q_branch2`, `iterative_me`, `quantize/dequantize`, `encode_subband_c0run`, `encode_header`; AVOptions (`motion_est`, `pred`, `memc_only`, etc.).
- **Dependencies:** Snow common/DWT, MPV ME/ratecontrol stack, qpel/hpel DSP, range coder.
- **Integration role:** Produces Snow packets and reconstructed refs; shares `SnowContext` layout with decoder for structural symmetry.
- **Risks:** Very complex RD+ME heuristics, recursive coding, and side effects on shared state; numerous legacy FIXME paths; high chance of regressions when touching entropy or block decision logic.
- **Study notes:** Distinguish two block paths: search (`encode_q_branch`) vs final emit (`encode_q_branch2`); then follow `redo_frame` path for scene-change and pass1 RC adjustments.

### `sources/multimedia/ffmpeg/libavcodec/sonic.c`
- **Purpose:** Sonic/SonicLS audio codec implementation (encoder+decoder in one file): predictor-based coding with range coder and optional lossy quantization.
- **Important symbols/config:** `SonicContext`; decorrelation modes (`MID_SIDE`, `LEFT_SIDE`, `RIGHT_SIDE`); `modified_levinson_durbin`, predictor init/update, `put_symbol/get_symbol`, `intlist_write/read`.
- **Dependencies:** FFmpeg audio codec API, bit/range coding helpers, Golomb headers (not heavily used in shown flow).
- **Integration role:** Registers `ff_sonic_decoder`, `ff_sonic_encoder`, `ff_sonic_ls_encoder`; handles extradata-driven format config and frame encode/decode.
- **Risks:** Experimental codec, limited channel support (`<=2`), many integer predictor operations with potential drift/overflow concerns, and weak bitstream extensibility.
- **Study notes:** Encoder and decoder mirror each other closely; verify transform order: decorrelation ↔ predictor ↔ quantization.

### `sources/multimedia/ffmpeg/libavcodec/sp5x.h`
- **Purpose:** Static JPEG marker/tables used to reconstruct SP5X/AMV payloads into a decodable JPEG-like stream.
- **Important symbols/config:** SOF/SOS/DQT/DHT byte arrays; `sp5x_qscale_five_quant_table`.
- **Dependencies:** `<stdint.h>` only.
- **Integration role:** Data-only include consumed by `sp5xdec.c`.
- **Risks:** Hardcoded tables/markers can be incompatible with variant bitstreams; comments indicate ambiguity (`21 vs 22 ?`) in SOF sampling.
- **Study notes:** This is compatibility scaffolding, not a full JPEG implementation.

### `sources/multimedia/ffmpeg/libavcodec/sp5xdec.c`
- **Purpose:** SP5X/AMV decoder shim that wraps raw camera payload with synthetic JPEG headers, then delegates to MJPEG decoder.
- **Important symbols/config:** `sp5x_decode_frame`; special AMV payload offset handling; byte-stuffing `0xFF -> 0xFF 0x00`.
- **Dependencies:** `mjpegdec.h`, `sp5x.h`, FFmpeg decode API, `av_mallocz`.
- **Integration role:** Thin translator layer between SP5X/AMV packet format and generic MJPEG decode path.
- **Risks:** Manual buffer assembly and offset assumptions (`i=14`, AMV `i=2`) are format-fragile; fixed extra allocation margin (`+1024`) is heuristic.
- **Study notes:** Good candidate for fuzz-focused tests due to ad-hoc repack logic.

### `sources/multimedia/ffmpeg/libavcodec/speedhq.c`
- **Purpose:** Shared SpeedHQ entropy tables (run/level and VLC) used by both encoder and decoder.
- **Important symbols/config:** `ff_speedhq_vlc_table`, `ff_speedhq_level`, `ff_speedhq_run`, `SPEEDHQ_RL_NB_ELEMS`.
- **Dependencies:** `speedhq.h`.
- **Integration role:** Central coding tables for AC coefficient entropy coding.
- **Risks:** Table mismatches would immediately break bitstream compatibility.
- **Study notes:** AC coding is MPEG-2-like but not identical; table correctness is critical.

### `sources/multimedia/ffmpeg/libavcodec/speedhq.h`
- **Purpose:** Common SpeedHQ declarations for shared entropy tables.
- **Important symbols/config:** externs for run/level/VLC tables; `SPEEDHQ_RL_NB_ELEMS`.
- **Dependencies:** visibility macros from `attributes_internal.h`.
- **Integration role:** Links `speedhq.c` data into `speedhqdec.c` and `speedhqenc.c`.
- **Risks:** Minimal; primarily ABI/visibility correctness.
- **Study notes:** Small but foundational include for table-driven entropy logic.

### `sources/multimedia/ffmpeg/libavcodec/speedhqdec.c`
- **Purpose:** NewTek SpeedHQ decoder: parses packet/slices, decodes DCT and optional alpha, supports progressive/interlaced field layouts, and multithreaded slice decode.
- **Important symbols/config:** `SHQContext`; `decode_dct_block`, `decode_alpha_block`, `decode_speedhq_field`, `speedhq_decode_frame`; codec-tag mapping (`SHQ0..SHQ9`) to subsampling/alpha mode.
- **Dependencies:** IDCT/BlockDSP, MPEG12 VLC/DC tables, `speedhq` shared tables, FF threading primitives.
- **Integration role:** Complete frame decoder for `AV_CODEC_ID_SPEEDHQ` with slice/frame threading support.
- **Risks:** Complex bounds logic (slice offsets, field offsets, border handling); little-endian bitreader plus custom VLCs is easy to desync; alpha paths add extra failure surface.
- **Study notes:** Understand packet layout first (`quality`, `second_field_offset`, per-slice 24-bit lengths), then study per-subsampling block traversal.

### `sources/multimedia/ffmpeg/libavcodec/speedhqenc.c`
- **Purpose:** SpeedHQ encoder built on MPV MPEG-style infrastructure with SpeedHQ-specific bitstream syntax (little-endian DC/AC coding and slice headers).
- **Important symbols/config:** `SpeedHQEncContext`; static init tables (`speedhq_*_uni`, `uni_speedhq_ac_vlc_len`); `speedhq_encode_picture_header`, `encode_block`, `ff_speedhq_end_slice`, `speedhq_encode_mb`.
- **Dependencies:** MPV encoder core, MPEG12 tables, SpeedHQ shared tables, `put_bits` LE.
- **Integration role:** Registers `ff_speedhq_encoder`; adapts generic macroblock encode flow to SpeedHQ coding rules and four-slice layout.
- **Risks:** Border handling marked incomplete (`width % 16` rejected); static table generation must stay in sync with decoder tables; DC difference sign convention is inverted vs many codecs.
- **Study notes:** Compare `encode_dc`/AC escape behavior with decoder’s `decode_dc_le` and RL handling for bit-exact reasoning.

### `sources/multimedia/ffmpeg/libavcodec/speedhqenc.h`
- **Purpose:** Small encoder helper header for SpeedHQ slice-row mapping and slice finalization declaration.
- **Important symbols/config:** `ff_speedhq_end_slice`, `ff_speedhq_mb_rows_in_slice`, `ff_speedhq_mb_y_order_to_mb`.
- **Dependencies:** forward `MPVEncContext`.
- **Integration role:** Utility logic used by MPV encode scheduling/order for SpeedHQ’s 4-slice structure.
- **Risks:** Off-by-one bugs here would scramble slice ordering/length patching.
- **Study notes:** Functions are simple but central to matching decoder slice traversal expectations.

