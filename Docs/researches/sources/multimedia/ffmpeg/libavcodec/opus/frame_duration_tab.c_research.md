# Research: sources/multimedia/ffmpeg/libavcodec/opus/frame_duration_tab.c

Source group: `group-023457-7c7c11e91c05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/Makefile`
- **Purpose:** Build wiring for Opus codec components inside `libavcodec`.
- **Important symbols/config:** `OBJS-$(CONFIG_OPUS_DECODER|PARSER|ENCODER)`, `STLIBOBJS-$(CONFIG_MATROSKA_MUXER|WEBM_MUXER)`, `CPPFLAGS += -I$(SRC_PATH)/libavcodec/`.
- **Dependencies:** Reuses shared objects (`celt.o`, `pvq.o`, `rc.o`, `tab.o`, `frame_duration_tab.o`) across decoder/encoder/parser.
- **Integration role:** Ensures muxers also get `frame_duration_tab.o`; clean rule removes `libavcodec/opus/*` clean suffix outputs.
- **Risks:** Misconfigured `CONFIG_*` flags can silently omit required modules; shared object reuse means ABI/API drift across files is sensitive.
- **Study notes:** Start here to map compile-time feature boundaries before reading C sources.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/celt.c`
- **Purpose:** Shared CELT band quantization and CELT bit-allocation logic used by both encoder and decoder paths.
- **Important symbols/config:** `ff_celt_quant_bands()`, `ff_celt_bitalloc()`, `NORMC`, `f->pulses`, `f->fine_bits`, `f->intensity_stereo`, `f->dual_stereo`, `f->remaining/remaining2`.
- **Dependencies:** `celt.h`, `pvq.h` (`quant_band` callback), `tab.h` static allocation/cap/range tables, `rc.h` bit accounting.
- **Integration role:** Core rate-distortion budget splitter for CELT; drives how many bits each band receives and how PVQ consumes them.
- **Risks:** Many intertwined counters in mixed units (bits vs 1/8 bits); easy off-by-one/underflow bugs in skip/intensity/dual-stereo decisions.
- **Study notes:** Track `tbits_8ths`, `total`, and `remaining2` through each bisection/skip phase to understand correctness.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/celt.h`
- **Purpose:** CELT public/internal interface and state layout for Opus CELT encode/decode.
- **Important symbols/config:** `CeltBlock`, `CeltFrame`, constants (`CELT_MAX_BANDS`, block sizes, fine-bit limits), enums (`CeltSpread`, `CeltBlockSize`), helpers `celt_rng`, `celt_renormalize_vector`.
- **Dependencies:** FFmpeg core types (`AVCodecContext`, `AVTXContext`, `AVFloatDSPContext`), Opus DSP/range coder (`dsp.h`, `rc.h`), libavutil tx/mem/math.
- **Integration role:** Shared contract consumed by `dec_celt.c`, `celt.c`, `pvq.c`, and encoder code.
- **Risks:** Large mutable state in one struct makes call ordering critical; channel/block assumptions are mostly runtime-checked, not type-enforced.
- **Study notes:** Read this header first to decode field meaning in `celt.c` and `dec_celt.c`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/dec.c`
- **Purpose:** Top-level Opus decoder orchestrating packet parsing, SILK/CELT/hybrid decoding, stream sync, and output mixing.
- **Important symbols/config:** `OpusContext`, `OpusStreamContext`, `opus_decode_packet()`, `opus_decode_subpacket()`, `opus_decode_frame()`, option `apply_phase_inv`.
- **Dependencies:** `parse.c` (`ff_opus_parse_packet/extradata`), `silk.c`, `dec_celt.c`, `rc.c`, `libswresample`, `AVAudioFifo`, `AVFloatDSP`.
- **Integration role:** Implements `ff_opus_decoder` codec entry, handles multistream channel mapping/gain, and redundancy frame fade logic.
- **Risks:** Complex delay bookkeeping (`delayed_samples`, `sync_buffer`, `celt_delay`) and redundancy crossfades are fragile to boundary conditions.
- **Study notes:** Follow control flow by mode (`SILK`, `HYBRID`, `CELT`) and then inspect error fallback paths (`AV_EF_EXPLODE` behavior).

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/dec_celt.c`
- **Purpose:** CELT frame decoder pipeline from entropy-coded parameters to PCM-domain output.
- **Important symbols/config:** `ff_celt_decode_frame()`, `celt_decode_coarse/fine/final_energy`, `celt_decode_tf_changes`, `parse_postfilter`, `process_anticollapse`, `celt_postfilter`.
- **Dependencies:** `celt.h` state, `tab.h` probability/model tables and windows, `pvq.h`, `rc.h`, `OpusDSP` hooks.
- **Integration role:** Called by `dec.c` for CELT or HYBRID high-band decoding; updates CELT history/energy for continuity.
- **Risks:** Bit-budget gating (`consumed + ... <= framebits`) and postfilter/history transitions can cause subtle artifacts if state desync occurs.
- **Study notes:** Validate frame lifecycle phases: flags -> energy -> TF -> bitalloc -> PVQ -> anti-collapse -> iMDCT -> postfilter/deemphasis.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/dsp.c`
- **Purpose:** Baseline C implementations of Opus DSP primitives and architecture dispatch.
- **Important symbols/config:** `postfilter_c`, `deemphasis_c`, `ff_opus_dsp_init()` with `ARCH_AARCH64/RISCV/X86` overrides.
- **Dependencies:** `dsp.h`, architecture-specific init units, `config.h`.
- **Integration role:** Supplies runtime function pointers used in CELT decode path (postfilter/deemphasis).
- **Risks:** Negative indexing in `postfilter_c` assumes caller-provided history padding is valid.
- **Study notes:** Compare C and SIMD implementations when investigating platform-specific audio differences.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/dsp.h`
- **Purpose:** Opus DSP function-pointer interface and init declarations.
- **Important symbols/config:** `OpusDSP` with `postfilter` and `deemphasis` callbacks; `ff_opus_dsp_init_*`.
- **Dependencies:** Consumed by CELT/SILK paths via `celt.h`/decoder init.
- **Integration role:** Abstraction boundary for CPU-optimized DSP backends.
- **Risks:** Signature mismatch across arch backends would be hard to detect at compile time if prototypes drift.
- **Study notes:** Use as the contract when tracing optimized kernels.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/enc.c`
- **Purpose:** FFmpeg Opus encoder (CELT-focused) with framing, psychoacoustic integration, and packet assembly.
- **Important symbols/config:** `OpusEncContext`, `opus_encode_init/frame/end`, `celt_encode_frame`, `opus_packet_assembler`, AVOptions `opus_delay`, `apply_phase_inv`.
- **Dependencies:** `enc_psy.c`, `pvq.c`, `celt.c` bitalloc/quant bands, `rc.c`, `audio_frame_queue`, `bufferqueue`, MDCT (`av_tx`).
- **Integration role:** Implements `ff_opus_encoder`; produces OpusHead extradata and packetized Opus bitstream.
- **Risks:** Manual queue/padding logic at flush and dynamic frame grouping can mis-handle tail samples if invariants break.
- **Study notes:** Start with `opus_encode_frame()` loop, then inspect per-frame CELT path and final packet TOC/lacing generation.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/enc.h`
- **Purpose:** Encoder constants, helper macros, and lightweight option/packet structs.
- **Important symbols/config:** `OPUS_BLOCK_SIZE`, `OPUS_SAMPLES_TO_BLOCK_SIZE`, `OPUS_MAX_LOOKAHEAD`, `OpusEncOptions`, `OpusPacketInfo`.
- **Dependencies:** `opus.h`, `libavfilter/bufferqueue.h`.
- **Integration role:** Shared definitions between encoder core and psychoacoustic module.
- **Risks:** Macro arithmetic assumptions (powers-of-two frame sizes) must remain aligned with CELT block enums.
- **Study notes:** Keep this open while reading frame-size and buffering logic in `enc.c`/`enc_psy.c`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/enc_psy.c`
- **Purpose:** Psychoacoustic analysis and packet decision engine for encoder frame sizing and per-band tuning.
- **Important symbols/config:** `ff_opus_psy_process`, `ff_opus_psy_celt_frame_init/process`, `celt_gauge_psy_weight`, searches for intensity/dual-stereo/TF, `lambda`.
- **Dependencies:** MDCT/window analysis, `CeltPVQ` cost probing via range-coder checkpoints, `enc_utils.h` Bessel filters, `tab.h`.
- **Integration role:** Chooses frame grouping/mode defaults and writes per-frame knobs (`alloc_boost`, `spread`, stereo decisions, transients).
- **Risks:** Heuristic-heavy and stateful (`lambda`, excitation filters, inflection points); quality regressions can occur without obvious correctness failures.
- **Study notes:** Separate “analysis window metrics” from “bitstream decision stages” when evaluating behavior changes.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/enc_psy.h`
- **Purpose:** Data structures/API for encoder psychoacoustic subsystem.
- **Important symbols/config:** `OpusPsyStep`, `OpusPsyContext`, per-band metrics arrays, stats (`avg_is_band`, `dual_stereo_used`), process/init/end APIs.
- **Dependencies:** `enc.h`, `celt.h`, `enc_utils.h`, tx/dsp infrastructure.
- **Integration role:** Shared contract between `enc.c` and `enc_psy.c`.
- **Risks:** Large fixed arrays and step ring indexing are error-prone under max-delay edge cases.
- **Study notes:** Map `buffered_steps`, `max_steps`, and `p.framesize` interactions first.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/enc_utils.h`
- **Purpose:** Inline Bessel filter utilities used by psychoacoustic excitation tracking.
- **Important symbols/config:** `FFBesselFilter`, `bessel_reinit`, `bessel_init`, `bessel_filter`.
- **Dependencies:** math + `opus.h`.
- **Integration role:** Lightweight signal-conditioning helper in `enc_psy.c`.
- **Risks:** Stability checks are simplistic thresholds; caller does not appear to branch on returned instability flag.
- **Study notes:** Useful target if tuning transient/change detection behavior.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/frame_duration_tab.c`
- **Purpose:** Central table mapping Opus config index to frame duration in 48 kHz samples.
- **Important symbols/config:** `ff_opus_frame_duration[32]`.
- **Dependencies:** Declared via `tab.h`; linked into parser/decoder/muxer static libs.
- **Integration role:** Used in packet parsing and muxing-related duration logic.
- **Risks:** Any table mismatch with spec impacts duration, buffering, and timestamping globally.
- **Study notes:** Cross-check with Opus TOC config semantics when debugging packet timing.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/opus.h`
- **Purpose:** Common Opus constants and enums shared across parser/codec modules.
- **Important symbols/config:** packet/frame limits (`OPUS_MAX_FRAME_SIZE`, `OPUS_MAX_FRAMES`, `OPUS_MAX_PACKET_DUR`), TS framing masks, `enum OpusMode`, `enum OpusBandwidth`, `opus_default_extradata`.
- **Dependencies:** Included nearly everywhere in Opus subdir.
- **Integration role:** Canonical shared protocol constants.
- **Risks:** Typo-prone enum `OPUS_BANDWITH_NB` naming must stay consistent with existing uses.
- **Study notes:** Baseline reference for mode/bandwidth branches in decode and parse code.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/parse.c`
- **Purpose:** Shared Opus packet and extradata parser for decoder and parser components.
- **Important symbols/config:** `ff_opus_parse_packet`, `ff_opus_parse_extradata`, Xiph lacing helpers, channel map reconstruction.
- **Dependencies:** `frame_duration_tab`, Vorbis channel layout data, `AVChannelLayout`, `opus.h/parse.h`.
- **Integration role:** Determines frame boundaries/sizes/mode and channel routing metadata used by decode pipeline.
- **Risks:** Complex bounds checks around lacing/self-delimiting/padding; malformed packets can stress edge paths.
- **Study notes:** Keep packet code cases (0/1/2/3) mentally separate; then follow channel map type branches (0/1/2/255).

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/parse.h`
- **Purpose:** Public structs and parser API declarations for Opus packet/ch-map metadata.
- **Important symbols/config:** `OpusPacket`, `ChannelMap`, `OpusParseContext`, parse function prototypes.
- **Dependencies:** `avcodec.h`, `opus.h`.
- **Integration role:** Shared schema between `parse.c`, decoder, and parser.
- **Risks:** Fixed-size arrays sized by `OPUS_MAX_FRAMES`; caller must honor bounds from parse results.
- **Study notes:** Reference when tracing `dec.c` multistream channel assignment.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/parser.c`
- **Purpose:** FFmpeg parser implementation to determine Opus frame boundaries and durations (including TS framing mode).
- **Important symbols/config:** `OpusParserContext`, `opus_find_frame_end`, `parse_opus_ts_header`, `set_frame_duration`, `ff_opus_parser`.
- **Dependencies:** `parse.c` APIs, parser framework (`parser_internal.h`), bytestream helpers.
- **Integration role:** Feeds demux/decode layers with packetized frame chunks and duration metadata.
- **Risks:** TS-framing autodetection and stateful frame combine logic can mis-sync on corrupted streams.
- **Study notes:** Verify `PARSER_FLAG_COMPLETE_FRAMES` vs incremental path behavior separately.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/pvq.c`
- **Purpose:** CELT PVQ core: pulse coding/decoding, band splitting, stereo coupling, spreading rotations, and quant-band recursion.
- **Important symbols/config:** `quant_band_template`, `celt_alg_quant/unquant`, `celt_encode/decode_pulses`, `celt_exp_rotation`, `ff_celt_pvq_init`.
- **Dependencies:** `tab.h` (PVQ tables), `rc.c`, `celt.h`, optional x86 acceleration hooks.
- **Integration role:** Invoked by `ff_celt_quant_bands` and encoder psycho tests; central quality/bitrate determinant.
- **Risks:** Deep recursive/branchy logic with many mode-dependent paths; hard to validate and easy to regress perceptually.
- **Study notes:** Study no-split vs split (time/stereo) paths first; then analyze pulse-index coding (`icwrsi/cwrsi`).

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/pvq.h`
- **Purpose:** PVQ context definition and quant-band function signature.
- **Important symbols/config:** `CeltPVQ`, aligned `qcoeff/hadamard_tmp`, `QUANT_FN` macro, init/uninit APIs.
- **Dependencies:** `celt.h`, `mem_internal.h`.
- **Integration role:** Interface layer between CELT bitalloc/quant logic and concrete PVQ implementation.
- **Risks:** Large fixed scratch arrays assume max band sizes; changing CELT limits requires synchronized updates.
- **Study notes:** Use this to decode callback parameter meanings in `celt.c` and `pvq.c`.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/rc.c`
- **Purpose:** Opus range coder implementation for both entropy-coded and raw tail bits.
- **Important symbols/config:** `ff_opus_rc_dec/enc_*` family, normalize/update helpers, Laplace/uniform/triangular codecs, `ff_opus_rc_enc_end`.
- **Dependencies:** `rc.h`, getbits and math helpers.
- **Integration role:** Fundamental bitstream codec used by SILK, CELT decode/encode, parser decisions in entropy domain.
- **Risks:** Arithmetic coder normalization/carry propagation is delicate; subtle bugs break full codec interoperability.
- **Study notes:** Track state tuple (`range`,`value`,`total_bits`,`rb`) and distinguish entropy stream vs rawbits stream clearly.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/rc.h`
- **Purpose:** Range coder types, inline tell/tell_frac, API declarations, and checkpoint macros.
- **Important symbols/config:** `OpusRangeCoder`, `RawBitsContext`, `opus_rc_tell`, `opus_rc_tell_frac`, `OPUS_RC_CHECKPOINT_*`.
- **Dependencies:** `get_bits.h`, `opus.h`.
- **Integration role:** Common contract for all Opus entropy operations.
- **Risks:** Checkpoint macros rely on full-struct memcpy rollback; expensive and easy to misuse if future state gets non-trivial pointers.
- **Study notes:** Essential for understanding encoder “try/rollback” decisions (e.g., coarse energy mode selection).

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/silk.c`
- **Purpose:** SILK decoder implementation (LP layer): LSF/LPC decode, excitation decode, voiced/unvoiced synthesis, stereo unmix.
- **Important symbols/config:** `SilkContext/SilkFrame`, `ff_silk_decode_superframe`, `silk_decode_frame`, `silk_decode_excitation`, LPC stability/stabilization helpers.
- **Dependencies:** `tab.h` large SILK codebooks/models, `rc.c`, Opus mode/bandwidth constants.
- **Integration role:** Used by `dec.c` for SILK and HYBRID low-band decoding; outputs 48k-domain float samples (after resampling in caller).
- **Risks:** Many spec-driven fixed-point style transforms in float/int mix; stability and clipping behavior are sensitive.
- **Study notes:** Follow per-frame stages: header flags -> gains/LPC -> pitch/LTP -> excitation -> synthesis -> optional MS unmix.

### FILE: `sources/multimedia/ffmpeg/libavcodec/opus/silk.h`
- **Purpose:** SILK decoder API and key constants.
- **Important symbols/config:** `SILK_HISTORY`, `SILK_MAX_LPC`, opaque `SilkContext`, init/free/flush/decode prototypes.
- **Dependencies:** `opus.h`, `rc.h`.
- **Integration role:** Boundary between `dec.c` and SILK internals.
- **Risks:** API assumes caller-managed channel/bandwidth correctness; invalid params are runtime errors.
- **Study notes:** Minimal surface; pair with `silk.c` for behavior details.

