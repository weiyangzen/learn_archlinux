# Research: sources/multimedia/ffmpeg/libavcodec/proresenc_kostya_common.h

Source group: `group-023368-1e6678ef7828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavcodec/pnmenc.c`
- **Purpose:** Single-frame encoder backend for PBM/PGM/PPM/PGMYUV/PFM/PHM families, writing binary PNM-style headers + raw payload.
- **Important symbols/config:** `pnm_encode_frame()`, `PHMEncContext` (`Float2HalfTables`), per-format `FFCodec` registrations behind `CONFIG_*_ENCODER`; pixel-format switch sets magic (`P4/P5/P6/PF/Pf/PH/Ph`), row size, and special rules.
- **Dependencies:** `av_image_get_buffer_size`, `ff_get_encode_buffer`, `av_pix_fmt_desc_get`, bytestream writes via `AV_WN*`, float/half conversion helpers.
- **Integration role:** Shared encoder callback for multiple codec IDs (`AV_CODEC_ID_PGM/PPM/PBM/PFM/PHM/...`) to avoid duplicated format plumbing.
- **Risks:** Float/half branches rely on exact pixfmt aliases (`AV_PIX_FMT_GBRPF32` etc.); PGMYUV rejects odd dimensions; minimal bounds checking beyond packet preallocation means format extensions must re-validate header/payload sizing carefully.
- **Study notes:** PFM branch encodes bottom-to-top and endian sign in scale line (`1.0` vs `-1.0`), which is easy to miss when debugging reader compatibility.

## `sources/multimedia/ffmpeg/libavcodec/profiles.c`
- **Purpose:** Central static tables mapping `AV_PROFILE_*` integer constants to human-readable names.
- **Important symbols/config:** Arrays like `ff_h264_profiles`, `ff_hevc_profiles`, `ff_prores_profiles`, all terminated by `{ AV_PROFILE_UNKNOWN }`; compiled only when `!CONFIG_SMALL`.
- **Dependencies:** `codec.h`, `defs.h`, `profiles.h` declarations.
- **Integration role:** Used by codec descriptors (`.p.profiles`) and user-facing reporting/option parsing.
- **Risks:** Name/code mismatches are silent UX/API regressions; adding a new profile constant without table update yields poor discoverability.
- **Study notes:** Good cross-reference anchor when tracing CLI profile strings back to enum values.

## `sources/multimedia/ffmpeg/libavcodec/profiles.h`
- **Purpose:** Declarations + option-construction macros for AVCodecContext profile constants.
- **Important symbols/config:** `FF_AVCTX_PROFILE_OPTION`, grouped macros (`FF_AAC_PROFILE_OPTS`, `FF_MPEG4_PROFILE_OPTS`, etc.), extern declarations for profile arrays.
- **Dependencies:** `libavutil/opt.h` for `AVOption` constants.
- **Integration role:** Lets codecs expose consistent `-profile` options without duplicating constant-option boilerplate.
- **Risks:** Macro misuse can create wrong option flags (`AUDIO` vs `VIDEO`) with subtle runtime behavior differences.
- **Study notes:** The `.unit = "avctx.profile"` convention is key for grouped option enums.

## `sources/multimedia/ffmpeg/libavcodec/progressframe.h`
- **Purpose:** API contract for lightweight frame sharing/progress signaling without `av_frame_ref`.
- **Important symbols/config:** `ProgressFrame { AVFrame *f; ProgressInternal *progress; }`, API: `alloc/get_buffer/ref/replace/unref/report/await`.
- **Dependencies:** Thread progress primitives (implemented elsewhere), codecs must set `FF_CODEC_CAP_USES_PROGRESSFRAMES`.
- **Integration role:** Enables frame-threaded decoders to share decode buffers while coordinating partial readiness.
- **Risks:** Misuse on blank/uninitialized frames is UB; properties/data mutability rules require strict threading discipline.
- **Study notes:** Explicitly guarantees `AVFrame*` is first field, enabling union tricks in decoder internals.

## `sources/multimedia/ffmpeg/libavcodec/prores_parser.c`
- **Purpose:** Lightweight ProRes parser that validates frame header and infers geometry/pixfmt/interlace metadata.
- **Important symbols/config:** `parse()`, checks `icpf`, frame/header sizes, maps codec tag (`apco/apcs/apcn/apch/ap4h/ap4x`) + flags to `AV_PIX_FMT_*`.
- **Dependencies:** `bytestream2`, `AVCodecParserContext`, `MKTAG`.
- **Integration role:** Pre-decode metadata extraction for demux/parser pipeline; marks frames as key I-frames.
- **Risks:** Unknown tags/chroma combinations fall through to “no format set” paths; parser is conservative and returns input untouched.
- **Study notes:** `s->coded_width/height` alignment to 16 is used downstream for allocation expectations.

## `sources/multimedia/ffmpeg/libavcodec/prores_raw.c`
- **Purpose:** Software + hwaccel-capable ProRes RAW decoder (Bayer 16-bit linear output).
- **Important symbols/config:** `decode_init`, `decode_frame`, `decode_tile/comp`, custom entropy codebooks (`ff_prores_raw_*_cb`), linearization curve handling, codec tags `aprn/aprh`.
- **Dependencies:** `get_bits`, `bytestream2`, `proresdsp`, `thread` execute2, optional Vulkan/VideoToolbox hwaccels.
- **Integration role:** Main `ff_prores_raw_decoder`; parses RAW frame header, schedules tile decoding, outputs `AV_PIX_FMT_BAYER_RGGB16` or hw frames.
- **Risks:** Partial format support (`version >1`, non-RGGB Bayer patterns => `PATCHWELCOME`); many bounds checks but bitstream edge cases can still trigger degraded output instead of hard fail.
- **Study notes:** Tile partitioning logic (`align`-dependent halving/quartering at right edge) is critical for understanding slice decode geometry.

## `sources/multimedia/ffmpeg/libavcodec/prores_raw.h`
- **Purpose:** Shared structs/constants for ProRes RAW decoder internals.
- **Important symbols/config:** `TileContext`, `ProResRAWContext` (DSP contexts, tiles cache, scan/qmat buffers, `lin_curve[8]`, hwaccel private).
- **Dependencies:** `proresdsp`, `blockdsp`, `bytestream`, `AVFrame/pixfmt`.
- **Integration role:** State container used by `prores_raw.c` and any related architecture-specific additions.
- **Risks:** Tile buffer sizing/lifetime (`tiles`, `tiles_size`) must track dynamic resolution safely.
- **Study notes:** `lin_curve` semantics document post-iDCT transfer shaping for RAW linear output.

## `sources/multimedia/ffmpeg/libavcodec/prores_raw_parser.c`
- **Purpose:** Parser for ProRes RAW stream metadata (analysis-only; no frame splitting/transformation).
- **Important symbols/config:** `prores_raw_parse()`, validates size + `prrf`, sets profile, dimensions, linear TRC, Bayer RGGB16 format, keyframe flags.
- **Dependencies:** `parser_internal`, `bytestream2`.
- **Integration role:** Early metadata population before decode path.
- **Risks:** Intentionally minimal validation; unsupported profiles/versions only request sample and pass through buffer.
- **Study notes:** Mirrors decoder header interpretation enough to stabilize downstream format negotiation.

## `sources/multimedia/ffmpeg/libavcodec/proresdata.c`
- **Purpose:** Shared static ProRes scan and VLC adaptation tables.
- **Important symbols/config:** `ff_prores_progressive_scan`, `ff_prores_interlaced_scan`, `ff_prores_dc_codebook`, `ff_prores_run_to_cb`, `ff_prores_level_to_cb`.
- **Dependencies:** Declared in `proresdata.h`.
- **Integration role:** Used by decoders/encoders for coefficient traversal and adaptive codebook selection.
- **Risks:** Any accidental table edits cause codec drift/bitstream incompatibility.
- **Study notes:** Good anchor when comparing Anatoliy/Kostya encoder behavior against decoder entropy paths.

## `sources/multimedia/ffmpeg/libavcodec/proresdata.h`
- **Purpose:** Public header for shared ProRes constants/tables.
- **Important symbols/config:** `FRAME_ID` (`'icpf'`), `FIRST_DC_CB`, extern table declarations.
- **Dependencies:** `<stdint.h>`, `MKBETAG` from included compile context.
- **Integration role:** Common include tying ProRes parser/decoder/encoders to identical constants.
- **Risks:** Macro/value mismatch would break framing and VLC coding compatibility globally.
- **Study notes:** `FIRST_DC_CB` duplicated in some C files; consistency should be checked when refactoring.

## `sources/multimedia/ffmpeg/libavcodec/proresdec.c`
- **Purpose:** Main Apple ProRes decoder for 422/444/alpha variants with slice and frame threading + hwaccel hooks.
- **Important symbols/config:** `decode_frame_header`, `decode_picture_header`, `decode_slice_thread`, entropy macros (`DECODE_CODEWORD`), alpha unpack paths, profile/tag mapping.
- **Dependencies:** `get_bits`, `proresdsp`, `blockdsp`, `thread`, `hwaccel_internal`, `profiles`.
- **Integration role:** Registers `ff_prores_decoder`; decodes one or two pictures per frame (interlaced fields).
- **Risks:** Complex header/slice bounds math; partial-slice failures are downgraded via `decode_error_flags` which can hide bitstream issues if caller ignores flags.
- **Study notes:** Pixel format decision depends jointly on alpha mode, chroma flag bits, and `bits_per_raw_sample` inferred from codec tag.

## `sources/multimedia/ffmpeg/libavcodec/proresdec.h`
- **Purpose:** Internal ProRes decoder state definitions.
- **Important symbols/config:** `SliceContext`, `ProresContext` fields for qmat/scans, slice geometry, alpha unpack callback, threading state.
- **Dependencies:** `get_bits`, `blockdsp`, `proresdsp`, frame/pixfmt headers.
- **Integration role:** Shared schema consumed by decoder implementation and potential arch-specific helpers.
- **Risks:** Mutable shared fields (`frame`, `slices`, `scan`) are thread-sensitive; update_thread_context must keep them coherent.
- **Study notes:** `frame_type` encoding (`0/1/2`) drives both scan selection and stride logic.

## `sources/multimedia/ffmpeg/libavcodec/proresdsp.c`
- **Purpose:** ProRes-specific IDCT/dequant/pixel-output DSP layer (including RAW Bayer linearization path).
- **Important symbols/config:** `prores_idct_10/12`, `prores_idct_bayer_32`, `put_pixel_bayer_lin_curve_12`, `ff_proresdsp_init`.
- **Dependencies:** `simple_idct_template.c`, `idctdsp` permutation helpers, optional x86 asm init.
- **Integration role:** Supplies function pointers in `ProresDSPContext` used by ProRes decode and ProRes RAW decode.
- **Risks:** Bit-depth-dependent clipping and scaling constants are fragile; wrong shift/clip yields banding or range corruption.
- **Study notes:** RAW path interpolates via 8-point control curve after iDCT, not before.

## `sources/multimedia/ffmpeg/libavcodec/proresdsp.h`
- **Purpose:** Interface for ProRes DSP function table and init.
- **Important symbols/config:** `ProresDSPContext` with `idct_put`, `idct_put_bayer`, permutation fields; `ff_proresdsp_init`, `ff_proresdsp_init_x86`.
- **Dependencies:** stdint/stddef.
- **Integration role:** Decouples codec logic from arch-optimized transform implementation.
- **Risks:** Callers must initialize with correct bit depth (10 vs 12) before decoding.
- **Study notes:** `idct_put_bayer` exists only for RAW/12-bit path.

## `sources/multimedia/ffmpeg/libavcodec/proresenc_anatoliy.c`
- **Purpose:** Original Anatoliy/legacy ProRes software encoder (`prores_aw` and alias `prores`).
- **Important symbols/config:** Static QMAT tables, profile bitrate/qp tables, `encode_slice`, adaptive per-slice QP tuning, optional alpha encode for YUVA444P10, `vendor` option.
- **Dependencies:** `fdctdsp`, `put_bits`, shared ProRes tables, AVOptions, profile tables.
- **Integration role:** One of FFmpeg’s ProRes encoding implementations; packetizes `icpf` frame + picture/slice payload.
- **Risks:** Manual buffer sizing heuristic (`frame_size` FIXME comment) and iterative QP loops can under/over-estimate on edge content.
- **Study notes:** Uses border emulation/fill buffers for non-multiple-of-16 dimensions and interlaced field-aware sampling.

## `sources/multimedia/ffmpeg/libavcodec/proresenc_kostya.c`
- **Purpose:** Kostya ProRes software encoder with trellis-based per-slice quant search.
- **Important symbols/config:** `ProresThreadData`, `TrellisNode`, `find_slice_quant`, estimate functions (`estimate_*`), `encode_frame` packet growth logic.
- **Dependencies:** Common init/helpers from `proresenc_kostya_common.*`, FDCT DSP, threading (`execute2`), shared VLC tables.
- **Integration role:** Registers `ff_prores_ks_encoder`; generally higher control/quality tradeoff than simpler encoder.
- **Risks:** Complexity in trellis DP and packet reallocation path can introduce performance spikes; quant decisions sensitive to estimation error models.
- **Study notes:** Distinguishes forced quant mode vs bit-budget mode; slice-wise quant map is computed per MB-row in parallel.

## `sources/multimedia/ffmpeg/libavcodec/proresenc_kostya_common.c`
- **Purpose:** Shared profile, quant matrix, bitrate-limit logic and header writers for Kostya CPU/Vulkan encoders.
- **Important symbols/config:** `prores_profile_info`, `prores_quant_matrices`, `ff_prores_kostya_encode_init`, `ff_prores_kostya_write_*_header`.
- **Dependencies:** pixfmt descriptors, `proresdata`, common header.
- **Integration role:** Centralizes validation (profile/pixfmt/vendor/alpha), MB geometry, bits-per-MB budgeting, frame upper bound.
- **Risks:** Wrong `bits_per_mb`/upper-bound derivation propagates to both CPU and Vulkan encoders; XQ profile currently reuses HQ quant mapping (`Fix me` note).
- **Study notes:** Auto profile selection depends on alpha/chroma characteristics, not only user profile default.

## `sources/multimedia/ffmpeg/libavcodec/proresenc_kostya_common.h`
- **Purpose:** Shared types/constants/API for Kostya-family encoders.
- **Important symbols/config:** profile enums, quant enums, `ProresContext` (large state struct), init/header writer declarations, limits (`MAX_MBS_PER_SLICE`, `MAX_STORED_Q`).
- **Dependencies:** libavutil internals, `fdctdsp`.
- **Integration role:** Contract between `proresenc_kostya.c`, Vulkan backend, and common init code.
- **Risks:** Context structure is broad; field misuse across backends can cause hard-to-debug desync.
- **Study notes:** `FF_VISIBILITY_PUSH_HIDDEN` indicates intended internal linkage discipline.

## `sources/multimedia/ffmpeg/libavcodec/proresenc_kostya_vulkan.c`
- **Purpose:** GPU/Vulkan implementation of Kostya ProRes encoder pipeline.
- **Important symbols/config:** `ProresVulkanContext`, compute pipelines (`slice_data`, `alpha_data`, `estimate_slice`, `trellis_node`, `encode_slice`), async in-flight packetization.
- **Dependencies:** FFmpeg Vulkan framework (`ff_vk_*`), SPIR-V shader blobs, common Kostya init/state, hwframe Vulkan input.
- **Integration role:** Registers `ff_prores_ks_vulkan_encoder` (hardware encoder path) and reuses same ProRes container/header semantics.
- **Risks:** Heavy synchronization/memory-barrier complexity; host-visible vs transfer-path branching can fail subtly across drivers/extensions.
- **Study notes:** Core quant/bit-estimation logic mirrors CPU trellis concept but fully offloaded to compute shaders + device buffers.

## `sources/multimedia/ffmpeg/libavcodec/prosumer.c`
- **Purpose:** Decoder for Brooktree ProSumer Video to planar `YUV411P`.
- **Important symbols/config:** `decompress()` custom LUT-driven nibble coder, `fill_lut()`, `vertical_predict()`, decode loop reconstructing Y/U/V samples.
- **Dependencies:** bytestream reader/writer contexts, internal memory helpers, `ff_get_buffer`.
- **Integration role:** Standalone legacy codec decoder `ff_prosumer_decoder`.
- **Risks:** Highly format-specific decompressor with bit/nibble pointer tricks (`pos ^ 2`) is brittle; malformed streams may trigger invalid-data early exits.
- **Study notes:** Decode reconstructs bottom-up lines and applies two-stage vertical prediction before YUV plane unpacking.

