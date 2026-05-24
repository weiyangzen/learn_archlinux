# Research: sources/multimedia/ffmpeg/libavfilter/af_firequalizer.c

Source group: `group-023497-c4039f498ff9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/af_firequalizer.c`
- **Purpose:** FIR equalizer that builds a filter kernel from expression-driven gain curves, then applies overlap-add convolution per channel.
- **Important symbols/config:** `FIREqualizerContext`; options like `gain`, `gain_entry`, `delay`, `accuracy`, `wfunc`, `scale`, `multi`, `zero_phase`, `fft2`, `min_phase`; runtime commands `gain`/`gain_entry`; kernel builders `generate_kernel()` and `generate_min_phase_kernel()`.
- **Dependencies:** `libavutil/eval` for expression parsing; `libavutil/tx` for RDFT/FFT; channel layout helpers; filter/audio framework.
- **Integration role:** Audio filter `ff_af_firequalizer`, `AV_SAMPLE_FMT_FLTP`, supports dynamic kernel rebuild without reinit.
- **Risks:** expression/domain edge cases (notably log-frequency at DC), kernel NaN/Inf generation, high delay/accuracy causing transform-size rejection, recursion paths in chunked convolution for very large frames.
- **Study notes:** Track the two processing paths (linear-phase vs min-phase), and the `fft2` stereo optimization (`fast_convolute2`) separately.

## `sources/multimedia/ffmpeg/libavfilter/af_flanger.c`
- **Purpose:** Classic flanger using modulated delay lines with feedback and wet/dry mix.
- **Important symbols/config:** `FlangerContext`; options `delay`, `depth`, `regen`, `width`, `speed`, `shape`, `phase`, `interp`; interpolation modes `INTERPOLATION_LINEAR`/`QUADRATIC`; LFO table via `ff_generate_wave_table`.
- **Dependencies:** wave-table generator utility, sample buffer alloc helpers, core AVFilter audio path.
- **Integration role:** Filter `ff_af_flanger`, format-locked to `AV_SAMPLE_FMT_DBLP`, per-sample per-channel processing in `filter_frame()`.
- **Risks:** no explicit limiter (user can clip with strong feedback/mix), speed-dependent `lfo_length` truncation, and parameter combinations can produce aggressive comb artifacts.
- **Study notes:** Initialization rescales user percentages into internal gains; that normalization is key to output level behavior.

## `sources/multimedia/ffmpeg/libavfilter/af_haas.c`
- **Purpose:** Haas stereo enhancer: derives a mid source, creates delayed side components, and remixes to stereo.
- **Important symbols/config:** `HaasContext`; options for `middle_source`, per-side delay/balance/gain/phase, `side_gain`, `level_in/out`; fixed `MAX_HAAS_DELAY`.
- **Dependencies:** strict format/layout negotiation (`AV_SAMPLE_FMT_DBL`, stereo only), channel-layout utilities.
- **Integration role:** Filter `ff_af_haas` with a ring buffer sized to max delay; lightweight per-sample packed-stereo transform.
- **Risks:** no clipping protection after gain staging; delay quantized to integer samples; behavior depends heavily on phase/balance settings.
- **Study notes:** `query_formats()` enforces packed double stereo, so callers must not expect planar or multichannel support.

## `sources/multimedia/ffmpeg/libavfilter/af_hdcd.c`
- **Purpose:** HDCD decoder: detects control packets in LSBs, applies peak extension and gain envelope, and exposes detection/analyze telemetry.
- **Important symbols/config:** large lookup tables (`peaktab`, `readaheadtab`, `gaintab`); state machine in `hdcd_state`; detection summary `hdcd_detection_data`; options `process_stereo`, `force_pe`, `analyze_mode`, `cdt_ms`, `bits_per_sample`, `disable_autoconvert`.
- **Dependencies:** AVFilter format/channel negotiation, logging, channel-layout handling, integer-domain DSP logic (no float math in main gain path except macros/helpers).
- **Integration role:** Filter `ff_af_hdcd`; accepts S16/S32 (packed/planar), outputs S32; mono/stereo layouts and constrained sample-rate set in `query_formats()`.
- **Risks:** 20/24-bit and non-44.1k decoding explicitly marked experimental; stereo-coupled mode can ignore mismatched per-channel target gains; correctness depends on preserving true LSB location (`bits_per_sample`) through graph configuration.
- **Study notes:** Core decode loop is `hdcd_scan()` + `hdcd_envelope()`/`hdcd_analyze()`; packet types A/B and code-detect timer behavior are the main reverse-engineering targets.

## `sources/multimedia/ffmpeg/libavfilter/af_headphone.c`
- **Purpose:** Binaural headphone spatialization using external HRIR streams, with time-domain or FFT-domain convolution.
- **Important symbols/config:** `HeadphoneContext`; mapping parser (`map` + `mapping[]`/`hrir_map[]`); modes `TIME_DOMAIN`/`FREQUENCY_DOMAIN`; HRIR formats `stereo` vs `multich`; frame `size`, `gain`, `lfe`.
- **Dependencies:** `libavutil/tx` for FFT path, float DSP scalar product for time path, dynamic input pads for HRIR streams.
- **Integration role:** Filter `ff_af_headphone` (`AVFILTER_FLAG_DYNAMIC_INPUTS`): input 0 is program audio, other inputs are HRIR IR data consumed before normal processing.
- **Risks:** processing does not proceed until HRIR inputs are fully gathered/validated; strict mapping/count expectations; clipping possible (warning emitted); memory footprint grows with IR length/FFT size.
- **Study notes:** `convert_coeffs()` is the setup hotspot (alloc + IR transform); runtime work is in `headphone_convolute()` or `headphone_fast_convolute()` depending on `type`.

