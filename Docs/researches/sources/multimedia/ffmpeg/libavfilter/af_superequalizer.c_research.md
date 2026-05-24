# Research: sources/multimedia/ffmpeg/libavfilter/af_superequalizer.c

Source group: `group-023499-1f4661be69ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/af_speechnorm.c`
- **Purpose:** Speech-oriented dynamic normalization using per-channel period analysis and adaptive gain.
- **Important symbols/config:** `SpeechNormalizerContext`, `ChannelContext`, `PeriodItem`, options (`peak`, `expansion`, `compression`, `threshold`, `raise`, `fall`, `channels`, `invert`, `link`, `rms`), `MAX_ITEMS`, `MIN_PEAK`.
- **Dependencies:** `bufferqueue.h` (`FFBufQueue`), FFmpeg filter/audio core, channel-layout helpers, float math.
- **Integration role:** Stateful audio filter with queued input and delayed emission; supports FLTP/DBLP planar formats; optional linked-channel gain behavior.
- **Risks:** Large per-channel period ring (`MAX_ITEMS`) can be memory-heavy; correctness depends on period bookkeeping invariants/asserts; runtime channel-layout parsing in `activate()` is sensitive to command use.
- **Study notes:** `analyze_channel_*` builds sign/period segments; `next_gain()` is central policy; `available_samples()` gates when buffered frames can be safely processed.

### `sources/multimedia/ffmpeg/libavfilter/af_stereotools.c`
- **Purpose:** Swiss-army stereo processor (LR/MS transforms, balance/pan, base width, delay, phase, mute, softclip).
- **Important symbols/config:** `StereoToolsContext`, `mode` enum values (`lr>lr`, `lr>ms`, etc.), `bmode_in/out` (`balance|amplitude|power`), `sc_level`, phase coefficients.
- **Dependencies:** Stereo-only channel layout, DBL sample format, trigonometric functions.
- **Integration role:** Single-frame processor (`filter_frame`) applying ordered operations from input gain/balance through mode matrix, spatial transforms, output gain/balance.
- **Risks:** Many stacked nonlinear/phase operations can clip or create mono compatibility issues; delay ring state (`buffer`,`pos`) must remain consistent across runtime reconfiguration.
- **Study notes:** `process_command()` re-runs `config_input()` so runtime option updates recompute derived coefficients.

### `sources/multimedia/ffmpeg/libavfilter/af_stereowiden.c`
- **Purpose:** Stereo widening via crossfeed suppression plus delayed opposite-channel feedback.
- **Important symbols/config:** `StereoWidenContext`, options `delay`, `feedback`, `crossfeed`, `drymix`, circular `buffer/cur/length`.
- **Dependencies:** Stereo-only FLT packed samples.
- **Integration role:** Per-sample transform with one delay-line state shared across frames.
- **Risks:** Aggressive `feedback/crossfeed` can destabilize perceived image or increase cancellation artifacts; delay length only set at config-time.
- **Study notes:** Runtime commands are supported for non-`delay` controls (consistent with option flags and config behavior).

### `sources/multimedia/ffmpeg/libavfilter/af_superequalizer.c`
- **Purpose:** 18-band equalizer implemented as FIR in frequency domain (RDFT overlap-add style).
- **Important symbols/config:** `SuperEqualizerContext`, `NBANDS=17` (+1 edge), per-band gains `1b..18b`, Kaiser-window-related helpers (`izero`, `alpha`, `win`), `make_fir()`.
- **Dependencies:** `libavutil/tx` RDFT API, FLTP planar audio, FFT-domain complex multiplication.
- **Integration role:** Precomputes FIR response at output config; processes fixed sample quanta (`winlen`) in `activate()`.
- **Risks:** Latency/blocking behavior due to fixed window consumption; numeric behavior depends on band configuration and sample rate; no runtime command handler in this snippet.
- **Study notes:** `s->out` stores overlap tail per channel; `filter_frame()` writes current output then shifts saved tail.

### `sources/multimedia/ffmpeg/libavfilter/af_surround.c`
- **Purpose:** FFT-domain upmixer/soundfield mapper from selected input layouts to richer surround layouts.
- **Important symbols/config:** `AudioSurroundContext`, channel maps (`ch_map`, `sc_map`), options for per-channel input/output levels, spread (`f_x/f_y`), `angle`, `focus`, LFE controls, window/overlap settings.
- **Dependencies:** `libavutil/tx`, `window_func.h`, slice threading, FLTP planar audio, explicit layout negotiation.
- **Integration role:** Windowed STFT -> spatial factor computation -> per-output spectral synthesis -> overlap-add IFFT.
- **Risks:** High complexity/state footprint; unsupported in/out layout combinations fail at init; parameter changes affect hop/window behavior and may alter continuity.
- **Study notes:** `filter_*` family extracts spatial cues; `upmix_*` functions map magnitudes/phases into target channels; `process_command()` refreshes spread and level tables.

### `sources/multimedia/ffmpeg/libavfilter/af_tremolo.c`
- **Purpose:** Amplitude modulation (tremolo) using a precomputed sinusoidal envelope table.
- **Important symbols/config:** `TremoloContext`, options `f` (Hz), `d` (depth), `table/table_size/index`.
- **Dependencies:** DBL packed audio.
- **Integration role:** Lightweight per-sample scalar multiply across all channels.
- **Risks:** Very high `freq` reduces table size and may produce coarse modulation; no runtime command path here.
- **Study notes:** Envelope offset logic keeps modulation positive for typical depth settings.

### `sources/multimedia/ffmpeg/libavfilter/af_vibrato.c`
- **Purpose:** Pitch modulation effect via variable delay-line read with interpolation.
- **Important symbols/config:** `VibratoContext`, per-channel circular buffers `buf`, modulation `wave_table`, `depth/freq`.
- **Dependencies:** `generate_wave_table.h`, DBLP planar audio.
- **Integration role:** For each sample, reads delayed/interpolated past sample, writes current sample into ring buffer.
- **Risks:** Delay depth bounded by fixed ~5ms buffer (`buf_size` from sample rate); extreme settings can sound stepped/aliased.
- **Study notes:** Uses `modf()` to split integer/fractional delay and linear interpolation between two taps.

### `sources/multimedia/ffmpeg/libavfilter/af_virtualbass.c`
- **Purpose:** Generates synthetic low-frequency channel (virtual bass) from stereo center content.
- **Important symbols/config:** `AudioVirtualBassContext`, options `cutoff`, `strength`; biquad-like coefficients `a/m/cf`; nonlinear `vb_fun()`.
- **Dependencies:** Fixed layout negotiation (stereo input -> 2.1 output), DBLP planar format.
- **Integration role:** Passes L/R through untouched and writes synthesized content to LFE.
- **Risks:** Nonlinear transform can introduce harmonics/artifacts; filter coefficient depends on sample rate/cutoff only at config.
- **Study notes:** `vb_stereo()` is the core: center extract -> low-pass state update -> nonlinear shaping -> LFE write.

### `sources/multimedia/ffmpeg/libavfilter/af_volume.c`
- **Purpose:** General-purpose volume adjustment with expression evaluation and optional ReplayGain handling.
- **Important symbols/config:** `VolumeContext` (from header), options `volume`, `precision`, `eval`, `replaygain*`; variables (`n`, `pts`, `t`, etc.) for expression parser.
- **Dependencies:** `libavutil/eval`, `float_dsp`, ReplayGain side data, x86 optional init (`ff_volume_init_x86`).
- **Integration role:** Core scalar gain filter used broadly; supports fixed-point and floating-point paths; runtime command `volume`.
- **Risks:** Per-frame eval can be expensive; ReplayGain side-data handling changes gain dynamically; fixed-point path clips by design.
- **Study notes:** `set_volume()` + `volume_init()` choose math path/function pointers; fast path bypasses when gain is unity.

### `sources/multimedia/ffmpeg/libavfilter/af_volume.h`
- **Purpose:** Shared definitions for the volume filter implementation and architecture-specific init.
- **Important symbols/config:** enums `PrecisionType`, `EvalMode`, `VolumeVarName`, `ReplayGainType`; `VolumeContext` structure and function pointer fields.
- **Dependencies:** `eval.h`, `float_dsp.h`, sample format/log headers.
- **Integration role:** Internal API contract between `af_volume.c` and optimized backends.
- **Risks:** Struct/enum changes affect ABI inside libavfilter internals and any arch-specific implementations.
- **Study notes:** `scale_samples` callback and `samples_align` are key for per-format optimized scaling.

### `sources/multimedia/ffmpeg/libavfilter/af_volumedetect.c`
- **Purpose:** Analysis-only filter computing histogram-based loudness/peak statistics.
- **Important symbols/config:** `VolDetectContext.histogram[0x10001]`, `print_stats()`, `logdb()`.
- **Dependencies:** S16/S16P formats only; logs via `av_log`.
- **Integration role:** Metadata/diagnostic filter; forwards frames untouched and prints final stats at `uninit`.
- **Risks:** Full-stream statistics only available at teardown; large sample counts trigger shift logic to avoid overflow (important for long streams).
- **Study notes:** Reported histogram lines are truncated to ~0.1% tail (`nb_samples/1000`) to focus on clipping region.

### `sources/multimedia/ffmpeg/libavfilter/af_whisper.c`
- **Purpose:** Metadata-only speech transcription filter using `whisper.cpp`, optional VAD segmentation, optional text file output.
- **Important symbols/config:** `WhisperContext`, options (`model`, `language`, `translate`, `queue`, `use_gpu`, `destination`, `format`, VAD options), `run_transcription()`.
- **Dependencies:** External `whisper.h`/ggml runtime, FFmpeg thread/util/AVIO APIs; fixed mono/16k/float input negotiation.
- **Integration role:** Buffers audio over time, transcribes asynchronously within filter activation, attaches `lavfi.whisper.*` metadata to outgoing frames.
- **Risks:** External model/runtime dependency and potential heavy CPU/GPU load; queue sizing directly impacts memory/latency; JSON output path does not show explicit escaping logic here.
- **Study notes:** Handles multilingual model capability checks; `push_last_frame()` flushes residual buffered audio at EOF.

### `sources/multimedia/ffmpeg/libavfilter/afir_template.c`
- **Purpose:** Precision-specialized template for partitioned frequency-domain FIR convolution internals.
- **Important symbols/config:** compile-time `DEPTH` macro selects float/double; macro-generated functions (`ir_gain`, `ir_scale`, `convert_channel`, `fir_quantum`, `fir_quantums`).
- **Dependencies:** `AudioFIRContext`/`AudioFIRSegment`, `libavutil/tx`, FDSP and complex multiply-add DSP hooks.
- **Integration role:** Backend implementation shared by FIR-based filters (through template instantiation).
- **Risks:** Complex state transitions (partition indices, overlap/crossfade between IRs) are error-prone; precision-specific branches must stay behaviorally aligned.
- **Study notes:** `fir_quantums()` contains disabled-state and IR-switch crossfade logic that is crucial for artifact-free transitions.

### `sources/multimedia/ffmpeg/libavfilter/allfilters.c`
- **Purpose:** Central registration/iteration unit for all built-in filters.
- **Important symbols/config:** giant `extern const FFFilter ...` list, inclusion of generated `filter_list.c`, `av_filter_iterate()`, `avfilter_get_by_name()`.
- **Dependencies:** `avfilter.h`, `filters.h`, generated list artifact.
- **Integration role:** Discovery layer used by CLI/libavfilter to resolve filter names and enumerate available filters.
- **Risks:** Registration omissions or ordering issues here make filters unavailable at runtime despite compiled code.
- **Study notes:** The provided list includes all files in this work item (`speechnorm`, `stereotools`, `whisper`, etc.), confirming integration points.

### `sources/multimedia/ffmpeg/libavfilter/anlms_template.c`
- **Purpose:** Template implementation of adaptive NLMS/NLMF channel processing.
- **Important symbols/config:** `process_sample`, `fir_sample`, `filter_channels`; parameters from `AudioNLMSContext` (`order`, `mu`, `leakage`, `eps`, `anlmf`, `output_mode`).
- **Dependencies:** FDSP scalar product/vector ops; compile-time float/double specialization by `DEPTH`.
- **Integration role:** Inner loop for adaptive noise cancellation/equalization filters using NLMS-style updates.
- **Risks:** Stability sensitive to `mu/leakage/eps`; adaptive updates can diverge with bad parameterization.
- **Study notes:** Coefficient ring duplication (`coeffs + order`) simplifies wraparound addressing.

### `sources/multimedia/ffmpeg/libavfilter/arls_template.c`
- **Purpose:** Template implementation of adaptive RLS filter channel processing.
- **Important symbols/config:** `process_sample`, matrix/state arrays (`p`, `dp`, `u`, `gains`), forgetting factor `lambda`, `output_mode`.
- **Dependencies:** FDSP scalar products; float/double specialization.
- **Integration role:** High-convergence adaptive filter backend for RLS-based audio filters.
- **Risks:** RLS is numerically sensitive; matrix update complexity increases risk of instability/precision issues.
- **Study notes:** Uses symmetrized covariance update (`dp` pair averaging with `HALF`) and per-sample gain normalization.

### `sources/multimedia/ffmpeg/libavfilter/asink_anullsink.c`
- **Purpose:** Terminal sink that drops all incoming audio frames.
- **Important symbols/config:** `null_filter_frame()` simply `av_frame_free`.
- **Dependencies:** Minimal (`avfilter` core).
- **Integration role:** Useful graph endpoint for analysis/benchmark/testing where output is intentionally discarded.
- **Risks:** None significant; behavior is intentionally no-op/drop.
- **Study notes:** No outputs pad; pure sink semantics.

### `sources/multimedia/ffmpeg/libavfilter/asrc_afdelaysrc.c`
- **Purpose:** Audio source generating fractional-delay FIR coefficient stream.
- **Important symbols/config:** `AFDelaySrcContext`, options (`delay`, `sample_rate`, `nb_samples`, `taps`, `channel_layout`), kernel expression in `activate()`.
- **Dependencies:** FLTP output format, channel-layout/sample-rate negotiation.
- **Integration role:** Coefficient generator source typically chained into FIR tooling.
- **Risks:** Numerical behavior near sinc singular points may be sensitive; default tap derivation (`delay*8+1`) affects quality/length tradeoff.
- **Study notes:** Emits mono-designed coefficients duplicated across channels.

### `sources/multimedia/ffmpeg/libavfilter/asrc_afirsrc.c`
- **Purpose:** Contains two FIR-coefficient source filters: `afirsrc` (arbitrary freq/mag/phase points) and `afireqsrc` (EQ preset/bands to FIR taps).
- **Important symbols/config:** `AudioFIRSourceContext`; parsers (`parse_string`), interpolation (`lininterp`, `eq_interp`), FFT-based synthesis (`av_tx`), window functions.
- **Dependencies:** `libavutil/tx`, `window_func.h`, sample-rate/channel negotiation, CPU alignment helpers.
- **Integration role:** Upstream coefficient source for convolution filters (`afir` and related workflows).
- **Risks:** Input string consistency checks are strict; malformed frequency/gain lists fail config; large `nb_taps` increases memory/CPU.
- **Study notes:** Supports linear/minimum-phase style generation (`phaset`) in `afireqsrc`, with optional cubic interpolation.

### `sources/multimedia/ffmpeg/libavfilter/asrc_anoisesrc.c`
- **Purpose:** Noise generator source supporting multiple spectral colors plus velvet noise mode.
- **Important symbols/config:** `ANoiseSrcContext`, options (`amplitude`, `density`, `duration`, `color`, `seed`, `nb_samples`), filter functions (`white/pink/brown/blue/violet/velvet`).
- **Dependencies:** AVLFG RNG (`libavutil/lfg.h`), mono DBL output.
- **Integration role:** Test/procedural source for audio graphs and diagnostics.
- **Risks:** Long-duration/high-amplitude signals can clip downstream; color filters are recursive and stateful.
- **Study notes:** `duration==0` means infinite generation; velvet mode uses sparse impulse density logic.

### `sources/multimedia/ffmpeg/libavfilter/asrc_anullsrc.c`
- **Purpose:** Silent audio source (empty frames with negotiated layout/rate).
- **Important symbols/config:** `ANullContext`, options (`channel_layout`, `sample_rate`, `nb_samples`, `duration`), `activate()` frame production.
- **Dependencies:** Common layout/sample-rate negotiation helpers.
- **Integration role:** Baseline synthetic source for graph testing, timing scaffolding, and placeholder inputs.
- **Risks:** None major; duration conversion must stay in sample units to avoid off-by-one at EOF.
- **Study notes:** Emits requested frame size until `duration` is reached (or indefinitely when duration is `-1`).

