# Research: sources/multimedia/ffmpeg/libavfilter/af_anequalizer.c

Source group: `group-023494-f28b9e2ca9ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/af_aiir.c`
- **Purpose:** Configurable IIR filter (`aiir`) supporting multiple coefficient representations (TF/ZP/PR/PD/SP/LL), multiple processing topologies (direct/serial/parallel/lattice), optional dry/wet mix, and optional response-plot video output.
- **Important symbols/config:** `AudioIIRContext`, per-channel `IIRChannel`, macro-generated per-sample kernels (`IIR_CH`, `SERIAL_IIR_CH`, `PARALLEL_IIR_CH`, `LATTICE_IIR_CH`), options `format`, `process`, `precision`, `normalize`, `response`, `mix`, `dry`, `wet`.
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `filters.h`, `audio.h`, `video.h`), `libavutil` parsers/memory/string/math helpers, CGA font data for text drawing.
- **Integration role:** Dynamic outputs: audio always, optional video response pad; uses `ff_filter_execute` for per-channel parallelism; parses user coefficient strings at `config_output`, selects function pointer kernel by sample format + process mode.
- **Risks:** Numerical instability with bad poles (warn-only in some paths), heavy `memmove` in direct/lattice sample loops, many conversion branches with partial implementation (`AVERROR_PATCHWELCOME` paths), clipping possible in integer modes, complex-conjugate assumptions required for some conversions.
- **Study notes:** Trace setup pipeline in `config_output` (parse -> convert -> normalize -> choose kernel) before touching DSP loops; `decompose_zp2biquads` and `convert_serial2parallel` are key for topology conversion correctness.

## `sources/multimedia/ffmpeg/libavfilter/af_alimiter.c`
- **Purpose:** Lookahead limiter (`alimiter`) with attack/release shaping, optional auto-release (`asc`), optional auto-level, and optional latency compensation.
- **Important symbols/config:** `AudioLimiterContext` ring buffer (`buffer`, `pos`, `nextpos/nextdelta`), gain envelope state (`att`, `delta`), options `limit`, `attack`, `release`, `asc`, `asc_level`, `level`, `latency`.
- **Dependencies:** `AVFifo` for PTS/sample metadata queue, core audio filter APIs, double-precision sample format only.
- **Integration role:** Single-input/single-output audio filter; `config_input` allocates lookahead structures; `request_frame` pads tail on EOF when latency compensation enabled.
- **Risks:** Complex envelope scheduling logic is stateful and fragile; many tiny-threshold clamps to avoid denormals/edge drift; incorrect attack/release settings can produce pumping or unexpected transient handling.
- **Study notes:** Validate timing/PTS behavior with synthetic impulses and EOF-padding cases; check `nextpos/nextdelta` queue semantics before modifying limiter behavior.

## `sources/multimedia/ffmpeg/libavfilter/af_amerge.c`
- **Purpose:** Merges multiple audio inputs into one multichannel packed stream (`amerge`) by channel concatenation/re-routing.
- **Important symbols/config:** `AMergeContext` (`nb_inputs`, `route[]`, `layout_mode`), `copy_samples()` inner copier, layout modes `legacy/reset/normal`.
- **Dependencies:** Channel-layout negotiation helpers in `formats.h`, `libavutil/channel_layout`, packed sample formats only (`U8/S16/S32/FLT/DBL`).
- **Integration role:** Dynamic input pads created at init; `activate()` waits until all inputs have enough queued samples, then emits synchronized merged frames.
- **Risks:** Only packed formats supported; layout inference in `legacy` can remap/normalize unexpectedly when layouts overlap; output stops when any input status ends once queues deplete.
- **Study notes:** Pay attention to `route` construction in `query_formats` for channel ordering guarantees; behavior differs materially by `layout_mode`.

## `sources/multimedia/ffmpeg/libavfilter/af_amix.c`
- **Purpose:** Weighted summing mixer (`amix`) for multiple inputs with optional normalization and dropout transition smoothing.
- **Important symbols/config:** `MixContext` FIFOs per input, `FrameList` for input0 PTS/frame-size tracking, options `weights`, `normalize`, `duration`, `dropout_transition`.
- **Dependencies:** `AVAudioFifo`, `AVFloatDSPContext` vector MAC ops, dynamic input pads.
- **Integration role:** Buffers each input independently, mixes when enough aligned samples exist, derives output timing from first input tracking list.
- **Risks:** PTS sync depends on `FrameList` correctness; duration-mode EOF policy can surprise users (`shortest/first/longest`); runtime weight changes affect normalization state and transitions.
- **Study notes:** Review `calculate_scales()` and `output_frame()` together; they govern gain continuity when inputs end or weights change.

## `sources/multimedia/ffmpeg/libavfilter/af_amultiply.c`
- **Purpose:** Multiplies two audio streams sample-by-sample (`amultiply`).
- **Important symbols/config:** `AudioMultiplyContext` stores pending frame per input and DSP context; uses `vector_fmul`/`vector_dmul`.
- **Dependencies:** `AVFloatDSPContext`, dual-input activation framework, float/double (planar/packed) sample formats.
- **Integration role:** Waits until both inputs can provide same sample count, computes elementwise product, outputs frame with first input timing.
- **Risks:** Synchronization is strict (min queued samples), so upstream mismatch can increase latency/backpressure; no explicit channel-layout conversion.
- **Study notes:** Simple but timing-sensitive; verify expected behavior when one input ends early.

## `sources/multimedia/ffmpeg/libavfilter/af_anequalizer.c`
- **Purpose:** Multi-band high-order parametric EQ (`anequalizer`) applying per-channel cascaded 4th-order sections; optional response-curve video output.
- **Important symbols/config:** `EqualizatorFilter`, `FoSection`, filter types `BUTTERWORTH/CHEBYSHEV1/CHEBYSHEV2`, options `params`, `curves`, `fscale`, `mgain`, `colors`.
- **Dependencies:** Math-heavy coefficient design routines, per-channel slice threading (`ff_filter_execute`), optional RGBA drawing.
- **Integration role:** Parses textual band spec (`cX f= w= g= [t=]`) at input config, processes audio in-place (writable required), optional secondary video pad shows aggregate response.
- **Risks:** Stateful IIR sections per filter/channel; bad user params are “ignored” for out-of-range cases rather than hard fail in some paths; runtime `change` command mutates live filter.
- **Study notes:** Keep parser and section state coupling in mind; curve rendering and DSP share the same `filters[]` model.

## `sources/multimedia/ffmpeg/libavfilter/af_anlmdn.c`
- **Purpose:** Non-Local Means audio denoiser (`anlmdn`) for FLTP, with input/output/noise modes.
- **Important symbols/config:** `AudioNLMeansContext` parameters (`a`, `pd`, `rd`, `m`, `om`), derived window sizes (`K/S/H/N`), LUTs (`weight_lut`), DSP hooks (`compute_distance_ssd`, `compute_cache`).
- **Dependencies:** Custom DSP layer in `af_anlmdndsp.h`, frame buffering for rolling windows and cached distances, slice threading by channel.
- **Integration role:** `activate()` consumes fixed `H` samples per step, updates rolling window/cache, computes weighted reconstruction per sample neighborhood.
- **Risks:** Computationally expensive for large patch/research settings; memory footprint scales with `S/N/channels`; runtime parameter changes trigger buffer/LUT reconfiguration.
- **Study notes:** The cache update path (`compute_cache`) is key optimization versus full recomputation; verify boundary handling when `H` > incoming frame sizes.

## `sources/multimedia/ffmpeg/libavfilter/af_anlmdndsp.h`
- **Purpose:** Declares DSP abstraction for `anlmdn` core kernels.
- **Important symbols/config:** `AudioNLMDNDSPContext` function pointers `compute_distance_ssd` and `compute_cache`; init hooks `ff_anlmdn_init`, `ff_anlmdn_init_x86`.
- **Dependencies:** Used by `af_anlmdn.c`; optional arch-specific override on x86.
- **Integration role:** Separates algorithm control flow from SIMD-optimized primitives.
- **Risks:** ABI/contract mismatch between C fallback and SIMD impl would corrupt denoiser output.
- **Study notes:** Any optimization work should preserve exact semantics of cache rolling update.

## `sources/multimedia/ffmpeg/libavfilter/af_anlms.c`
- **Purpose:** Adaptive filter pair: NLMS (`anlms`) and NLMF (`anlmf`) using input + desired streams.
- **Important symbols/config:** `AudioNLMSContext` (`order`, `mu`, `eps`, `leakage`, `output_mode`, `precision`), template-generated kernels via `anlms_template.c` for 32/64-bit paths.
- **Dependencies:** `AVFloatDSPContext`, dual-input synchronization, sample-format negotiation (auto/float/double depending filter).
- **Integration role:** Allocates persistent adaptive state buffers (`delay`, `coeffs`, `offset`, `tmp`), runs per-channel threaded adaptive update each frame.
- **Risks:** Adaptive algorithms are sensitive to parameter stability; large `order` raises CPU/memory cost; template code hides core math outside this file.
- **Study notes:** Read `anlms_template.c` to understand actual update equations and output-mode semantics.

## `sources/multimedia/ffmpeg/libavfilter/af_anull.c`
- **Purpose:** No-op pass-through filter (`anull`).
- **Important symbols/config:** `ff_af_anull` only; metadata-only flag set.
- **Dependencies:** Default audio filter pads only.
- **Integration role:** Utility node for graph editing/debugging without changing audio.
- **Risks:** Minimal; mostly graph-structure convenience.
- **Study notes:** Useful control filter when isolating behavior in complex filtergraphs.

## `sources/multimedia/ffmpeg/libavfilter/af_apad.c`
- **Purpose:** Pads audio stream with silence (`apad`) to fixed added length or minimum total length/duration.
- **Important symbols/config:** `APadContext` (`packet_size`, `pad_len`, `whole_len`, duration variants, `next_pts`, EOF state), options enforce mutual exclusion (`pad_len` vs `whole_len`).
- **Dependencies:** Default audio input, custom activate loop, silence fill via `av_samples_set_silence`.
- **Integration role:** Forwards real input until EOF, then emits synthetic silent frames until target reached.
- **Risks:** Misconfiguration ambiguity avoided only for one pair (`whole_len` + `pad_len`); PTS continuity depends on upstream timestamps.
- **Study notes:** Check interactions between sample-count and duration options in `config_output`.

## `sources/multimedia/ffmpeg/libavfilter/af_aphaser.c`
- **Purpose:** Phaser effect using modulated delay line feedback (`aphaser`).
- **Important symbols/config:** `AudioPhaserContext` with delay/modulation buffers, gains/decay/speed/type; macro-generated kernels for planar/packed and multiple sample types.
- **Dependencies:** Wave-table generator (`generate_wave_table.h`), various integer/float sample formats.
- **Integration role:** `config_output` builds LFO modulation table and dispatches function pointer; per-frame processing applies delayed feedback per sample.
- **Risks:** Gain/decay combinations can clip (warned at init); memory scales with delay and channels; integer formats rely on implicit cast saturation behavior.
- **Study notes:** Validate modulation indexing (`MOD`) and delay-buffer wrapping when changing effect depth logic.

## `sources/multimedia/ffmpeg/libavfilter/af_apsyclip.c`
- **Purpose:** Psychoacoustic clipper (`apsyclip`) that iteratively reduces peaks while constraining spectral distortion under masking thresholds.
- **Important symbols/config:** `AudioPsyClipContext` (`clip_level`, `adaptive`, `iterations`, `diff_only`, `auto_level`), FFT buffers/state, Hann windows, spread/margin tables, TX contexts.
- **Dependencies:** `libavutil/tx` FFT API, FLTP only, per-channel threaded processing.
- **Integration role:** Block-based overlap processing: window -> FFT -> masking curve -> iterative clip/distortion limiting -> IFFT -> overlap-add.
- **Risks:** High algorithmic complexity; many per-channel buffers and FFT contexts; heuristic adaptation (`mask_curve_shift`) may trade peak control vs distortion audibility unpredictably on edge content.
- **Study notes:** Start with `feed()` end-to-end; it is the algorithm center and ties all helper stages together.

## `sources/multimedia/ffmpeg/libavfilter/af_apulsator.c`
- **Purpose:** Stereo pulsator/tremolo effect with configurable LFO shape and timing units.
- **Important symbols/config:** `SimpleLFO`, `AudioPulsatorContext`; modes `sine/triangle/square/sawup/sawdown`; timing via `bpm/ms/hz`; fixed stereo + double sample format.
- **Dependencies:** Channel-layout constraint to stereo, scalar per-sample LFO evaluation.
- **Integration role:** Computes per-channel modulation each sample, mixes with dry component according to `amount`.
- **Risks:** Restricted format/layout (DBL stereo only); duplicate option names (`bpm/ms/hz`) used both in unit selector and value fields can be confusing.
- **Study notes:** `config_input` maps timing mode to effective frequency; verify CLI option parsing behavior when extending options.

## `sources/multimedia/ffmpeg/libavfilter/af_aresample.c`
- **Purpose:** Audio resampler wrapper (`aresample`) around `libswresample`, handling format/rate/layout conversion and buffering/flush.
- **Important symbols/config:** `AResampleContext` (`sample_rate_arg`, `ratio`, `swr`, `next_pts`, `more_data`), child AVOptions via swr class exposure.
- **Dependencies:** `libswresample` (`SwrContext`), channel-layout/sample-format negotiation utilities.
- **Integration role:** `query_formats` exposes broad input compatibility and constrained output if options set; `activate` drains internal swr buffers, consumes input, flushes at EOF.
- **Risks:** Timestamp correctness relies on `swr_next_pts` and time-base rescaling; side-data/channel-dependent metadata must be pruned on layout change; buffering may emit variable frame sizes.
- **Study notes:** Debugging drift/latency issues should focus on `filter_frame()` PTS path and `flush_frame()` behavior.

## `sources/multimedia/ffmpeg/libavfilter/af_arls.c`
- **Purpose:** Adaptive Recursive Least Squares filter (`arls`) using input + desired streams, with multiple output modes.
- **Important symbols/config:** `AudioRLSContext` (`order`, `lambda`, `delta`, `precision`, `output_mode`), state matrices/vectors (`p`, `dp`, `gains`, `u`, `coeffs`, `delay`), template kernels in `arls_template.c`.
- **Dependencies:** `AVFloatDSPContext`, dual-input activation, precision-based format negotiation.
- **Integration role:** Allocates large persistent per-channel state at output config, initializes covariance matrix diagonal with `delta`, runs threaded channel kernels each frame.
- **Risks:** O(order²) memory/compute per channel due to matrix state; numerical sensitivity to `lambda/delta`; hidden core math in templates complicates quick auditing.
- **Study notes:** Read `arls_template.c` for update equations and stabilization logic before tuning defaults or adding modes.

