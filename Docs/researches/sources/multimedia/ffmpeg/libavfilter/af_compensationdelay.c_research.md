# Research: sources/multimedia/ffmpeg/libavfilter/af_compensationdelay.c

Source group: `group-023496-c82f510c07e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/af_biquads.c`
- **Purpose:** Core IIR biquad engine plus many named filters (`equalizer`, `bass`, `treble`, `bandpass`, `lowpass`, etc.) sharing one implementation.
- **Important symbols/config:** `BiquadsContext`, `FilterType`, `TransformType` (`DI`, `DII`, `TDI`, `TDII`, `LATT`, `SVF`, `ZDF`), `precision`, `width_type`, `mix`, `normalize`, `blocksize`, `channels`.
- **Dependencies:** FFmpeg filter core (`audio.h`, `avfilter.h`, `formats.h`) and libavutil math/layout/memory; no external DSP lib.
- **Integration role:** Registers multiple FFmpeg audio filters via macros; supports runtime reconfiguration with `process_command`.
- **Risks:** Numerical behavior differs by transform form; coefficient normalization and width/frequency validation are critical; integer formats clip and report clipping while float/double do not hard-clip; block mode adds latency and state complexity.
- **Study notes:** Follow `config_filter()` as the control center: compute coeffs -> normalize -> optional transform conversion -> choose sample-format-specific kernel -> allocate state.

## `sources/multimedia/ffmpeg/libavfilter/af_bs2b.c`
- **Purpose:** Wrapper around libbs2b (Bauer stereo-to-binaural crossfeed).
- **Important symbols/config:** `Bs2bContext`, options `profile`, `fcut`, `feed`; function pointer `filter`.
- **Dependencies:** External `bs2b.h` / libbs2b APIs (`bs2b_open`, `bs2b_set_level`, `bs2b_cross_feed_*`).
- **Integration role:** Stereo-only FFmpeg filter choosing bs2b routine by sample format and sample-rate constraints.
- **Risks:** Hard dependency on libbs2b and its supported sample-rate range (`BS2B_MINSRATE..MAXSRATE`); non-writable frames trigger copy path.
- **Study notes:** `config_output()` is where format dispatch and sample-rate validation happen.

## `sources/multimedia/ffmpeg/libavfilter/af_channelmap.c`
- **Purpose:** Arbitrary channel remapping/relabeling for planar audio.
- **Important symbols/config:** `ChannelMapContext`, `mapping_str`, `output_layout`, parser modes (`MAP_*`), `check_idx_and_id()`.
- **Dependencies:** libavutil channel-layout parsing/description helpers; FFmpeg format negotiation.
- **Integration role:** In-place pointer remap (`AVFILTERPAD_FLAG_NEEDS_WRITABLE`) and output layout rewrite.
- **Risks:** Mapping parser is strict; duplicate or missing output assignments fail; relies on valid channel IDs/indexes against actual input/output layouts.
- **Study notes:** `channelmap_init()` builds/validates mapping; `channelmap_config_input()` resolves symbolic input channels to indexes.

## `sources/multimedia/ffmpeg/libavfilter/af_channelsplit.c`
- **Purpose:** Split one multichannel stream into multiple 1-channel outputs.
- **Important symbols/config:** `ChannelSplitContext`, `channels_str`, `map`, dynamic outpads created in `init()`.
- **Dependencies:** libavutil channel-layout APIs; FFmpeg dynamic-output support.
- **Integration role:** One input frame is cloned per active output, with channel pointer redirected and output layout set to mono/custom single channel.
- **Risks:** Dynamic outputs increase graph complexity; if requested channels are absent in input layout, init fails.
- **Study notes:** Pad creation is runtime/dynamic (`AVFILTER_FLAG_DYNAMIC_OUTPUTS`), so inspect `init()` before debugging graph wiring.

## `sources/multimedia/ffmpeg/libavfilter/af_chorus.c`
- **Purpose:** Chorus effect using modulated delay lines per channel.
- **Important symbols/config:** `ChorusContext`, string options `delays|decays|speeds|depths`, per-voice sine `lookup_table`, ring buffer `chorusbuf`.
- **Dependencies:** `generate_wave_table.h` for LFO table generation.
- **Integration role:** Single-format (`AV_SAMPLE_FMT_FLTP`) effect with EOF tail rendering via `request_frame()`.
- **Risks:** Parameter-list length check appears fragile (`&&` used where mismatched-list rejection likely intended); gain combos can clip; memory use scales with voices and delay depths.
- **Study notes:** `config_output()` converts ms/Hz params into samples and precomputes LFO; `request_frame()` handles fade-out tail.

## `sources/multimedia/ffmpeg/libavfilter/af_compand.c`
- **Purpose:** Dynamic range compressor/expander with configurable transfer curve and optional lookahead delay.
- **Important symbols/config:** `CompandContext`, per-channel `attack/decay/volume`, parsed `points` into `CompandSegment` polynomials, `soft-knee`, `gain`, `delay`.
- **Dependencies:** libavutil math/string parsing; DBLP sample format only.
- **Integration role:** Can run immediate (`compand_nodelay`) or delayed (`compand_delay`) path, plus drain logic at EOF.
- **Risks:** Complex curve parsing and segment math; invalid/non-monotonic points rejected; delay path has stateful PTS and ring-buffer behavior.
- **Study notes:** `config_output()` does most heavy lifting (parse, normalize, build smoothed segments, choose processing function).

## `sources/multimedia/ffmpeg/libavfilter/af_compensationdelay.c`
- **Purpose:** Delay line compensating speaker distance/time-of-flight with dry/wet mix.
- **Important symbols/config:** `distance_mm/cm/m`, `temp`, derived `delay`, power-of-two ring buffer (`buf_size`, `w_ptr`).
- **Dependencies:** DBLP-only path; local speed-of-sound macros.
- **Integration role:** Input-config computes max-capacity delay buffer once; per-frame mixes delayed and dry samples.
- **Risks:** Runtime command updates delay value but not buffer size; design assumes initial buffer sized for declared max option range.
- **Study notes:** Delay conversion is physical-units-based (`distance * sound_front_delay(temp) * sample_rate`).

## `sources/multimedia/ffmpeg/libavfilter/af_crossfeed.c`
- **Purpose:** Headphone crossfeed using mid/side biquad filtering.
- **Important symbols/config:** `strength`, `range`, `slope`, `level_in/out`, optional `block_size`; coeffs `a*`,`b*`; states `w1/w2`.
- **Dependencies:** Stereo + packed `AV_SAMPLE_FMT_DBL`.
- **Integration role:** Real-time mode or block mode; block mode does forward/backward filtering steps to reduce phase artifacts with latency.
- **Risks:** Block mode introduces startup drop/latency and more state; runtime `process_command` recomputes coefficients.
- **Study notes:** `config_input()` derives shelf-like filter coeffs from user params; `activate()` handles fixed-size sample consumption in block mode.

## `sources/multimedia/ffmpeg/libavfilter/af_crystalizer.c`
- **Purpose:** “Noise sharpening”/exciter-style effect based on sample-to-sample differences.
- **Important symbols/config:** `mult` intensity, `clip`, `prev` frame state, generated kernels for float/double and planar/packed.
- **Dependencies:** FFmpeg threading (`ff_filter_execute`), multiple float sample formats.
- **Integration role:** Chooses one of 16 generated worker functions by format, sign of `mult` (inverse/non-inverse), and clipping flag.
- **Risks:** Strong positive/negative intensity can be unstable-sounding; relies on previous-sample state per channel.
- **Study notes:** Macro-generated `filters(...)` is the implementation core; `config_input()` is dispatch table setup.

## `sources/multimedia/ffmpeg/libavfilter/af_dcshift.c`
- **Purpose:** Add DC offset to audio, optionally with limiter-like handling near extremes.
- **Important symbols/config:** `dcshift`, `limitergain`, computed `limiterthreshold`.
- **Dependencies:** S32P-only processing.
- **Integration role:** Straight per-sample arithmetic transform in one filter stage.
- **Risks:** DC offset can cause clipping/headroom loss; limiter mode behavior depends heavily on shift sign and threshold math.
- **Study notes:** Initialization precomputes threshold once; runtime command support is not exposed here.

## `sources/multimedia/ffmpeg/libavfilter/af_deesser.c`
- **Purpose:** De-esser reducing sibilance via transient/sense detection and adaptive attenuation.
- **Important symbols/config:** `intensity`, `max`, `frequency`, output `mode` (`input/output/ess`), per-channel `DeesserChannel` state.
- **Dependencies:** DBLP-only, per-channel persistent state.
- **Integration role:** Supports bypass via timeline disable and debug-like alternate outputs (`ESS_MODE`).
- **Risks:** Highly nonlinear tuning (`pow(intensity,5)` etc.) can be sensitive; sample-rate scaling affects behavior significantly.
- **Study notes:** Algorithm alternates two IIR paths with `flip` to smooth response.

## `sources/multimedia/ffmpeg/libavfilter/af_dialoguenhance.c`
- **Purpose:** Convert stereo input to surround output with dialogue enhancement (center extraction/enhancement).
- **Important symbols/config:** `original`, `enhance`, `voice`, FFT params (`fft_size`, `overlap`), multiple working frames, TX contexts/functions.
- **Dependencies:** libavutil TX (`av_tx_*`) and included templates `dialoguenhance_template.c` for float/double specializations.
- **Integration role:** Fixed-size overlap processing in `activate()`; outputs surround layout from stereo input.
- **Risks:** Heavy state and buffer management; correctness depends on template implementation and FFT init paths.
- **Study notes:** `config_input()` picks FFT size by sample rate and binds typed implementation (`de_stereo_float/double`).

## `sources/multimedia/ffmpeg/libavfilter/af_drmeter.c`
- **Purpose:** Metadata/analysis filter measuring dynamic range (DR) from peak and RMS block histograms.
- **Important symbols/config:** `time_constant` (`length`), per-channel `ChannelStats`, histogram bins (`BINS=32768`).
- **Dependencies:** Float formats only (`FLT/FLTP`).
- **Integration role:** Pass-through audio; prints per-channel and overall DR on uninit.
- **Risks:** Final report depends on receiving enough samples/blocks; logging at teardown may be easy to miss in automated pipelines.
- **Study notes:** DR uses “second peak” style estimate plus top-20%-RMS windowing from block histograms.

## `sources/multimedia/ffmpeg/libavfilter/af_dynaudnorm.c`
- **Purpose:** Dynamic audio normalization with frame-wise gain analysis, Gaussian smoothing, optional DC correction and compression.
- **Important symbols/config:** `frame_len_msec`, `filter_size`, `peak`, `maxgain`, `targetrms`, `coupling`, `correctdc`, `compress`, `threshold`, `overlap`, optional custom curve `expr`.
- **Dependencies:** Internal buffer queue (`bufferqueue.h`), AVExpr evaluator, DBLP-only, slice-threaded gain-history updates/amplification.
- **Integration role:** Stateful lookahead-like pipeline: analyze frames -> queue -> emit with smoothed gain; handles EOF flush and runtime command updates.
- **Risks:** Complex state machine (multiple queues, histories, boundary modes); runtime filter-size changes resize queues; memory/latency scale with frame/filter settings.
- **Study notes:** Key flow is `analyze_frame()` + `update_gain_history()` + delayed `amplify_channels()` output loop.

## `sources/multimedia/ffmpeg/libavfilter/af_earwax.c`
- **Purpose:** Stereo widening/headphone cue effect via fixed 32-tap FIR crossfeed matrix (from SoX earwax style).
- **Important symbols/config:** Static `filt[]` taps, per-path `taps` history, helper `scalarproduct()`, `convolve()`, `mix()`.
- **Dependencies:** Strict format/layout/rate: `S16P`, stereo, 44100 Hz.
- **Integration role:** Processes each channel through two FIRs then mixes cross terms to produce widened stereo.
- **Risks:** Hardcoded sample-rate/format constraints limit graph compatibility; scalar product is non-optimized C loop.
- **Study notes:** Maintains per-path overlap history (`NUMTAPS`) for continuous convolution across frames.

## `sources/multimedia/ffmpeg/libavfilter/af_extrastereo.c`
- **Purpose:** Simple stereo widening by amplifying side component around channel average.
- **Important symbols/config:** `mult` (difference coefficient), `clip`.
- **Dependencies:** Packed float stereo only (`AV_SAMPLE_FMT_FLT` + stereo layout).
- **Integration role:** Lightweight per-sample transform with optional clipping and runtime command support.
- **Risks:** Large `mult` can overdrive quickly; clipping may add distortion.
- **Study notes:** Equivalent to mid/side scaling with fixed mid gain: `L/R = avg + mult*(orig-avg)`.

