# Research: sources/multimedia/ffmpeg/libavcodec/pthread_internal.h

Source group: `group-023369-ae4a565e3896`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavcodec/psd.c`
- **Purpose:** Implements FFmpeg’s PSD still-image decoder (header parse, compression handling, pixel-format mapping, frame output).
- **Important symbols/config:** `PSDContext`, `decode_header`, `decode_rle`, `decode_frame`; enums `PsdCompr` and `PsdColorMode`; supports RAW/RLE, rejects ZIP modes (`AVERROR_PATCHWELCOME`).
- **Dependencies:** `bytestream2` for parsing, `ff_set_dimensions`, `ff_get_buffer`, `AV_RB16/AV_WB16`, palette handling (`AVPALETTE_SIZE`), codec registration via `FFCodec`.
- **Integration role:** Bridges PSD channel/interleaving model to FFmpeg pixel formats (`GBRP/GBRAP`, `GRAY`, `PAL8`, etc.), including CMYK-to-GBR conversion and optional alpha channel handling.
- **Risks:** Large intermediate allocation (`uncompressed_size`), complex bounds logic in RLE decode (`target_index` checks), limited format support (no ZIP, partial color-mode support), and behavior differences for layered PSDs (`layer_count < 0` path).
- **Study notes:** Track channel-order remap (`eq_channel`), CMYK conversion math, and where `layer_count` affects alpha/pix_fmt selection.

### `sources/multimedia/ffmpeg/libavcodec/psymodel.c`
- **Purpose:** Core psychoacoustic model context setup/teardown and channel-group wiring for encoders.
- **Important symbols/config:** `ff_psy_init`, `ff_psy_find_group`, `ff_psy_end`; model dispatch currently only selects `ff_aac_psy_model` by `codec_id`.
- **Dependencies:** `FFPsyContext` API from `psymodel.h`, `av_calloc`/`av_memdup`, encoder `AVCodecContext`.
- **Integration role:** Shared infra layer used by codec-specific psy models; maps channels into groups including “virtual” coupling channels.
- **Risks:** Assumes model exists after switch; group mapping correctness depends on caller-provided `group_map/num_groups`; memory ownership spans multiple duplicated arrays.
- **Study notes:** Verify how `num_ch * 2` channel-pointer allocation is consumed by AAC coupling logic.

### `sources/multimedia/ffmpeg/libavcodec/psymodel.h`
- **Purpose:** Public internal header defining psychoacoustic data structures, macros, and model interface callbacks.
- **Important symbols/config:** `FFPsyContext`, `FFPsyModel`, `FFPsyWindowInfo`, `FFPsyBand`; AAC cutoff macros (`AAC_CUTOFF_FROM_BITRATE`, `AAC_CUTOFF`); limits `PSY_MAX_BANDS`, `PSY_MAX_CHANS`.
- **Dependencies:** `avcodec.h`, codec flags/channel layout/sample-rate fields.
- **Integration role:** Contract between generic psy framework and codec-specific implementations (AAC and potentially others).
- **Risks:** Macro-based cutoff heuristics are dense and easy to misread; hard limits may constrain future codec/channel variants.
- **Study notes:** Map each callback (`window`, `analyze`, `end`) to where encoder pipelines consume band thresholds/entropy.

### `sources/multimedia/ffmpeg/libavcodec/pthread.c`
- **Purpose:** Top-level threading mode selection plus generic pthread init/free helpers for codec structs.
- **Important symbols/config:** `validate_thread_parameters`, `ff_thread_init`, `ff_thread_free`, `ff_pthread_init`, `ff_pthread_free`; `MAX_AUTO_THREADS`.
- **Dependencies:** codec capabilities (`FRAME_THREADS`, `SLICE_THREADS`), internal caps (`FF_CODEC_CAP_AUTO_THREADS`), pthread primitives.
- **Integration role:** Entry point used by codec open/close path to choose and bootstrap frame-vs-slice threading.
- **Risks:** Behavior depends on capability/flag combinations (`LOW_DELAY`, `CHUNKS`); offset-array based mutex/cond lifecycle is brittle if struct layouts drift.
- **Study notes:** Understand sentinel-based offset arrays in tandem with `pthread_internal.h`.

### `sources/multimedia/ffmpeg/libavcodec/pthread_frame.c`
- **Purpose:** Full frame-threading engine for decoders: worker lifecycle, packet submission, context propagation, progress signaling, and teardown.
- **Important symbols/config:** `PerThreadContext`, `FrameThreadContext`, `frame_worker_thread`, `submit_packet`, `ff_thread_receive_frame`, `ff_thread_finish_setup`, `ff_frame_thread_init/free`, progress APIs.
- **Dependencies:** pthread + C11 atomics, decode internals (`ff_decode_receive_frame_internal`), hwaccel internals, `AVPacket`/`AVFrame`, buffer pool/refstruct sync.
- **Integration role:** Critical concurrency layer between user-facing decode API and codec worker contexts; enforces ordering and state sync across threads.
- **Risks:** High complexity synchronization (multiple mutexes/conds + atomics), hwaccel thread-safety transitions, async serialization lock correctness, subtle state machine (`INPUT_READY/SETTING_UP/SETUP_FINISHED`).
- **Study notes:** Trace packet flow (`ff_decode_get_packet` -> `submit_packet` -> worker -> `DecodedFrames`) and hwaccel stash/transfer semantics for thread-unsafe accelerators.

### `sources/multimedia/ffmpeg/libavcodec/pthread_internal.h`
- **Purpose:** Internal threading declarations/macros shared by frame/slice threading modules.
- **Important symbols/config:** `MAX_AUTO_THREADS`, init/free APIs, `THREAD_SENTINEL`, `DEFINE_OFFSET_ARRAY`.
- **Dependencies:** `avcodec.h`, pthread helpers implemented in `pthread.c`.
- **Integration role:** Defines common contract for deterministic init/destroy of embedded mutex/cond members.
- **Risks:** Sentinel scheme forbids offset 0 placement and depends on correct count-field type/location.
- **Study notes:** Keep struct offset arrays updated whenever mutex/cond members are reordered.

### `sources/multimedia/ffmpeg/libavcodec/pthread_slice.c`
- **Purpose:** Slice-thread execution wrapper using `AVSliceThread`.
- **Important symbols/config:** `SliceThreadContext`, `thread_execute`, `thread_execute2`, `ff_slice_thread_execute_with_mainfunc`, `ff_slice_thread_init/free`.
- **Dependencies:** `libavutil/slicethread`, codec execute callbacks, CPU-count heuristic.
- **Integration role:** Replaces `avctx->execute/execute2` with threaded variants when slice threading is active.
- **Risks:** Job-count/size contracts must match codec expectations; fallback behavior differs when thread creation returns <=1.
- **Study notes:** Compare with frame-thread path: slice threading parallelizes jobs inside one frame, not packet/frame pipeline stages.

### `sources/multimedia/ffmpeg/libavcodec/ptx.c`
- **Purpose:** Decoder for V.Flash PTX image packets (RGB15/BGR555LE path).
- **Important symbols/config:** `ptx_decode_frame`; fixed offset expectation (`0x2c`), packet header-derived width/height/BPP.
- **Dependencies:** `AV_RL16`, `ff_set_dimensions`, `ff_get_buffer`.
- **Integration role:** Lightweight image codec plug-in returning single-frame video images.
- **Risks:** Minimal format coverage (only 2-byte pixels), trusts simple packet layout; returns warning for incomplete payload but still outputs partial frame.
- **Study notes:** Good reference for minimal FFmpeg image decoder structure.

### `sources/multimedia/ffmpeg/libavcodec/put_bits.h`
- **Purpose:** Core bitstream writer API used by many encoders.
- **Important symbols/config:** `PutBitContext`; `init_put_bits`, `put_bits`, `put_bits32/63/64`, `flush_put_bits`, `align_put_bits`; architecture-specific `BitBuf` (32/64-bit) and LE/BE writer branches.
- **Dependencies:** `intreadwrite`, assertions, compile-time `BITSTREAM_WRITER_LE`, architecture config.
- **Integration role:** Low-level primitive for emitting variable-length syntax elements into packet buffers.
- **Risks:** Undefined behavior if caller violates preconditions (bit widths, flush/alignment assumptions, buffer size management); silent corruption risk in misuse paths.
- **Study notes:** Distinguish “checked” public helpers vs `put_bits_no_assert`; understand buffer-left/count helpers for safe caller-side framing.

### `sources/multimedia/ffmpeg/libavcodec/put_golomb.h`
- **Purpose:** Exp-Golomb and Rice code emit helpers built on `put_bits`.
- **Important symbols/config:** `set_ue_golomb`, `set_ue_golomb_long`, `set_se_golomb`, `set_te_golomb`, `set_ur_golomb`, `set_ur_golomb_jpegls`, `set_sr_golomb`; lookup `ff_ue_golomb_len`.
- **Dependencies:** `put_bits.h`, `av_log2`, fixed tables.
- **Integration role:** Shared entropy-writing utility layer for codecs with Golomb-coded syntax (e.g., H.26x-related paths, FFV1/JPEG-LS style).
- **Risks:** Caller must enforce legal ranges; invalid `range/i/k/limit` combinations can break stream conformance.
- **Study notes:** Note separate implementations for generic Rice and JPEG-LS variant unary handling.

### `sources/multimedia/ffmpeg/libavcodec/qcelpdata.h`
- **Purpose:** Static constants and bit-unpack maps for QCELP decoder.
- **Important symbols/config:** `QCELPFrame`, `QCELPBitmap`, per-rate bitmap tables, LSP VQ tables (`qcelp_lspvq*`), gain/codebook tables (`qcelp_g12ga`, `qcelp_rate_*_codebook`), tuning constants.
- **Dependencies:** QCELP decoder logic (`qcelpdec.c`) and TIA/EIA/IS-733 spec mappings.
- **Integration role:** Central data source for bitfield extraction and synthesis parameters across all QCELP rates.
- **Risks:** Table-driven code is sensitive to indexing/rate mismatch; comments imply spec quirks and deliberate field reuse hacks (`cbsign[15]` as seed).
- **Study notes:** Validate table-to-spec mapping when debugging decode mismatches.

### `sources/multimedia/ffmpeg/libavcodec/qcelpdec.c`
- **Purpose:** Full QCELP/PureVoice speech decoder with packet-rate detection, erasure recovery, codebook/pitch synthesis, LPC interpolation, and postfilter.
- **Important symbols/config:** `QCELPContext`, `determine_bitrate`, `decode_lspf`, `decode_gain_and_index`, `compute_svector`, `apply_pitch_filters`, `interpolate_lpc`, `postfilter`, `qcelp_decode_frame`.
- **Dependencies:** CELP/ACELP/LSP helper modules, `qcelpdata.h`, float DSP helpers, bitreader.
- **Integration role:** Converts variable-rate QCELP packets into 8kHz mono float PCM frames (160 samples each), with robust IFQ/erasure path.
- **Risks:** Complex stateful error concealment (`erasure_count`, predictor memories), multiple spec-derived heuristics, subtle bitrate-byte vs packet-size consistency checks.
- **Study notes:** Follow main decode order: unpack -> sanity checks -> gain/vector -> LSP -> pitch filters -> LPC synth -> postfilter -> state update.

### `sources/multimedia/ffmpeg/libavcodec/qdm2.c`
- **Purpose:** QDM2 audio decoder combining subpacket parsing, tone/noise modeling, FFT synthesis, MPEG-like synthesis filter, and output soft-clipping.
- **Important symbols/config:** `QDM2Context`; subpacket types 9–16+ handling; `qdm2_decode_super_block`, `process_subpacket_*`, `qdm2_decode_fft_packets`, `qdm2_fft_tone_synthesizer`, `qdm2_synthesis_filter`, `qdm2_decode`.
- **Dependencies:** `qdm2_tablegen.h` (runtime/hardcoded tables + VLCs), RDFT (`av_tx`), MPEG audio synth DSP (`mpadsp`), bitstream readers.
- **Integration role:** Decodes one compressed checksum-sized block into 16 subframes per packet call; mixes FFT and subband synthesis paths.
- **Risks:** Large, historically partial implementation (`PATCHWELCOME`, `SAMPLES_NEEDED` paths), many error-prone table indices, and complex control flow across packet lists/types; possible latent bugs in less-tested branches.
- **Study notes:** Key architecture: superblock parse -> classify subpackets into lists B/D -> update tone-level/coding methods -> generate FFT coefficients/tones -> RDFT -> optional synth filter -> clip.

### `sources/multimedia/ffmpeg/libavcodec/qdm2_tablegen.c`
- **Purpose:** Offline generator program to emit hardcoded QDM2 tables/VLC structures.
- **Important symbols/config:** `main`, calls `softclip_table_init`, `rnd_table_init`, `init_noise_samples`, `qdm2_init_vlc`, then `WRITE_*` macros.
- **Dependencies:** `tableprint_vlc.h`, `qdm2_tablegen.h`, build-time tooling.
- **Integration role:** Produces `qdm2_tables.h` content when hardcoded tables are desired.
- **Risks:** Build-tool only; mismatch between generated and runtime expectations can break decoder determinism.
- **Study notes:** Useful for validating dynamic-table code paths against generated static assets.

### `sources/multimedia/ffmpeg/libavcodec/qdm2_tablegen.h`
- **Purpose:** Dual-mode table/VLC provider for QDM2 (`CONFIG_HARDCODED_TABLES` switch).
- **Important symbols/config:** Dynamic init functions (`softclip_table_init`, `rnd_table_init`, `init_noise_samples`, `qdm2_init_vlc`), static arrays (`qdm2_table`, VLC handles), `build_vlc`.
- **Dependencies:** `qdm2data.h`, VLC init API (`ff_vlc_init_from_lengths`).
- **Integration role:** Supplies decoder with initialized lookup tables regardless of compile-time hardcoding strategy.
- **Risks:** Static buffer sizing (`qdm2_table[3838]`) must remain aligned with VLC needs; compile-time mode divergence can hide bugs.
- **Study notes:** Compare dynamic vs hardcoded paths during reproducibility/debug efforts.

### `sources/multimedia/ffmpeg/libavcodec/qdm2data.h`
- **Purpose:** Raw constant tables for QDM2 VLCs, dequantization, tone envelopes, coding-method defaults, and FFT helper mappings.
- **Important symbols/config:** `tab_*` VLC code-length tables, `fft_*` tables, `coeff_per_sb_*`, `dequant_table`, `coding_method_table`, `fft_tone_*`, `sb_noise_attenuation`, `fft_subpackets`.
- **Dependencies:** Consumed by `qdm2_tablegen.h` and ultimately `qdm2.c`.
- **Integration role:** Encodes codec-specific statistical/synthesis knowledge used across all decode stages.
- **Risks:** Very high coupling to decoder math/indexing; off-by-one or table-edit mistakes can cause subtle artifacts or hard failures.
- **Study notes:** Treat as authoritative constants; any refactor should include strict bit-exact regression tests against known QDM2 samples.

