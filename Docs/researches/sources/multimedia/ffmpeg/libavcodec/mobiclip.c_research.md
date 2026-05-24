# Research: sources/multimedia/ffmpeg/libavcodec/mobiclip.c

Source group: `group-023356-76198c1356aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlpdec.c`
- **Purpose:** Core FFmpeg decoder for both MLP and TrueHD access units: parses sync/restart/parameter headers, decodes residuals, runs filters/rematrixing, and outputs PCM frames.
- **Important symbols/config:** `MLPDecodeContext`, `SubStream`, `read_major_sync`, `read_restart_header`, `read_decoding_params`, `read_block_data`, `output_data`, `read_access_unit`; `downmix` AVOption; codec registrations `ff_mlp_decoder` / `ff_truehd_decoder`.
- **Dependencies:** `mlp_parse.h` (major sync parsing/checks), `mlpdsp.h` (DSP hooks for filter/rematrix/output packing), `mlp.h` (constants/tables), bitstream/VLC helpers (`get_bits`, `vlc_init`, `ff_mlp_huffman_tables`), channel-layout APIs.
- **Integration role:** Main protocol/state machine for MLP/TrueHD decode path; `mlpdsp` is hot-path compute backend; sets frame metadata (sample format/layout, matrix-encoding side data, keyframe flags/profile).
- **Risks:** Complex per-substream state transitions (`restart_seen`, `params_valid`) are fragile; many `PATCHWELCOME` paths (unsupported layouts/features); overlap/downmix substream skipping logic can silently drop data; parity/checksum mismatches are mostly logged (not always fatal).
- **Study notes:** Trace one packet through `read_access_unit` loop first, then map where state mutates (`max_decoded_substream`, `ch_assign`, `quant_step_size`, `sign_huff_offset`). The noise/rematrix paths (`0x31ea` vs `0x31eb`) are key for correctness.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlpdsp.c`
- **Purpose:** Default C DSP implementation for MLP/TrueHD per-sample operations (predictive filtering, rematrixing, output packing).
- **Important symbols/config:** `mlp_filter_channel`, `ff_mlp_rematrix_channel`, `ff_mlp_pack_output`, `ff_mlpdsp_init`, `mlp_select_pack_output`.
- **Dependencies:** `mlp.h` constants (`MAX_BLOCKSIZE`, `MAX_CHANNELS`, orders), optional arch init (`ff_mlpdsp_init_arm/x86`) for optimized overrides.
- **Integration role:** Called from `mlpdec.c` hot loops; function pointers let arch backends replace C routines without changing decode logic.
- **Risks:** Arithmetic/shift behavior is precision-sensitive; masking/sign handling must match bitstream spec exactly; potential overflow/UB if constants/bit-depth assumptions drift.
- **Study notes:** Compare `ff_mlp_pack_output` lossless-check update logic with decoder restart-header validation; this is central to stream integrity checks.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlpdsp.h`
- **Purpose:** Interface contract for MLP DSP layer.
- **Important symbols/config:** `MLPDSPContext` function pointers; exported helpers `ff_mlp_rematrix_channel`, `ff_mlp_pack_output`; init APIs `ff_mlpdsp_init`, `ff_mlpdsp_init_arm/x86`.
- **Dependencies:** `mlp.h` shared constants/types; consumed by decoder and potentially encoder-side helpers.
- **Integration role:** Decouples codec control flow from CPU-specific implementations.
- **Risks:** Function pointer signatures are dense and easy to misuse; ABI-like coupling to `mlp.h` constants means silent breakage if constants change inconsistently.
- **Study notes:** Treat this header as the stable boundary when reviewing/adding SIMD implementations.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlpenc.c`
- **Purpose:** Experimental MLP/TrueHD encoder: analyzes PCM, chooses filters/matrix/codebooks, writes major/restart/decoding headers and entropy-coded residual blocks.
- **Important symbols/config:** `MLPEncodeContext`, `MLPSubstream`, `MLPBlock`, `RestartHeader`, `DecodingParams`; bitstream writers (`write_major_sync`, `write_restart_header`, `write_decoding_params`, `write_block_data`, `write_access_unit`); analysis pipeline (`analyze_sample_buffer`, `determine_filters`, `determine_bits`, `set_best_codebook`); AVOptions (`max_interval`, LPC settings, `codebook_search`, `prediction_order`, `rematrix_precision`).
- **Dependencies:** `lpc.h` for coefficient estimation, `mlp_parse.h`/`mlp.h` for format syntax and Huffman tables, `audio_frame_queue` for timestamped buffering, bit IO (`put_bits`).
- **Integration role:** Produces packetized MLP/TrueHD elementary stream compatible with decoder state machine; shares many semantic rules with decoder (param flags, checksums, restart framing).
- **Risks:** Marked experimental; “best parameters” stage is partly heuristic/stub-like (`set_major_params` comment); many moving states across restart intervals/subblocks increase regression risk; strict format limits (sample rates/layouts) enforced by assumptions.
- **Study notes:** Start from `mlp_encode_frame` control flow (queueing, restart boundary, analysis timing), then inspect how chosen params become emitted headers. Cross-check with decoder validation paths for round-trip confidence.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlz.c`
- **Purpose:** MLZ dictionary decompressor utility (LZW-like) used by codecs/containers that embed MLZ-compressed payloads.
- **Important symbols/config:** `ff_mlz_init_dict`, `ff_mlz_flush_dict`, `ff_mlz_decompression`; internals `decode_string`, `input_code`, `set_new_entry_dict`.
- **Dependencies:** `mlz.h` constants (codes/table sizes), FFmpeg memory and logging, `GetBitContext`.
- **Integration role:** Reusable low-level decompression primitive; maintains mutable dictionary state across decode operations.
- **Risks:** Returns partial output on many errors (caller must treat as failure-safe); heavy trust in dictionary indices/bitstream can still expose edge-case corruption paths; no explicit free helper for `mlz->dict` here (lifecycle must be managed elsewhere).
- **Study notes:** Validate caller contracts: expected output size, dictionary reuse/reset boundaries, and handling of `FREEZE_CODE`/`FLUSH_CODE`.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mlz.h`
- **Purpose:** Public definitions for MLZ decompression state and API.
- **Important symbols/config:** Constants (`CODE_BIT_INIT`, `DIC_INDEX_MAX`, `TABLE_SIZE`, control codes), structs `MLZDict`/`MLZ`, API declarations for init/flush/decompress.
- **Dependencies:** `get_bits.h`.
- **Integration role:** Shared header allowing codec-specific wrappers to use common MLZ decompression logic.
- **Risks:** Fixed-size constants encode format assumptions; if a variant stream differs, decoder behavior degrades to errors/partial output.
- **Study notes:** `TABLE_SIZE` prime requirement is documented and important if porting/reimplementing hash/index behavior.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mmaldec.c`
- **Purpose:** Hardware-accelerated MMAL video decoder wrapper (Raspberry Pi stack) for H.264/MPEG-2/MPEG-4/VC-1.
- **Important symbols/config:** `MMALDecodeContext`; lifecycle (`ffmmal_init_decoder`, `ffmmal_close_decoder`, `ffmmal_flush`), async queues/callbacks (`input_callback`, `output_callback`, `control_port_cb`), I/O staging (`ffmmal_add_packet`, `ffmmal_fill_input_port`, `ffmmal_fill_output_port`, `ffmmal_read_frame`); AVOptions `extra_buffers`, `extra_decoder_buffers`; codec defs via `FFMMAL_DEC`.
- **Dependencies:** MMAL/Broadcom APIs, FFmpeg hwconfig/decode APIs, atomics for buffered-packet accounting, custom AVBuffer ref wrappers for MMAL surfaces.
- **Integration role:** Bridges FFmpeg receive-frame API with asynchronous MMAL ports/pools/events; supports both zero-copy (`AV_PIX_FMT_MMAL`) and software-copy (`YUV420P`) output.
- **Risks:** Concurrency and buffering deadlock complexity (explicitly mitigated but still delicate); format-change handling must rebuild pools safely; hardware/platform-specific behavior can vary; not init-threadsafe by design.
- **Study notes:** Follow packet lifecycle through `waiting_buffers` and callback release paths to verify refcount correctness; EOS behavior and delayed-frame thresholds are critical for drain robustness.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mmvideo.c`
- **Purpose:** Decoder for American Laser Games MM Video (palette-based legacy format).
- **Important symbols/config:** `MmContext`; decode paths `mm_decode_raw`, `mm_decode_pal`, `mm_decode_intra`, `mm_decode_inter`; frame entry `mm_decode_frame`; format constants `MM_TYPE_*`.
- **Dependencies:** bytestream helpers, pal8 frame handling, packet preamble parsing.
- **Integration role:** Simple single-frame software decoder that updates a persistent palette and emits `AV_PIX_FMT_PAL8` frames.
- **Risks:** Strict dimension assumptions (must be even, nonzero); malformed run/inter data can trigger invalid-data exits; palette packets do not output a frame (caller timing expectations matter).
- **Study notes:** Verify stream demuxer supplies palette-change packets correctly; intra/inter half-resolution modes are easy places for off-by-one mistakes.

## FILE: `sources/multimedia/ffmpeg/libavcodec/mobiclip.c`
- **Purpose:** Full software decoder for MobiClip video with intra prediction, inter motion compensation, custom VLC/Golomb residual coding, and inverse transforms.
- **Important symbols/config:** `MobiClipContext`; static VLC tables (`rl_vlc`, `mv_vlc`) initialized in `mobiclip_init_static`; quant setup (`setup_qtables`), transform path (`add_coefficients`, `idct`), intra predictors (`predict_intra` and `pick_*` modes), motion recursion (`predict_motion`), top-level decode (`mobiclip_decode`).
- **Dependencies:** FFmpeg VLC/Golomb/bitstream infra, `bswapdsp` for endian conversion, 6-frame reference ring, pixel buffers in YUV420P.
- **Integration role:** Implements full bitstream grammar for both I and P frames, including mode-dependent chroma plane ordering (`moflex`) and colorspace signaling.
- **Risks:** High algorithmic complexity and many bitstream-driven branches; recursion in motion prediction plus boundary checks is error-prone; large static coding tables make maintenance/debug hard; corrupted streams can hit many early invalid-data paths.
- **Study notes:** Build understanding in layers: (1) frame type split, (2) macroblock syntax and coefficient flags, (3) motion-tree recursion, (4) per-plane prediction details. Add targeted fuzz/regression tests around motion boundary conditions and coefficient run parsing.

