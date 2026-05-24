# Research: sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_common_tablegen.h

Source group: `group-023360-c09298acaf3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_common.c`
- **Purpose:** Central shared tables/init for MPEG audio decode (especially Layer III Huffman/scalefactor/band layout helpers).
- **Important symbols/config:** `ff_huff_vlc`, `ff_huff_quad_vlc`, `ff_slen_table`, `ff_lsf_nsf_table`, `ff_band_size_{long,short}`, `ff_band_index_long`, `ff_scale_factor_modshift`, `ff_division_tabs`, `ff_mpa_huff_data`; one-time init via `ff_mpegaudiodec_common_init_static()`.
- **Dependencies:** `mpegaudiodata.h` quant metadata, VLC builder APIs, `mpegaudiodec_common_tablegen.h` (`mpegaudiodec_common_tableinit()`).
- **Integration role:** Supplies prebuilt decode tables consumed heavily by `mpegaudiodec_template.c` (Layer 1/2/3 unpack + Huffman decode).
- **Risks/study notes:** Large hardcoded Huffman arrays are correctness-critical and hard to audit manually; table-init invariants (`av_assert*`) are key safety checks; threaded static init avoids duplicate build races.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_common_tablegen.c`
- **Purpose:** Offline generator for hardcoded shared MPEG-audio decode tables.
- **Important symbols/config:** Forces `CONFIG_HARDCODED_TABLES 0`; calls `mpegaudiodec_common_tableinit()`; writes `ff_table_4_3_exp` and `ff_table_4_3_value`.
- **Dependencies:** `libavutil/tablegen.h`, local `tableprint.h`, `mpegaudiodec_common_tablegen.h`.
- **Integration role:** Produces source/header artifacts used when hardcoded tables are enabled in normal builds.
- **Risks/study notes:** Generator/runtime must stay bit-identical; drift here can silently alter decoder numerics.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_common_tablegen.h`
- **Purpose:** Declares/initializes shared pow(4/3)-related tables used by Layer III unscale path.
- **Important symbols/config:** `TABLE_4_3_SIZE`, `FRAC_BITS`, `IMDCT_SCALAR`, arrays `ff_table_4_3_exp/value`, conditional `CONFIG_HARDCODED_TABLES`.
- **Dependencies:** `math.h` (`cbrt`, `frexp`, `llrint`), FFmpeg attributes.
- **Integration role:** Runtime table builder when not hardcoded; include hardcoded header otherwise.
- **Risks/study notes:** Numeric normalization (`e` exponent packing) is subtle; any off-by-one shifts will break entropy/dequant output.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_fixed.c`
- **Purpose:** Fixed-point decoder instantiation + codec registrations (`mp1/mp2/mp3/mp3adu/mp3on4` fixed variants).
- **Important symbols/config:** `USE_FLOATS 0`, fixed math macros (`FIXR`, `MULH3`, etc.), `OUT_FMT{,_P}` as S16/S16P, fixed `is_table` and `csa_table`.
- **Dependencies:** Includes shared engine `mpegaudiodec_template.c`.
- **Integration role:** Binds generic template logic to integer arithmetic backend and exposes FFCodec entries.
- **Risks/study notes:** Macro math assumptions (comments note positivity constraints) can be fragile if reused incorrectly.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_float.c`
- **Purpose:** Float decoder instantiation + codec registrations (`mp1float/mp2float/ahx/mp3float/...`).
- **Important symbols/config:** `USE_FLOATS 1`, float math macros, float `is_table`/`csa_table`, output formats FLT/FLTP.
- **Dependencies:** Same template engine `mpegaudiodec_template.c`.
- **Integration role:** Parallel backend to fixed version with float DSP path and extra `ahx` decoder + `ahx_to_mp2` bsf hint.
- **Risks/study notes:** Behavior differences vs fixed are expected in rounding/bitexactness; watch tests that assume exact sample parity.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodec_template.c`
- **Purpose:** Core MPEG audio decode implementation for layers 1/2/3, shared by fixed/float via macro specialization.
- **Important symbols/config:** `MPADecodeContext`, `GranuleDef`, main paths `mp_decode_layer{1,2,3}`, `huffman_decode`, stereo tools (`compute_stereo`), IMDCT/antialias/synthesis plumbing, ADU and MP3on4 variants.
- **Dependencies:** Bitreader, CRC, DSP (`mpegaudiodsp`), common tables (`mpegaudiodec_common.c`), header decode APIs.
- **Integration role:** Main decoding pipeline from headers/side-info to PCM; orchestrates reservoir handling, scalefactors, Huffman, IMDCT, synth filterbank.
- **Risks/study notes:** Highest complexity zone; error-handling paths (`bits_left`, reservoir/backstep, switch_buffer) are primary bug surface; many codec-mode branches (LSF, joint stereo, ADU, MP3on4).

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodecheader.c`
- **Purpose:** Parse MPEG audio frame header and derive stream/frame parameters.
- **Important symbols/config:** `avpriv_mpegaudio_decode_header`, `ff_mpa_decode_header`; computes `lsf`, `layer`, sample rate/index, bitrate, frame size, channels/mode.
- **Dependencies:** `ff_mpa_freq_tab`, `ff_mpa_bitrate_tab`, header-check helper.
- **Integration role:** Used by decoders for per-frame validation/setup and by generic helpers for stream probing.
- **Risks/study notes:** Free-format path returns `1` (special handling required by callers); layer-specific frame-size formulas are easy regression points.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodecheader.h`
- **Purpose:** Header decode struct/API + fast sync/header validation macro.
- **Important symbols/config:** `MPA_DECODE_HEADER` macro layout, `MPADecodeHeader`, `MP3_MASK`, `ff_mpa_check_header` inline tests.
- **Dependencies:** `codec_id.h`.
- **Integration role:** Shared contract across MPEG audio decode stack.
- **Risks/study notes:** `ff_mpa_check_header` intentionally minimal; caller still needs full semantic handling.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp.c`
- **Purpose:** Initialize MPEG audio DSP context and shared MDCT window tables.
- **Important symbols/config:** `mpadsp_init_tabs()`, `ff_mpadsp_init()`, `ff_mdct_win_{float,fixed}` generation, per-arch init hooks.
- **Dependencies:** thread-once infra, `dct32.h`, arch-specific init functions.
- **Integration role:** Provides function pointers + tables used by synthesis/IMDCT in decoder/encoder paths.
- **Risks/study notes:** Window generation merges IMDCT stage math; subtle constants/sign inversions matter for spectral correctness.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp.h`
- **Purpose:** Public/internal DSP interface for MPEG audio transform/synthesis operations.
- **Important symbols/config:** `MPADSPContext` callbacks, synth/filter function declarations, `MDCT_BUF_SIZE`, extern windows/tables.
- **Dependencies:** libavutil attributes/macros.
- **Integration role:** ABI-like contract between generic decoder logic and scalar/SIMD DSP implementations.
- **Risks/study notes:** Function-pointer contract must match fixed/float signatures exactly across all arch overrides.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp_data.c`
- **Purpose:** Constant synthesis window data (`ff_mpa_enwindow`) shared by DSP init/synth.
- **Important symbols/config:** `ff_mpa_enwindow[257]`.
- **Dependencies:** `mpegaudiodsp.h`.
- **Integration role:** Base coefficients for synthesis window construction in template init.
- **Risks/study notes:** Pure data file; corruption would globally degrade output quality.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp_fixed.c`
- **Purpose:** Fixed-point specialization wrapper for DSP template.
- **Important symbols/config:** `USE_FLOATS 0`, includes `mpegaudiodsp_template.c`.
- **Dependencies:** Template file.
- **Integration role:** Builds fixed variant functions/symbols.
- **Risks/study notes:** Thin glue; risk mainly from macro specialization mismatch.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp_float.c`
- **Purpose:** Float specialization wrapper for DSP template.
- **Important symbols/config:** `USE_FLOATS 1`, includes `mpegaudiodsp_template.c`.
- **Dependencies:** Template file.
- **Integration role:** Builds float variant functions/symbols.
- **Risks/study notes:** Same as fixed wrapper; specialization correctness depends on template macros.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiodsp_template.c`
- **Purpose:** Shared implementation of synthesis windowing, subband synthesis filter, and IMDCT blocks for fixed/float.
- **Important symbols/config:** `RENAME(...)` macro system, `ff_mdct_win`, `ff_mpa_synth_window`, `ff_mpadsp_apply_window`, `ff_mpa_synth_filter`, `ff_imdct36_blocks`.
- **Dependencies:** `dct32`, mathops, thread-once init, `ff_mpa_enwindow`.
- **Integration role:** Numerical core used by decoder backends and encoder filter/synthesis-related paths.
- **Risks/study notes:** Heavy macro-driven dual-precision code is hard to debug; fixed-point rounding/dither state handling is particularly sensitive.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudioenc.c`
- **Purpose:** MP2 encoder implementation (float and fixed modes) with simple psychoacoustic model and bit allocation.
- **Important symbols/config:** `MpegAudioContext`, `mpa_encode_init`, `filter`, `compute_scale_factors`, `compute_bit_allocation`, `encode_subbands`, `encode_frame`, codec entries `ff_mp2_encoder`, `ff_mp2fixed_encoder`.
- **Dependencies:** MPEG audio tables/data, putbits, DSP, channel layout, `mpegaudiotab.h`.
- **Integration role:** Full Layer II encode pipeline from PCM to framed bitstream.
- **Risks/study notes:** Psycho model is intentionally simple (“worst but simplest”); bitrate/table validation and padding arithmetic are key compliance points.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiotab.h`
- **Purpose:** Static Layer II helper tables for encoder math and allocation logic.
- **Important symbols/config:** `costab32`, `bitinv32`, `quant_snr`, `fixed_smr`, `nb_scale_factors`.
- **Dependencies:** `mpegaudio.h` for `FIX`/`SBLIMIT`.
- **Integration role:** Supports encoder IDCT/filter and quantization decisions.
- **Risks/study notes:** Table semantics are dense; wrong indexing propagates into rate-control/quality errors.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiotabs.c`
- **Purpose:** Compilation unit to host common MPEG-audio table definitions from header.
- **Important symbols/config:** Includes `mpegaudiotabs.h` only.
- **Dependencies:** None beyond header.
- **Integration role:** Ensures single definition linkage for bitrate/frequency tables.
- **Risks/study notes:** Minimal logic; mostly linkage organization.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegaudiotabs.h`
- **Purpose:** Common MPEG audio bitrate/frequency tables.
- **Important symbols/config:** `ff_mpa_bitrate_tab[2][3][15]`, `ff_mpa_freq_tab[3]`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Used by header parser, encoders, and allocation/table selection logic.
- **Risks/study notes:** Must remain spec-aligned; shared globally across decode/encode.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegpicture.c`
- **Purpose:** MPEG video picture lifecycle + accessory allocation utilities.
- **Important symbols/config:** Refstruct pool lifecycle (`mpv_pic_init/reset/free`), `ff_mpv_alloc_pic_pool`, `ff_mpv_alloc_pic_accessories`, `ff_mpv_framesize_alloc`, workpic conversion/replace helpers.
- **Dependencies:** AVFrame, refstruct pools, thread progress, image/stride checks.
- **Integration role:** Memory/resource manager for `MPVPicture` and per-frame macroblock/motion tables in mpegvideo code.
- **Risks/study notes:** Stride-change restrictions and scratch-buffer sizing are explicit limitations; allocation failures are propagated and logged.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegpicture.h`
- **Purpose:** Struct and API definitions for MPEG video picture/scratch/buffer-pool handling.
- **Important symbols/config:** `ScratchpadContext`, `BufferPoolContext`, `MPVPicture`, `MPVWorkPicture`, pool/accessory APIs.
- **Dependencies:** `threadprogress.h`, `avcodec.h`.
- **Integration role:** Shared data contract for mpegvideo encode/decode helpers.
- **Risks/study notes:** Refstruct ownership model requires strict unref discipline to avoid leaks/stale pointers.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegutils.c`
- **Purpose:** MPEG video utility routines: horiz-band callback, motion-vector export, MB debug dumps.
- **Important symbols/config:** `ff_draw_horiz_band`, `ff_print_debug_info2`, MV packer `add_mb`, MB-type character formatting helpers.
- **Dependencies:** frame side-data APIs, MB-type macros from `mpegutils.h`, bprint.
- **Integration role:** Diagnostics/interop support layer used by decoders/encoders for debug and side data.
- **Risks/study notes:** MV export path allocates large arrays; correctness depends on codec-specific MB-type/MV stride assumptions.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegutils.h`
- **Purpose:** Core MPEG video utility macros/constants and function declarations.
- **Important symbols/config:** picture structure constants, MB type bitfield definitions + query macros (`IS_*`, `HAS_*`), debug/band callback declarations.
- **Dependencies:** `avcodec.h`, `libavutil/frame.h`.
- **Integration role:** Shared semantic layer for macroblock typing across mpegvideo-family code.
- **Risks/study notes:** Bit assignments are cross-module contract; accidental reuse/collision would break motion/debug logic.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegvideo.c`
- **Purpose:** Common MPEG video context/DSP init, threading context duplication, buffer lifecycle, and key utility operations.
- **Important symbols/config:** `dsp_init`, `ff_mpv_idct_init`, `ff_mpv_common_init/end`, `ff_mpv_init_context_frame`, `ff_update_duplicate_context`, `ff_init_block_index`, `ff_set_qscale`.
- **Dependencies:** block/IDCT/HPEL/Video DSP modules, picture pool helpers, error resilience, scan tables.
- **Integration role:** Foundational runtime context management for MPEG-like codecs (shared encoder/decoder infrastructure).
- **Risks/study notes:** Complex allocation topology (thread contexts + multiple pools); partial-failure cleanup paths are critical and carefully structured.

### FILE: `sources/multimedia/ffmpeg/libavcodec/mpegvideo.h`
- **Purpose:** Main `MpegEncContext` definition and shared MPEG video API surface.
- **Important symbols/config:** large state struct (`MpegEncContext`), scan tables, threading arrays, motion/vector fields, quant/matrix fields, context lifecycle function declarations.
- **Dependencies:** many DSP/context headers (`blockdsp`, `idctdsp`, `mpegpicture`, etc.).
- **Integration role:** Central header tying together MPEG video encoding/decoding infrastructure and helper modules.
- **Risks/study notes:** Struct layout stability is important (comments mention ASM hardcoded offsets); wide field surface increases coupling across codec families.

