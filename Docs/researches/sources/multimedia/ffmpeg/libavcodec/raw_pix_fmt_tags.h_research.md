# Research: sources/multimedia/ffmpeg/libavcodec/raw_pix_fmt_tags.h

Source group: `group-023372-11636fb7aab7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra144.c`
- Purpose: Core shared implementation for RealAudio 14.4k (RA144), including static codebooks/tables and fixed-point synthesis/math helpers used by both encoder and decoder.
- Important symbols/configuration: `ff_gain_val_tab`, `ff_gain_exp_tab`, `ff_cb1_vects`, `ff_cb2_vects`, `ff_cb1_base`, `ff_cb2_base`, `ff_energy_tab`, `ff_lpc_refl_cb`; core routines `ff_eval_refl`, `ff_eval_coefs`, `ff_interp`, `ff_subblock_synthesis`.
- Dependencies: `celp_filters.h` (LPC synthesis filters), `mathops.h` (`ff_sqrt`), `avcodec.h` logging/context, `ra144.h` constants/context.
- Integration role: Provides codec-domain primitives and tables; `ra144dec.c` and `ra144enc.c` call these functions directly for subblock generation, LPC interpolation, and gain scaling.
- Risks: Heavy fixed-point arithmetic and manual scaling are overflow-sensitive; instability checks in `ff_eval_refl` are critical fallback gates; `memmove/memcpy` offsets in adaptive codebook handling are boundary-sensitive.
- Study notes: Start by tracing `ff_subblock_synthesis()` and `ff_interp()`; they are the execution spine connecting codebooks, gains, LPC stability, and output sample generation.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra144.h`
- Purpose: Shared RA144 interface: constants, `RA144Context`, and function/table declarations.
- Important symbols/configuration: `NBLOCKS=4`, `BLOCKSIZE=40`, `FRAME_SIZE=20`, `LPC_ORDER=10`, adaptive codebook `adapt_cb[146+2]`, and dual LPC state (`lpc_coef[0/1]`).
- Dependencies: `lpc.h`, `audiodsp.h`, `audio_frame_queue.h`, alignment utilities.
- Integration role: Contract between RA144 encoder/decoder and shared DSP implementation (`ra144.c`).
- Risks: State fields are reused across frames/subblocks; misuse of `lpc_coef` pointer swapping or queue state can desynchronize pipeline.
- Study notes: Keep a mental model of three histories: LPC (current/previous), adaptive codebook buffer, and delayed `curr_block` frame staging.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra144dec.c`
- Purpose: RA144 decoder front-end (bitstream parse + synthesis orchestration).
- Important symbols/configuration: `sizes[]` for LPC reflection index bit-widths; `ra144_decode_frame()` converts 20-byte frame into `160` mono `s16` samples.
- Dependencies: `get_bits.h`, `ra144.h`/`ra144.c` routines, FFmpeg decode buffer APIs.
- Integration role: Reads encoded LPC/gain/codebook indices, computes interpolated LPC per subblock, calls `ff_subblock_synthesis()`, outputs clipped PCM.
- Risks: Frame truncation handling is explicit; bad LPC interpolation can trigger unstable-filter fallback path; state swap (`FFSWAP` on LPC tables) must remain consistent each frame.
- Study notes: Bit budget per subblock is fixed (7+8+7+7); verify parsing order matches encoder exactly.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra144enc.c`
- Purpose: RA144 encoder implementation (analysis, codebook search, quantization, bit packing).
- Important symbols/configuration: `quantize`, `adaptive_cb_search`, `fixed_cb_search`, `ra144_encode_subblock`, delayed-frame logic in `ra144_encode_frame`.
- Dependencies: LPC analysis (`ff_lpc_*`), CELP synthesis filter float path, bit writer (`put_bits.h`), audio frame queue.
- Integration role: Generates RA144-compliant 20-byte packets by selecting adaptive/fixed codebook entries and joint gain index minimizing reconstruction error.
- Risks: Brute-force search loops are compute-heavy; encoder depends on one-frame lookahead/lag (centered LPC window), so flush/end handling must preserve final frame semantics.
- Study notes: The main asymmetry vs decoder is search/optimization; synthesis call (`ff_subblock_synthesis`) is reused for encoder-side state tracking and “closed-loop” behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra288.c`
- Purpose: RealAudio 28.8k decoder using a G.728-like backward-adaptive LPC framework.
- Important symbols/configuration: `RA288_BLOCK_SIZE=5`, `RA288_BLOCKS_PER_FRAME=32`, `decode()`, `backward_filter()`, `ra288_decode_frame()`.
- Dependencies: `g728_template.c` helpers (`do_hybrid_window`, `compute_lpc_coefs`), float DSP, CELP synthesis filter float variant.
- Integration role: Per 38-byte block-aligned packet, decodes gain/codebook symbols, synthesizes 160 float samples, periodically refreshes LPC/gain predictors.
- Risks: Strict `block_align==38` requirement; multiple recursive histories (`sp_hist`, `gain_hist`) can drift if block cadence is broken.
- Study notes: The 8-block cadence (`(i & 7) == 3`) triggers predictor updates; this schedule is key to understanding temporal behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ra288.h`
- Purpose: Static model data for RA288 decode (amplitude table, 5-sample codebook, windows, bandwidth-broadening tables).
- Important symbols/configuration: `amptable[8]`, `codetable[128][5]`, `syn_window`, `gain_window`, `syn_bw_tab`, `gain_bw_tab`.
- Dependencies: Used directly by `ra288.c`; alignment macros for SIMD-friendly access.
- Integration role: Supplies all codec-specific constants used in synthesis and backward LPC estimation.
- Risks: Table integrity is format-critical; accidental edits are catastrophic for bit-exact decoding.
- Study notes: Treat as specification data; algorithm comprehension comes from how these tables are consumed, not their raw values.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ralf.c`
- Purpose: RealAudio Lossless (RALF) decoder, including custom VLC table bootstrap and block decoding.
- Important symbols/configuration: `RALFContext`, `VLCSet`, `init_ralf_vlc`, `decode_channel`, `apply_lpc`, `decode_block`, packet stitching via `has_pkt`.
- Dependencies: VLC, bitreader, Golomb/unary coding, `ralfdata.h` static table definitions.
- Integration role: Initializes three VLC model sets, decodes per-block residual/filter params, applies LPC reconstruction and stereo decorrelation modes.
- Risks: Complex bitstream/container edge cases (split 8192-byte packet handling, block tables, variable block sizes); many invalid-data paths guard malformed streams.
- Study notes: Decode path has two phases: metadata block-size table parse, then per-block entropy+LPC reconstruction.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rangecoder.c`
- Purpose: Core arithmetic range coder state initialization, state-table construction, and termination.
- Important symbols/configuration: `ff_init_range_encoder/decoder`, `ff_build_rac_states`, `ff_rac_terminate`.
- Dependencies: `rangecoder.h` inline primitives (`put_rac`, `get_rac`, renorm), endian helpers.
- Integration role: Shared entropy backend used by codecs needing binary adaptive range coding.
- Risks: State-table generation must enforce monotonic constraints; termination logic relies on invariant assertions (`low==0`, `range>=0x100`).
- Study notes: `ff_build_rac_states()` precomputes adaptive probability transitions (`zero_state`, `one_state`) from `factor` and `max_p`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rangecoder.h`
- Purpose: Range coder API, state struct, and performance-critical inline encode/decode primitives.
- Important symbols/configuration: `RangeCoder`, `put_rac`, `get_rac`, `renorm_encoder`, `refill`, `get_rac_count`, `MAX_OVERREAD`.
- Dependencies: integer math/assert helpers.
- Integration role: Header-only hot-path operations used by codecs that call into range coder.
- Risks: Caller must maintain valid `state` bytes and bytestream bounds; malformed streams can push `overread` and require upstream validation.
- Study notes: `put_rac/get_rac` are symmetric around `state` transitions and `range` partitioning; read together.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rasc.c`
- Purpose: Decoder for RemotelyAnywhere Screen Capture video (chunked command stream + optional zlib payloads).
- Important symbols/configuration: chunk tags (`FINT`, `KFRM`, `DLTA`, `MOVE`, `MOUS`, `MPOS`), `RASCContext`, frame history buffers (`frame1/frame2`), cursor overlay.
- Dependencies: bytestream reader, zlib wrapper, frame/buffer APIs.
- Integration role: Applies full/incremental updates to retained frame state, supports motion copies, delta ops, cursor image+position updates, emits I/P semantics.
- Risks: High surface area for malformed chunk sizes and coordinates; many bounds checks exist but move/delta logic is complex and stateful.
- Study notes: `frame2` is the current composited base, `frame1` is auxiliary history for swap-style delta ops; cursor rendering is post-compose.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ratecontrol.c`
- Purpose: Generic MPEG-style encoder rate control (1-pass and 2-pass), including VBV handling and adaptive quantization.
- Important symbols/configuration: `ff_rate_control_init`, `ff_rate_estimate_qscale`, `init_pass2`, `modify_qscale`, `ff_vbv_update`, `adaptive_quantization`.
- Dependencies: expression evaluator (`av_expr`), encoder state (`mpegvideoenc.h`), RC structs from `ratecontrol.h`.
- Integration role: Produces per-frame (and optionally per-MB) quantization decisions from complexity stats, targets, pass logs, and buffer constraints.
- Risks: Numerically sensitive heuristics (iterative pass2 convergence, clipping/squish behavior, buffer underflow/overflow); mismatched or corrupted `stats_in` breaks pass2.
- Study notes: There are two loops to learn: offline pass2 curve fitting, and runtime VBV-constrained qscale adjustment.

## FILE: `sources/multimedia/ffmpeg/libavcodec/ratecontrol.h`
- Purpose: Data model/API for rate control internals.
- Important symbols/configuration: `Predictor`, `RateControlEntry`, `RateControlContext` (buffer index, predictors, pass stats, `rc_eq_eval`, AQ tables).
- Dependencies: consumed by MPEG-like encoders and `ratecontrol.c`.
- Integration role: Shared state carrier across frame encode lifecycle and pass modes.
- Risks: Several fields depend on careful initialization to non-zero sentinel values to avoid divide-by-zero instability.
- Study notes: `RateControlEntry` is the per-frame atom; `RateControlContext` aggregates history and knobs.

## FILE: `sources/multimedia/ffmpeg/libavcodec/raw.c`
- Purpose: Raw-video pixel-format/tag mapping utilities.
- Important symbols/configuration: `avcodec_pix_fmt_to_codec_tag`, `avpriv_pix_fmt_find`, small AVI/MOV bits-per-sample lookup tables.
- Dependencies: `raw_pix_fmt_tags.h`, `raw.h`.
- Integration role: Central mapping used by raw encoder/decoder and container-specific tag resolution.
- Risks: Duplicate/ambiguous fourcc mappings are intentional in places; caller context (list selection) determines interpretation.
- Study notes: `PIX_FMT_LIST_RAW/AVI/MOV` separation is key to avoiding wrong format inference.

## FILE: `sources/multimedia/ffmpeg/libavcodec/raw.h`
- Purpose: Shared declarations for raw video tag mappings.
- Important symbols/configuration: `PixelFormatTag`, `PixelFormatTagLists`, `avpriv_pix_fmt_find`.
- Dependencies: `libavutil/pixfmt.h`.
- Integration role: Tiny interface layer between lookup tables and users.
- Risks: Minimal; main risk is misuse of wrong list enum.
- Study notes: Simple header; behavior lives in `raw.c` and `raw_pix_fmt_tags.h`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/raw_pix_fmt_tags.h`
- Purpose: Large static fourcc↔`AVPixelFormat` mapping table for raw video variants across ecosystems.
- Important symbols/configuration: `raw_pix_fmt_tags[]` includes planar/packed YUV, RGB variants, high bit-depth, Bayer, QuickTime/VLC/nut-special tags.
- Dependencies: `raw.h`, `MKTAG`.
- Integration role: Canonical tag registry for raw format detection/advertising.
- Risks: Table ordering/duplicates matter; accidental edits can silently alter auto-detection behavior.
- Study notes: Many aliases intentionally map to same format; some entries encode bit depth in tag bytes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rawdec.c`
- Purpose: Raw video decoder handling many container/tag quirks, palette/bitpacked formats, optional bit-depth scaling, and line flipping.
- Important symbols/configuration: `RawVideoContext`, `raw_init_decoder`, `raw_decode`, `scale16be/le`, flags (`is_pal8`, `is_mono`, `flip`, `is_lt_16bpp`, etc.).
- Dependencies: `raw.c` lookup helpers, image utility APIs, bswap DSP, bitreader for packed sub-16bpp.
- Integration role: Converts packet bytes into correctly described `AVFrame` data/linesizes for broad raw-video variants.
- Risks: Numerous special cases (palette side data, packed-bit streams, yuv2 chroma bias, b64a channel packing); buffer/stride assumptions require strict validation.
- Study notes: Initialization classifies mode; decode path branches heavily based on that classification.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rawenc.c`
- Purpose: Raw video encoder; mostly direct frame buffer serialization.
- Important symbols/configuration: `raw_encode_init`, `raw_encode`, special output transforms for `yuv2` and `b64a`.
- Dependencies: image copy helpers, pixel descriptor utilities, raw tag mapping (`avcodec_pix_fmt_to_codec_tag`).
- Integration role: Emits uncompressed pixel frames into packets, with minimal format-specific adjustments.
- Risks: Limited; correctness mainly depends on matching expected tag-specific byte tweaks.
- Study notes: Very thin wrapper around `av_image_copy_to_buffer`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/realtextdec.c`
- Purpose: RealText subtitle decoder converting lightweight markup to ASS text events.
- Important symbols/configuration: `rt_event_to_ass`, `realtext_decode_frame`, `<br>`/`<br/>` mapped to `\N`, whitespace collapse.
- Dependencies: ASS helper API (`ff_ass_add_rect`), bprint/string helpers.
- Integration role: Subtitle packet text → ASS rectangle output, preserving ordering via `readorder`.
- Risks: Non-robust HTML parsing by design (simple tag scanning); malformed tag termination truncates parse.
- Study notes: Parser intentionally minimal; handles line breaks and whitespace normalization only.

## FILE: `sources/multimedia/ffmpeg/libavcodec/rectangle.h`
- Purpose: Header-only micro-optimized rectangle fill routine for tiny fixed sizes.
- Important symbols/configuration: `fill_rectangle(void *vp, int w, int h, int stride, uint32_t val, int size)`; optimized branches for widths 2/4/8/16 bytes.
- Dependencies: compile-time arch flags (`HAVE_NEON`, `HAVE_MMX`, etc.), assertions.
- Integration role: Utility used by codecs/DSP paths needing fast constant-size block fill.
- Risks: Requires strict alignment/stride invariants enforced by asserts; undefined behavior if caller violates constraints.
- Study notes: This is performance code, not generic API; usage expects compile-time-constant geometry.

## FILE: `sources/multimedia/ffmpeg/libavcodec/reverse.c`
- Purpose: Thin translation-unit wrapper including `libavutil/reverse.c`.
- Important symbols/configuration: no local symbols; purely delegates implementation inclusion.
- Dependencies: `libavutil/reverse.c`.
- Integration role: Bridges libavutil reverse-bit helpers into libavcodec build unit linkage.
- Risks: Mostly build-system/ODR style risks if included in multiple conflicting units.
- Study notes: No codec logic here; treat as compilation plumbing.

