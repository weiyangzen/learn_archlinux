# Research: sources/multimedia/ffmpeg/libavfilter/adynamicequalizer_template.c

Source group: `group-023492-8b02b00ec7fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavfilter/.gitignore`
- **Purpose:** Ignores generated `filter_list.c` in `libavfilter`.
- **Important config/symbols:** Single rule `/filter_list.c` indicates file is build-generated, not hand-maintained.
- **Integration role:** Keeps generated registry output out of source control churn.
- **Risks:** If generation step changes but file is manually edited locally, changes are easy to lose/overlook.
- **Study notes:** Trace where `filter_list.c` is produced in FFmpeg build scripts when studying filter registration flow.

### `sources/multimedia/ffmpeg/libavfilter/Makefile`
- **Purpose:** Build manifest for `libavfilter` (core objects, optional subsystems, and filter object mapping).
- **Important config/symbols:** `OBJS-$(CONFIG_...)` conditional inclusion drives feature-to-object mapping; includes sub-Makefiles (`dnn`, `vulkan`); runtime tools/tests (`graph2dot`, `drawutils`, etc.); OpenCL `.cl -> .c` codegen rule via `tools/source2c`.
- **Dependencies:** FFmpeg configure flags (`CONFIG_*`, `HAVE_*`, external libs like Vulkan/OpenCL/VAAPI/CUDA/QSV/AMF/etc.).
- **Integration role:** Central switchboard between configure-time capabilities and compiled filters.
- **Risks:** High coupling to configure symbols; missing/misaligned object mapping can silently drop filters or break link; shared object reuse (`SHLIBOBJS`) can hide duplication issues.
- **Study notes:** For any filter, first confirm its `CONFIG_*` line here to verify compile path and auxiliary object dependencies (`framesync.o`, backend helpers, DSP helpers).

### `sources/multimedia/ffmpeg/libavfilter/aap_template.c`
- **Purpose:** Precision-specialized core DSP for affine projection adaptive filter (`float`/`double` via `DEPTH`).
- **Important symbols:** `fir_sample`, `lup_decompose`, `lup_invert`, `process_sample`, `filter_channels`; macroized `fn(...)` name mangling.
- **Dependencies:** `AudioAPContext` state buffers; `AVFloatDSPContext` scalar product routines; template included by `af_aap.c`.
- **Integration role:** Implements per-sample adaptive coefficient update and output mode switching (`IN/DESIRED/OUT/NOISE/ERROR`).
- **Risks:** Repeated matrix decomposition/inversion per sample is expensive; no explicit failure handling if `lup_decompose` detects near-singular matrix; adaptive filters can become unstable with bad `mu/delta/projection/order`.
- **Study notes:** Track circular-buffer offsets (`offset[0..2]`) and projection matrix build path to understand convergence/perf behavior.

### `sources/multimedia/ffmpeg/libavfilter/adynamicequalizer_template.c`
- **Purpose:** Precision-specialized implementation of dynamic EQ detection, thresholding, and gain/filter adaptation.
- **Important symbols:** `get_svf`, `filter_prepare`, `queue_sample`, `get_peak`, `filter_channels`; detection modes (`DET_*`) and filter modes (`CUT/BOOST`).
- **Dependencies:** `AudioDynamicEqualizerContext`, per-channel `ChannelContext`, shared helpers like `get_coef`.
- **Integration role:** Performs detection envelope tracking and updates target biquad coefficients when gain changes.
- **Risks:** Adaptive threshold logic depends on log/peak heuristics and 1-second queues (`sample_rate`-sized); runtime mode flips can cause behavior discontinuities; repeated coefficient recalculation can add CPU cost.
- **Study notes:** Understand `dftype` (detection filter) vs `tftype` (target filter) separation; inspect `PEAKS` macro carefully (deque semantics).

### `sources/multimedia/ffmpeg/libavfilter/aeval.c`
- **Purpose:** Implements both `aevalsrc` (audio generator) and `aeval` (audio transform) using expression evaluation.
- **Important symbols/config:** `EvalContext`; variables (`ch,n,t,s,nb_*_channels`); function `val()` for input channel lookup in `aeval`; options `exprs`, `sample_rate`, `duration`, `channel_layout`.
- **Dependencies:** `libavutil/eval`, channel-layout parsing, FFmpeg audio frame APIs.
- **Integration role:** Generic programmable audio expression engine in source/filter graph nodes.
- **Risks:** Expression eval is per-sample per-channel (CPU heavy); invalid expression/channel-layout mismatch fails init; `same` channel-layout mode only valid for `aeval`.
- **Study notes:** Compare `activate` path (`aevalsrc`) vs `filter_frame` path (`aeval`) to understand timing variables and channel-value propagation.

### `sources/multimedia/ffmpeg/libavfilter/af_aap.c`
- **Purpose:** `aap` filter wrapper around affine projection algorithm for noise/error/output variants.
- **Important symbols/config:** `AudioAPContext`; options `order`, `projection`, `mu`, `delta`, `out_mode`, `precision`; dual-input activation (`input`, `desired`).
- **Dependencies:** Includes `aap_template.c` twice (32/64-bit float); `AVFloatDSPContext`; slice threading.
- **Integration role:** Allocates/owns all per-channel adaptive buffers, dispatches correct precision kernel.
- **Risks:** Large memory footprint grows with `order*projection*channels`; runtime param changes can destabilize adaptation; two-input synchronization uses minimum queued samples (mismatch/backpressure implications).
- **Study notes:** `config_output` is key for buffer sizing and pointer matrix setup (`tmpmp/itmpmp`), then template function handles math.

### `sources/multimedia/ffmpeg/libavfilter/af_acontrast.c`
- **Purpose:** Simple nonlinear audio contrast/expansion-compression effect via sine warping.
- **Important symbols/config:** `contrast` option; format-specific kernels for packed/planar float/double.
- **Dependencies:** math (`sin/sinf`), standard frame allocation/copy path.
- **Integration role:** Lightweight single-input audio effect in sample domain.
- **Risks:** Nonlinear transform can clip/alter harmonic content significantly; no explicit anti-alias strategy.
- **Study notes:** Core formula is `sin(d + contrast * sin(4d))` with `d = sample * pi/2`; effective contrast scaled by `/750` in call path.

### `sources/multimedia/ffmpeg/libavfilter/af_acopy.c`
- **Purpose:** Explicit audio copy filter (`acopy`) that duplicates frame data unchanged.
- **Important symbols:** `filter_frame` does `ff_get_audio_buffer` + `av_frame_copy_props` + `av_frame_copy`.
- **Dependencies:** FFmpeg frame/audio utilities.
- **Integration role:** Useful metadata-only style pass-through node (declares `AVFILTER_FLAG_METADATA_ONLY`).
- **Risks:** Still allocates/copies data, so not zero-copy in implementation.
- **Study notes:** Good minimal reference for frame-copy filter structure and error cleanup.

### `sources/multimedia/ffmpeg/libavfilter/af_acrossover.c`
- **Purpose:** Splits one input stream into multi-band outputs using cascaded LP/HP/AP biquads.
- **Important symbols/config:** options `split`, `order`, `gain`, `level`, `precision`; dynamic outputs (`out0...`); `BiquadCoeffs`; `XOVER_PROCESS` macro kernels.
- **Dependencies:** `AVFloatDSPContext`, runtime output pad creation, slice threading.
- **Integration role:** Multi-output crossover building block for band processing chains.
- **Risks:** Many cascaded filters and states per channel/band can be CPU/memory heavy; numeric sensitivity at high orders/split placements; dynamic output handling complexity.
- **Study notes:** `config_input` computes all section coefficients/Q factors; `filter_channels_*` does split + all-pass phase alignment + per-band gain.

### `sources/multimedia/ffmpeg/libavfilter/af_acrusher.c`
- **Purpose:** Bit/sample-rate reduction (“crusher”) with optional anti-alias smoothing and LFO-modulated sample reduction.
- **Important symbols/config:** options `bits`, `mix`, `mode` (`lin`/`log`), `dc`, `aa`, `samples`, `lfo*`; `bitreduction`, `samplereduction`, `lfo_get`.
- **Dependencies:** double-precision only (`AV_SAMPLE_FMT_DBL`), per-channel `SRContext`.
- **Integration role:** Creative degradation effect with runtime-reconfigurable parameters.
- **Risks:** Heavy nonlinear math (`exp/log/sin/round`) per sample; runtime option changes reconfigure state; potential artifacts at extreme settings.
- **Study notes:** `process_command` reruns `config_input`, so dynamic retuning is explicit and state-dependent.

### `sources/multimedia/ffmpeg/libavfilter/af_adeclick.c`
- **Purpose:** Implements both `adeclick` and `adeclip` using AR modeling + error detection + interpolation in overlapping windows.
- **Important symbols/config:** `AudioDeclickContext`, `DeclickChannel`; options for window/overlap/AR order/threshold/burst/method, plus declip histogram size; detectors `detect_clicks` vs `detect_clips`.
- **Dependencies:** `AVAudioFifo`, `libavutil/tx` (RDFT for overlap window function generation), per-channel dynamic allocations.
- **Integration role:** Restoration filter with windowed block processing and per-sample replacement masks.
- **Risks:** Complex memory/state lifecycle; numerical instability possible in AR/interpolation matrix solve; CPU heavy (autocorrelation + Levinson-Durbin + interpolation); latency from overlap windows.
- **Study notes:** Activation is FIFO-driven with EOF tail draining; method `add/save` changes overlap strategy and `overlap_skip`.

### `sources/multimedia/ffmpeg/libavfilter/af_adecorrelate.c`
- **Purpose:** Decorrelates channels using cascaded randomized all-pass filters.
- **Important symbols/config:** `stages`, `seed`; per-channel `APContext[MAX_STAGES]`; `ap_init/ap_run`.
- **Dependencies:** random generator (`AVLFG`), ffmath (`ff_exp10`), double-planar audio only.
- **Integration role:** Spatial/widening utility where correlation reduction is desired.
- **Risks:** Randomized delays mean seed-dependent output; per-channel state arrays and multiple stages add latency/coloration.
- **Study notes:** Delay per stage sampled in a narrow range (~0.833–3.125 ms), then RT60-based coefficients shape frequency-dependent decay.

### `sources/multimedia/ffmpeg/libavfilter/af_adelay.c`
- **Purpose:** Per-channel delay filter with runtime-updatable delays.
- **Important symbols/config:** options `delays`, `all`; `ChanDelay` circular buffers; supports units in samples (`S`), seconds (`s`), or ms default.
- **Dependencies:** sample-format-specific delay/resizing kernels via macros; timeline-internal activate loop.
- **Integration role:** Utility timing/alignment filter, including head padding and EOF tail flush.
- **Risks:** Large delay values allocate large buffers; runtime delay resize logic is intricate and error-prone; PTS handling includes offset/padding behavior that can surprise graph timing.
- **Study notes:** `process_command("delays", ...)` can retune live; understand distinction between initial `padding` and per-channel residual delays.

### `sources/multimedia/ffmpeg/libavfilter/af_adenorm.c`
- **Purpose:** Prevents CPU denormals by injecting ultra-low-level DC/AC/square/pulse signals.
- **Important symbols/config:** options `level` (dB), `type`; per-format function tables.
- **Dependencies:** planar float/double only; slice-threaded per-channel loop.
- **Integration role:** Performance-stability helper around near-silence DSP chains.
- **Risks:** Intentionally adds noise/bias (usually inaudible, but nonzero); runtime level/type changes alter deterministic output.
- **Study notes:** `level_db` converted each frame; pattern generation uses `in_samples` counter for phase continuity.

### `sources/multimedia/ffmpeg/libavfilter/af_aderivative.c`
- **Purpose:** Shared implementation for `aderivative` and `aintegral`.
- **Important symbols/config:** `ADerivativeContext` with persistent previous-sample frame; macro kernels for derivative/integral by format.
- **Dependencies:** format-constrained (`aintegral` float/double only; `aderivative` also s16/s32).
- **Integration role:** Basic sample-domain calculus operations in graph pipelines.
- **Risks:** Stateful across frames, so discontinuities at stream resets/disable toggles; integral can drift/saturate depending on input.
- **Study notes:** Behavior switches by filter name in `config_input`; when disabled, previous state is zeroed.

### `sources/multimedia/ffmpeg/libavfilter/af_adrc.c`
- **Purpose:** Spectral dynamic range controller (`adrc`) using overlap-add STFT and expression-defined transfer function.
- **Important symbols/config:** options `transfer`, `attack`, `release`, `channels`; vars available to expression (`p`, `f`, `t`, etc.); per-channel RDFT/IRDFT contexts.
- **Dependencies:** `libavutil/eval`, `libavutil/tx`, channel layout parsing for selective channel processing.
- **Integration role:** Frequency-bin-wise compression/expansion framework, more flexible than fixed curve compressors.
- **Risks:** High CPU and memory use (FFT per channel each hop); sensitive to expression validity and envelope constants; overlap-add latency/block artifacts possible.
- **Study notes:** Fixed overlap `fft_size/4`; gain path is `energy -> target_gain(expr) -> envelope -> linear factors -> spectral scaling`.

### `sources/multimedia/ffmpeg/libavfilter/af_adynamicequalizer.c`
- **Purpose:** Public filter wrapper for dynamic EQ algorithm; dispatches float/double templated cores.
- **Important symbols/config:** rich options (`threshold`, `dfrequency`, `tfrequency`, `ratio`, `mode`, `dftype`, `tftype`, auto detection mode, precision); per-channel queues in `ChannelContext`.
- **Dependencies:** includes `adynamicequalizer_template.c` for both depths; runtime command support via generic process command.
- **Integration role:** Real-time dynamic tonal shaping with per-channel detection and adaptive biquad update.
- **Risks:** Queue buffers sized to sample rate per channel; frequent coefficient updates and detection mode changes can induce audible pumping or CPU spikes.
- **Study notes:** `config_input` allocates channel contexts/queues; `filter_prepare` runs each frame before threaded channel processing.

### `sources/multimedia/ffmpeg/libavfilter/af_adynamicsmooth.c`
- **Purpose:** Adaptive smoothing filter with sensitivity-driven cutoff modulation.
- **Important symbols/config:** options `sensitivity`, `basefreq`; persistent per-channel coeff state frame (`low1`, `low2`, previous input).
- **Dependencies:** double-planar only.
- **Integration role:** Dynamic low-pass-like smoothing responsive to signal band content.
- **Risks:** Behavior highly sensitive to parameter extremes; one-state recursive filter can smear transients.
- **Study notes:** Core uses polynomial approximation for `g` from instantaneous band magnitude; disabled mode bypasses output but state still tracks in loop.

### `sources/multimedia/ffmpeg/libavfilter/af_aecho.c`
- **Purpose:** Multi-tap echo with configurable gains, delays, and decays; includes tail generation after EOF.
- **Important symbols/config:** options `in_gain`, `out_gain`, `delays`, `decays`; typed `echo_samples_*` kernels; `delayptrs` ring buffers.
- **Dependencies:** supports s16/s32/float/double planar formats; parser for `|`-separated tap lists.
- **Integration role:** Time-domain echo effect with internal delay memory and post-input fade-out emission.
- **Risks:** Invalid delay/decay lists fail init; high cumulative gain can saturate output; tail generation affects graph termination timing.
- **Study notes:** `activate` continues producing frames while `fade_out > 0`; `max_samples` is longest delay tap in samples.

### `sources/multimedia/ffmpeg/libavfilter/af_aemphasis.c`
- **Purpose:** Audio pre/de-emphasis curves (RIAA/FM/CD/etc.) with selectable production/reproduction mode.
- **Important symbols/config:** options `mode`, `type`, `level_in/out`; `RIAACurve` with main biquad plus optional brickwall LPF.
- **Dependencies:** double-planar only; per-channel biquad state frame (`w`).
- **Integration role:** Historical/media-standard equalization stage for vinyl/FM/mastering workflows.
- **Risks:** Complex coefficient derivation; wrong mode/type pairing strongly colors audio; runtime command reconfig resets behavior without explicit smoothing.
- **Study notes:** Types `50kf/75kf` use shelf approximation path; others use analog-derived bilinear-style coefficients plus normalization at 1 kHz.

