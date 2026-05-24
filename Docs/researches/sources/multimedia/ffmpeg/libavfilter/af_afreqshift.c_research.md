# Research: sources/multimedia/ffmpeg/libavfilter/af_afreqshift.c

Source group: `group-023493-e2e48d229203`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/af_aexciter.c`
- **Purpose:** Implements `aexciter`, a harmonic exciter that emphasizes high-frequency content via cascaded filters + nonlinear waveshaping.
- **Key symbols/config:**
  - `AExciterContext` options: `level_in`, `level_out`, `amount`, `drive`, `blend`, `freq`, `ceil`, `listen`.
  - `ChannelParams` stores per-channel biquad state (`hp/lp`, `hw/lw`) and waveshaper coefficients.
  - `set_params()` recomputes transfer/filter coefficients; called at init and runtime command updates.
- **Processing path:** `filter_frame()` processes interleaved `AV_SAMPLE_FMT_DBL`; per sample/channel calls `distortion_process()`, mixes dry/wet (`listen`/`amount`), applies output level.
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `filters.h`), audio buffer helpers, AVOptions, math functions.
- **Integration role:** Single-input/single-output audio effect with runtime parameter updates (`process_command`), timeline-internal support.
- **Risks/study notes:** Sensitive nonlinear math (`D`, `M`, square roots) could behave poorly near edge values; note `ceil` logic (`>=10000`) conditionally enables LP stage; no SIMD path here, so CPU cost is per-sample scalar.

## `sources/multimedia/ffmpeg/libavfilter/af_afade.c`
- **Purpose:** Houses both `afade` (single-stream fade in/out) and `acrossfade` (multi-input crossfading) filters.
- **Key symbols/config:**
  - `AudioFadeContext` includes timing (`start_sample`, `nb_samples`, `duration`, `start_time`), curve selection, function pointers for sample-format-specific kernels.
  - `fade_gain()` implements many curve families (`TRI`, `QSIN`, `LOG`, `SINC`, etc.).
  - Macros generate planar/packed variants for S16/S32/FLT/DBL fade/scale/crossfade.
- **Processing path:**
  - `afade`: `filter_frame()` computes current sample index from PTS and applies silence/unity/fade branch.
  - `acrossfade`: `activate()` coordinates queued samples across dynamic inputs; `pass_crossfade()` handles overlap/non-overlap paths and short-input warnings.
- **Dependencies:** `config_components.h` gates build (`CONFIG_AFADE_FILTER`, `CONFIG_ACROSSFADE_FILTER`), filter scheduler primitives, AVOption runtime updates.
- **Integration role:** Core transition utilities in filter graphs; `acrossfade` supports N inputs via dynamic inpad creation.
- **Risks/study notes:** PTS/sample-rate conversions are critical; off-by-one boundaries in fade windows matter. Integer PCM paths multiply by double gain without explicit saturation logic (relies on C cast behavior).

## `sources/multimedia/ffmpeg/libavfilter/af_afftdn.c`
- **Purpose:** `afftdn` FFT-domain denoiser with configurable noise profiles, adaptive tracking, and sample-noise capture mode.
- **Key symbols/config:**
  - `AudioFFTDeNoiseContext` controls denoise amount/floor, band model, link modes, smoothing, sample-noise state.
  - `DeNoiseChannel` stores per-channel FFT plans, spectra, gains, band statistics, and adaptation state.
  - Uses 15 profile bands (`NB_PROFILE_BANDS`) and polynomial fitting (`factor`/`solve`) for band-noise shaping.
- **Processing path:** Windowed overlap-add pipeline in `output_frame()` + `filter_channel()`:
  - Window -> RDFT (`av_tx`) -> spectral gain estimation (`process_frame`) -> inverse RDFT -> overlap-add output.
  - Optional runtime noise sampling (`sample_noise start/stop`) updates band profile.
- **Dependencies:** `libavutil/tx.h` FFT backend, multithread execution (`ff_filter_execute`), planar float/double only.
- **Integration role:** Advanced denoise stage with runtime commands and multiple output modes (`input/output/noise`).
- **Risks/study notes:** Very allocation-heavy setup and many coupled parameters; numerical stability in variance/floor logic is important. Tracking modes can materially change behavior over time and across channels (`noise_link`).

## `sources/multimedia/ffmpeg/libavfilter/af_afftfilt.c`
- **Purpose:** `afftfilt` applies user expressions to FFT bins (real/imag) per channel, enabling arbitrary spectral-domain effects.
- **Key symbols/config:**
  - `AFFTFiltContext` holds parsed expressions (`AVExpr`), FFT buffers/plans per channel, window/hop settings.
  - Vars exposed to expressions: `sr`, `b`, `nb`, `ch`, `chs`, `pts`, `re`, `im`; helper funcs `real(x,ch)`, `imag(x,ch)`.
  - Options: `real`, `imag`, `win_size`, `win_func`, `overlap`.
- **Processing path:** Sliding STFT: window input, forward FFT, evaluate expressions per positive bin, enforce conjugate symmetry, inverse FFT, overlap-add.
- **Dependencies:** AVExpr parser/evaluator, `tx` FFT API, window function generator.
- **Integration role:** Generic programmable frequency-domain audio filter in graph pipelines.
- **Risks/study notes:** Expression eval runs per bin/sample block and can be expensive; incorrect expressions can produce unstable spectra. Hop/overlap and window choice affect artifact level and latency.

## `sources/multimedia/ffmpeg/libavfilter/af_afir.c`
- **Purpose:** `afir` performs partitioned FFT convolution with one or multiple IR streams, including runtime IR switching.
- **Key symbols/config:**
  - `AudioFIRContext` tracks IR metadata, partition bounds (`minp/maxp`), selected IR (`selir`), precision, wet/dry, normalization.
  - `AudioFIRSegment` encapsulates partitioned convolution state/buffers/FFT plans.
  - Includes `afir_template.c` twice for float and double implementations.
- **Processing path:** On IR availability, `convert_coeffs()` partitions/normalizes/transforms IR into frequency-domain blocks. `fir_frame()` processes input in `min_part_size` quanta with per-channel threaded convolution.
- **Dependencies:** `av_tx` FFT, `AVFloatDSPContext`, arch DSP hooks via `af_afirdsp.h`, dynamic-input framework.
- **Integration role:** High-performance convolution engine for reverb/cabinet/specialized FIR filtering; supports multiple IR inputs and IR hot-switch crossfading.
- **Risks/study notes:** Complex lifecycle/state machine (IR EOF, deferred loading, segment init/uninit). Memory footprint can be large for long IRs or many IR streams. Partition sizing strongly impacts latency vs CPU.

## `sources/multimedia/ffmpeg/libavfilter/af_afirdsp.h`
- **Purpose:** Declares/initializes DSP helpers for complex multiply-accumulate used by `afir`.
- **Key symbols/config:**
  - `AudioFIRDSPContext` with function pointers `fcmul_add`, `dcmul_add`.
  - C fallbacks `fcmul_add_c`, `dcmul_add_c`; optional arch init (`ff_afir_init_riscv`, `ff_afir_init_x86`).
- **Dependencies:** `config.h` architecture flags, optional x86 asm.
- **Integration role:** Performance abstraction layer used by FIR convolution templates.
- **Risks/study notes:** Correct handling of Nyquist/real-tail term (`sum[2*n]` post-loop) is subtle and important for RDFT packing correctness.

## `sources/multimedia/ffmpeg/libavfilter/af_aformat.c`
- **Purpose:** `aformat` is a constraint filter that forces negotiation to chosen sample formats/rates/channel layouts.
- **Key symbols/config:**
  - `AFormatContext` arrays for `formats`, `sample_rates`, `channel_layouts`.
  - Options accept `|`-separated arrays via `AV_OPT_TYPE_FLAG_ARRAY`.
  - `init()` appends terminators required by FFmpeg list-based negotiation APIs.
- **Dependencies:** format negotiation helpers (`formats.h`), AVOption array parsing.
- **Integration role:** Metadata-only graph node to pin conversion targets for downstream compatibility.
- **Risks/study notes:** No sample processing; behavior is entirely negotiation-time. Invalid/overconstrained lists can cause graph config failure.

## `sources/multimedia/ffmpeg/libavfilter/af_afreqshift.c`
- **Purpose:** Implements `afreqshift` (frequency shift) and `aphaseshift` (phase shift) using Hilbert-transform-style quadrature filtering.
- **Key symbols/config:**
  - `AFreqShift` stores shift/order/level, all-pass coefficients, per-channel filter state buffers (`i1/o1/i2/o2`).
  - Coefficient design functions (`compute_transition_param`, `compute_coef`, `compute_coefs`) derive elliptic-like all-pass cascade coefficients.
  - Two kernel families:
    - `ffilter_*`: time-varying oscillator for true frequency shift.
    - `pfilter_*`: constant phase shift mode.
- **Dependencies:** math helpers, slice threading, planar float/double sample formats.
- **Integration role:** Modulation/spectral shifting utility filters with runtime-adjustable parameters.
- **Risks/study notes:** Stateful I/Q recursion is sensitive to order and coefficient updates; changing `order` at runtime triggers coefficient recompute while state persists, which can cause transients.

## `sources/multimedia/ffmpeg/libavfilter/af_afwtdn.c`
- **Purpose:** `afwtdn` wavelet-domain denoiser with selectable wavelet families, profiling, adaptive mode, and overlap handling.
- **Key symbols/config:**
  - `AudioFWTDNContext` includes denoise controls (`sigma`, `percent`, `softness`), wavelet choice/levels, profiling flags.
  - Large static coefficient tables for multiple wavelets (`sym*`, `deb10`, `coif5`, `rbior68`, `bl3`).
  - `ChannelParams` stores multilevel subband buffers and overlap history.
- **Processing path:** For each frame/channel:
  - Forward DWT (`forward`/`conv_down`) -> per-level noise estimation + threshold filter -> inverse DWT (`inverse`/`conv_up`) -> overlap-add and delay compensation.
- **Dependencies:** DBL planar format only (`AV_SAMPLE_FMT_DBLP`), slice threads, runtime command handling for `profile`.
- **Integration role:** Alternative denoiser to FFT-based methods, potentially better for transient preservation depending on settings.
- **Risks/study notes:** High algorithmic complexity and heavy buffer management; edge extension logic (`left_ext`, overlap/drop/pad samples) is subtle and a common source of boundary artifacts.

## `sources/multimedia/ffmpeg/libavfilter/af_agate.c`
- **Purpose:** Implements `agate` (single-input gate) and `sidechaingate` (dual-input sidechain gate).
- **Key symbols/config:**
  - `AudioGateContext` options: threshold/ratio/knee/attack/release/range/makeup/link/detection/mode plus input/sidechain levels.
  - `agate_config_input()` precomputes linear/log thresholds and envelope coefficients.
  - `output_gain()` + `hermite_interpolation` provide knee shaping; supports downward/upward modes.
- **Processing path:**
  - Core `gate()` computes envelope from sidechain (`peak` or `rms`-like squared mode), applies attack/release smoothing, then gain factor to main signal.
  - `sidechaingate` uses `AVAudioFifo` to align two asynchronous inputs in `activate()`.
- **Dependencies:** audio FIFO, format/channel negotiation helpers, hermite interpolation.
- **Integration role:** Dynamics control primitive; sidechain variant is useful for ducking/noise-control workflows.
- **Risks/study notes:** Gating behavior depends heavily on envelope math and linking mode (`average` vs `maximum`). Sidechain FIFO alignment and PTS progression are critical for sync correctness.

