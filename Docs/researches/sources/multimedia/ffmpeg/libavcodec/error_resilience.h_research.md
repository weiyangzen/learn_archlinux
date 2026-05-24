# Research: sources/multimedia/ffmpeg/libavcodec/error_resilience.h

Source group: `group-023329-ff70c70e2153`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/error_resilience.c`
- **Purpose:** Implements macroblock-level error concealment for damaged video frames (DC/AC/MV recovery, slice-gap handling, optional deblocking).
- **Key symbols/config:** `ff_er_init`, `ff_er_frame_start`, `ff_er_add_slice`, `ff_er_frame_end`; helpers `guess_mv`, `guess_dc`, `put_dc`, `h_block_filter`, `v_block_filter`; flags from `error_resilience.h` (`ER_*`, `VP_START`); behavior gated by `avctx->error_concealment`, `FF_EC_GUESS_MVS`, `FF_EC_DEBLOCK`, `FF_EC_FAVOR_INTER`.
- **Dependencies:** `AVCodecContext`, `MECmpContext` SAD init, MB type/motion/ref buffers, `ff_crop_tab`, thread progress APIs (`ff_thread_await_progress`, `ff_thread_progress_await`), codec callback `decode_mb`.
- **Integration role:** Final recovery stage after slice decoding updates status table; reconstructs damaged MBs before frame is finalized and marks `FF_DECODE_ERROR_CONCEALMENT_ACTIVE`.
- **Risks:** High algorithmic complexity and many codec-specific branches; several `FIXME` notes (H.264/threading edge cases); heavy reliance on correctly sized MB/motion tables; subtle quality regressions possible if status propagation or predictor choice changes.
- **Study notes:** Trace flow in order: `frame_start` → repeated `add_slice` → `frame_end` passes (status propagation, MB type guess, MV/DC recovery, deblock). This file is the core ER behavior.

### `sources/multimedia/ffmpeg/libavcodec/error_resilience.h`
- **Purpose:** Public/internal contract for FFmpeg’s legacy ER engine.
- **Key symbols/config:** Error bit flags (`ER_AC_ERROR`, `ER_DC_ERROR`, `ER_MV_ERROR`, ends, `ER_MB_ERROR`, `ER_MB_END`), `ERPicture`, `ERContext`, and APIs `ff_er_init/frame_start/frame_end/add_slice`.
- **Dependencies:** `AVCodecContext`, `AVFrame`, thread frame/progress structs, decoder-provided `decode_mb` callback.
- **Integration role:** Shared ABI-like struct used by codec decoders that opt into this ER path.
- **Risks:** `ERContext` is large and stateful; incorrect initialization of members/callbacks can produce crashes or bad concealment.
- **Study notes:** Read this before `error_resilience.c`; it defines all state ownership assumptions.

### `sources/multimedia/ffmpeg/libavcodec/escape124.c`
- **Purpose:** Decoder for Escape 124 video (RGB555), block/codebook-based inter-frame updates.
- **Key symbols/config:** `Escape124Context`, three `CodeBook`s, `decode_skip_count`, `decode_macroblock`, `insert_mb_into_sb`, `escape124_decode_frame`.
- **Dependencies:** FFmpeg bitreader (`get_bits*`), frame buffer allocation (`ff_get_buffer`), frame reference caching (`av_frame_replace`), codec registration (`ff_escape124_decoder`).
- **Integration role:** Parses per-frame codebook updates and superblock deltas; uses previous frame as predictor; outputs RGB555 frame.
- **Risks:** Bitstream trust is guarded but still complex; comments note possible overflow concerns and aliasing-rule violation in `insert_mb_into_sb`; malformed streams can force many corner checks.
- **Study notes:** Understand two-layer update logic: skipped superblocks copy from previous frame; otherwise apply masked macroblock replacements from active codebooks.

### `sources/multimedia/ffmpeg/libavcodec/escape130.c`
- **Purpose:** Decoder for Escape 130 video in YUV420P using compact delta coding over 2x2 luma blocks + chroma indices.
- **Key symbols/config:** `Escape130Context` ping-pong buffers (`buf1/buf2`, `old_*`/`new_*`), tables (`sign_table`, `offset_table`, `luma_adjust`, `chroma_adjust`, `chroma_vals`), `decode_skip_count`, `escape130_decode_frame`.
- **Dependencies:** FFmpeg bitreader, frame allocation, AVCodec registration; internal persistent previous-frame planes.
- **Integration role:** Decodes low-bit-depth indices to internal planes, then scales/maps to output 8-bit YUV420 frame and swaps old/new buffers.
- **Risks:** Stateful predictor path means corruption propagates; many tiny bit decisions make malformed-stream behavior tricky; strict even dimension requirement.
- **Study notes:** Data path: bitstream symbols → 6-bit luma / 5-bit chroma indices → output expansion (`<<2` for luma, lookup table for chroma).

### `sources/multimedia/ffmpeg/libavcodec/evc.h`
- **Purpose:** Central constants/enums for EVC (MPEG-5 Part 1) parser/decoder code.
- **Key symbols/config:** `EVCNALUnitType`, `EVCSliceType`, limits (`EVC_MAX_SPS_COUNT`, `EVC_MAX_WIDTH`, `EVC_MAX_TILE_ROWS`, etc.), fixed prefix/header sizes.
- **Dependencies:** Used by EVC parser and parameter-set modules.
- **Integration role:** Normalizes spec-derived IDs and hard limits to enforce parsing bounds.
- **Risks:** Limit mismatches vs spec revisions can cause false rejects or unsafe parses.
- **Study notes:** Keep this as reference when reviewing bounds checks in `evc_parse.c`/`evc_ps.c`.

### `sources/multimedia/ffmpeg/libavcodec/evc_parse.c`
- **Purpose:** Parses EVC slice headers and derives picture order count (POC).
- **Key symbols/config:** `ff_evc_parse_slice_header`, `ff_evc_derive_poc`; uses PPS/SPS to conditionally read tile/ALF/POC fields.
- **Dependencies:** Golomb readers, `EVCParamSets`, enums/limits from `evc.h`.
- **Integration role:** Provides parsed slice metadata and POC for parser/decoder frame ordering and `AVCodecContext` setup.
- **Risks:** Structure is intentionally partial (notes say missing fields); incorrect conditional reads can desync bitstream; floating-point formula in non-POCS POC path deserves careful validation.
- **Study notes:** Validate each conditional read against the spec clause comments; this file is the semantic bridge from raw bits to frame timing/order.

### `sources/multimedia/ffmpeg/libavcodec/evc_parse.h`
- **Purpose:** Shared declarations for EVC slice parsing and POC derivation.
- **Key symbols/config:** `EVCParserSliceHeader`, `EVCParserPoc`, `evc_read_nal_unit_length`, parse/derive function prototypes.
- **Dependencies:** `evc.h`, `evc_ps.h`, bitread/log helpers.
- **Integration role:** Common interface consumed by parser and potentially decoder-side logic.
- **Risks:** `EVCParserSliceHeader` intentionally incomplete; consumers must not assume full slice syntax coverage.
- **Study notes:** Useful map of currently parsed slice fields vs spec.

### `sources/multimedia/ffmpeg/libavcodec/evc_parser.c`
- **Purpose:** AVCodec parser for EVC bitstreams; extracts frame properties without full decode.
- **Key symbols/config:** `EVCParserContext` (`ps`, `poc`, `parsed_extradata`), `parse_nal_unit`, `parse_nal_units`, `decode_extradata`, `evc_parse`.
- **Dependencies:** `evc_parse*`, `evc_ps*`, bytestream helpers, parser infrastructure.
- **Integration role:** Parses SPS/PPS/slices to fill `AVCodecParserContext` (`width/height/format/pict_type/key_frame/output_picture_number`) and `AVCodecContext` profile/framerate.
- **Risks:** Main AU parser assumes 4-byte length prefix (`EVC_NALU_LENGTH_PREFIX_SIZE`) regardless of `evcC` length-size signaling; malformed extradata/stream can still fail hard; parser returns whole buffer as one AU.
- **Study notes:** Separate two inputs: `evcC` extradata parse-once vs per-packet NAL parsing.

### `sources/multimedia/ffmpeg/libavcodec/evc_ps.c`
- **Purpose:** Parses EVC SPS/PPS (and VUI/HRD/RPL substructures) into stored parameter sets.
- **Key symbols/config:** `ff_evc_parse_sps`, `ff_evc_parse_pps`, `ff_evc_ps_free`; helpers `ref_pic_list_struct`, `vui_parameters`, `hrd_parameters`.
- **Dependencies:** Golomb/get_bits, `evc_ps.h` structs, `evc.h` bounds.
- **Integration role:** Maintains parsed SPS/PPS arrays used by slice parser and top-level parser for frame metadata.
- **Risks:** Complex conditional syntax; one suspicious assignment in `hrd_parameters` sets `cpb_removal_delay_length_minus1` twice (likely intended second write to `dpb_output_delay_length_minus1`); parser is partial by design.
- **Study notes:** Focus on bound checks (`EVC_MAX_*`) and ownership replacement (`av_freep` before storing new SPS/PPS).

### `sources/multimedia/ffmpeg/libavcodec/evc_ps.h`
- **Purpose:** Defines EVC SPS/PPS/VUI/HRD and RPL data models used by parser code.
- **Key symbols/config:** `EVCParserSPS`, `EVCParserPPS`, `EVCParamSets`, table limits (`EVC_MAX_QP_TABLE_SIZE`, `NUM_CPB`), parse/free prototypes.
- **Dependencies:** `evc.h`, bitreader types.
- **Integration role:** Acts as the in-memory schema for parsed EVC parameter sets.
- **Risks:** Large structs with many optional fields; any mismatch between parse logic and struct semantics can corrupt downstream assumptions.
- **Study notes:** Good anchor for understanding which SPS/PPS fields are currently represented vs omitted.

### `sources/multimedia/ffmpeg/libavcodec/evrcdata.h`
- **Purpose:** Static codec tables for EVRC decoder (energy quantization, LSP VQ codebooks, gains, delays, subframe sizes).
- **Key symbols/config:** `evrc_energy_quant`, multiple `evrc_lspq_*_codebook*` arrays, indirection tables (`evrc_lspq_codebooks`, row-size arrays), `pitch_gain_vq`, `estimation_delay`.
- **Dependencies:** Included by `evrcdec.c`; `FF_ARRAY_ELEMS` utility.
- **Integration role:** Pure data backbone for bitstream index → synthesis parameter reconstruction.
- **Risks:** Extremely table-heavy; index bounds and bitrate-dependent codebook selection must stay consistent with decoder logic.
- **Study notes:** Track how `evrcdec.c` chooses `evrc_lspq_codebooks[e->bitrate]` and row sizes; this explains LSP reconstruction behavior.

### `sources/multimedia/ffmpeg/libavcodec/evrcdec.c`
- **Purpose:** Full EVRC (Service Option 3) speech decoder with packet-rate handling, ACELP excitation, LPC synthesis, optional postfilter, and frame erasure concealment.
- **Key symbols/config:** `EVRCContext`, `EVRCAFrame`, rates enum (`RATE_*`), decode pipeline functions (`unpack_frame`, `decode_lspf`, `acb_excitation`, `fcb_excitation`, `synthesis_filter`, `postfilter`, `frame_erasure`), AVOption `postfilter`.
- **Dependencies:** `evrcdata.h` tables, ACELP/LSP helpers, FFmpeg audio decode/buffer APIs.
- **Integration role:** Converts compressed EVRC frames into mono float PCM @ 8kHz (160 samples/frame), robust to bad/missing frames via concealment path.
- **Risks:** Highly stateful across frames (pitch, LSP, fade, error history); wrong bitrate/size detection can degrade output; many spec-sensitive constants and branch paths.
- **Study notes:** Best mental model is staged per-subframe synthesis: interpolate params → build excitation (adaptive+fixed) → LPC synthesis → optional postfilter → concealment fallback on errors.

### `sources/multimedia/ffmpeg/libavcodec/executor.c`
- **Purpose:** Lightweight internal task executor (priority queues + optional worker threads) used in `avcodec`.
- **Key symbols/config:** `FFExecutor`, `FFTask`, `FFTaskCallbacks`, queues, `ff_executor_alloc/free/execute`, worker loop `executor_worker_task`, recursive guard for single-thread mode.
- **Dependencies:** `libavutil/thread.h` mutex/cond APIs, pthread wrappers when threads enabled, `config.h` (`HAVE_THREADS`).
- **Integration role:** Provides async/sync task dispatch abstraction for codec internals without depending on unstable external ABI.
- **Risks:** Queue is not bounded (potential memory pressure if producer outruns workers); callback contract must be thread-safe; priority uses modulo in enqueue (`t->priority % priorities`), so invalid priorities are silently remapped.
- **Study notes:** Key behavior split: threaded mode signals workers; non-threaded mode drains queue immediately with recursion protection.

### `sources/multimedia/ffmpeg/libavcodec/executor.h`
- **Purpose:** Public internal header for the avcodec-local executor API.
- **Key symbols/config:** `FFTask` (intrusive singly-linked node + `priority`), `FFTaskCallbacks` (`run`, `local_context_size`, `priorities`), API functions `ff_executor_alloc/free/execute`.
- **Dependencies:** Paired implementation in `executor.c`.
- **Integration role:** Defines minimal task interface consumed by codec modules needing parallel or deferred execution.
- **Risks:** API is intentionally transitional (comment notes future move/refactor); callers must obey priority range and callback invariants.
- **Study notes:** `local_context_size` gives each worker a private scratch region; this is the intended pattern for per-thread temporary state.

