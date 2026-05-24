# Research: sources/multimedia/ffmpeg/libavfilter/af_sidechaincompress.c

Source group: `group-023498-053b6696b141`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/ffmpeg/libavfilter/af_join.c`
- **Purpose:** Joins multiple audio inputs into one multichannel output by mapping input channels to output channels.
- **Important symbols/config:** `JoinContext`, `ChannelMap`, options `inputs`, `channel_layout`, `map`; map syntax `input.channel-output_channel` with `|` separators.
- **Dependencies:** FFmpeg filter core (`avfilter.h`, `audio.h`, `formats.h`) and channel layout helpers (`av_channel_layout_*`).
- **Integration role:** Dynamic-input audio filter (`AVFILTER_FLAG_DYNAMIC_INPUTS`) that negotiates planar sample formats and constructs output frames by re-referencing input plane buffers.
- **Risks:** Strict map parsing/errors; auto-mapping can fail on unordered/unknown channel layouts; synchronization behavior depends on input 0 and minimum available samples across inputs.
- **Study notes:** Focus on `parse_maps`, `join_config_output` (explicit + guessed mapping), and `activate`/`try_push_frame` frame assembly and EOF handling.

## `sources/multimedia/ffmpeg/libavfilter/af_ladspa.c`
- **Purpose:** Wraps LADSPA plugins as FFmpeg audio filters (effect mode with input, or generator mode without input).
- **Important symbols/config:** `LADSPAContext`; options `file/plugin/controls/sample_rate/nb_samples/duration/latency`; control syntax `cN=value` or positional values.
- **Dependencies:** Dynamic loading (`dlopen/dlsym`), LADSPA C API (`ladspa.h`), FFmpeg FIFO (`AVFifo`) for PTS/sample metadata tracking.
- **Integration role:** Builds ports dynamically from plugin descriptor, instantiates handles, connects audio/control ports, supports runtime control changes via `process_command`.
- **Risks:** Plugin discovery/path issues; required controls must be set or init fails; latency compensation relies on output control named `"latency"` and can alter trim/pad behavior.
- **Study notes:** Read `init` (plugin load + port classification), `connect_ports`, `filter_frame` (latency trimming and PTS repair), and `request_frame` generator branch.

## `sources/multimedia/ffmpeg/libavfilter/af_loudnorm.c`
- **Purpose:** Implements EBU R128 loudness normalization with dynamic mode + true-peak limiter, plus optional linear one-pass mode.
- **Important symbols/config:** `LoudNormContext`; options `I/LRA/TP`, measured values, `offset`, `linear`, `dual_mono`, `print_format`, `stats_file`.
- **Dependencies:** Internal `ff_ebur128` loudness engine; heavy buffer math for 3s analysis windows, Gaussian-smoothed gain trajectory, and limiter state machine.
- **Integration role:** Stateful filter with custom `activate`; consumes fixed 3s then 100ms blocks in dynamic mode; prints summary/JSON stats at uninit.
- **Risks:** Complex state transitions (`FIRST_FRAME/INNER/FINAL/LINEAR`), high algorithmic coupling between limiter and loudness stats, and edge behavior near EOS/flush.
- **Study notes:** Start with `init` linear-mode gating, then `filter_frame` per-frame modes, `true_peak_limiter`, and `flush_frame` EOS completion logic.

## `sources/multimedia/ffmpeg/libavfilter/af_lv2.c`
- **Purpose:** Wraps LV2 plugins for FFmpeg audio filtering/generation.
- **Important symbols/config:** `LV2Context`; options `plugin` URI, `controls`, `sample_rate`, `nb_samples`, `duration`; runtime `process_command` updates controls by symbol.
- **Dependencies:** Lilv (`lilv.h`) for plugin discovery/instantiation; LV2 URID/Atom/buf-size feature APIs.
- **Integration role:** Loads plugin by URI, introspects port classes (audio/control/atom), creates dynamic input when needed, connects ports per frame, runs `lilv_instance_run`.
- **Risks:** Port typing assumptions (optional/non-audio ports), control parsing is permissive (`atof`), and atom sequence buffer sizing is fixed (`9624` bytes).
- **Study notes:** Inspect `init` port classification, `config_output` feature setup + control parsing, and `connect_ports` audio/atom/control wiring behavior.

## `sources/multimedia/ffmpeg/libavfilter/af_mcompand.c`
- **Purpose:** Multiband compander/expander: splits into crossover bands, applies per-band transfer curves and envelope tracking, then recombines.
- **Important symbols/config:** `MCompandContext`, `CompBand`, `CompandT`; single `args` string encodes attack/decay, curve radius, points, crossover freq, delay, gain.
- **Dependencies:** FFmpeg audio buffers + custom crossover IIR implementation; double-planar sample format only (`AV_SAMPLE_FMT_DBLP`).
- **Integration role:** Output config parses/allocates per-band structures, optional lookahead delay buffers, and crossover filter state; `filter_frame` processes each channel/band.
- **Risks:** Highly dense argument grammar; many parse-time failure paths; lookahead delay code notes its own limitations; significant per-band memory/state complexity.
- **Study notes:** Prioritize `config_output` parser, `parse_points` curve construction/smoothing, `crossover` math, and `mcompand_channel` delay+gain application.

## `sources/multimedia/ffmpeg/libavfilter/af_pan.c`
- **Purpose:** Channel remix/panning using user-defined linear gain expressions.
- **Important symbols/config:** `PanContext`; `args` format `out_layout|out_ch=expr|...`; supports named channels (e.g., `FL`) or numbered (`c0`), optional `<` renormalization.
- **Dependencies:** `libswresample` (`SwrContext`) for matrix/mapping execution; channel layout parsing via FFmpeg helpers.
- **Integration role:** Parses gain matrix at init, finalizes mapping/matrix after real input layout is known, then per-frame conversion via `swr_convert`.
- **Risks:** Rejects mixed named+numbered input references; max 64 channels; renormalization may hide configuration mistakes if coefficients nearly cancel.
- **Study notes:** Read `init` grammar/validation, `are_gains_pure` optimization path, and `config_props` for runtime mapping vs full matrix setup.

## `sources/multimedia/ffmpeg/libavfilter/af_replaygain.c`
- **Purpose:** ReplayGain scanner (analysis-only) that computes track gain and peak from weighted stereo loudness analysis.
- **Important symbols/config:** `ReplayGainContext`, huge `freqinfos[]` table (sample-rate-specific Yule/Butterworth coefficients), exported readonly options `track_gain`, `track_peak`.
- **Dependencies:** Filtered stereo-only float processing; fixed window size (sample_rate/20) with optimized IIR history buffers.
- **Integration role:** Metadata-only filter (`AVFILTER_FLAG_METADATA_ONLY`): processes frames, updates histogram/peak, logs final gain/peak at EOF.
- **Risks:** Strict format constraints (stereo + specific rates + float); analysis depends on coefficient table coverage; no audio modification but still allocates temp frame.
- **Study notes:** Focus on `query_formats`, `config_input` coefficient selection, `yule_filter_*` + `butter_filter_*`, and `calc_replaygain`.

## `sources/multimedia/ffmpeg/libavfilter/af_rubberband.c`
- **Purpose:** Time-stretch and pitch-shift using the Rubber Band library.
- **Important symbols/config:** `RubberBandContext`; runtime-adjustable `tempo`/`pitch`; option groups for transients/detector/phase/window/smoothing/formant/pitch quality/channel coupling.
- **Dependencies:** `rubberband-c` API; float planar audio format (`AV_SAMPLE_FMT_FLTP`).
- **Integration role:** Creates `RubberBandState` in `config_input`, consumes exact required sample blocks, retrieves variable output, maintains PTS using accumulated output sample count.
- **Risks:** Latency and block-size sensitivity from `rubberband_get_samples_required`; EOF handling depends on internal availability and `last_pts`; runtime param changes alter required input block size.
- **Study notes:** Trace `config_input`, `activate`, and `filter_frame` to understand buffering, PTS derivation, and how EOF flushing is triggered.

## `sources/multimedia/ffmpeg/libavfilter/af_sidechaincompress.c`
- **Purpose:** Implements both `sidechaincompress` (2-input) and `acompressor` (single-input) with shared compressor core.
- **Important symbols/config:** `SidechainCompressContext`; options `threshold/ratio/attack/release/makeup/knee/link/detection/mode/mix/level_in/level_sc`.
- **Dependencies:** Optional component compilation via `config_components.h`; `AVAudioFifo` for dual-input synchronization; Hermite interpolation (`hermite.h`) for soft knee.
- **Integration role:** `compressor()` computes envelope from sidechain, applies gain to program material; `sidechaincompress` path aligns streams via FIFOs, `acompressor` path processes in-place/per-frame.
- **Risks:** FIFO growth/latency implications with mismatched input timing; parameter extremes (ratio fake infinity, knee edges) can be hard to reason about; RMS mode alters threshold domain.
- **Study notes:** Read `compressor_config_output` (derived thresholds), `output_gain`, and dual-input `activate` synchronization logic.

## `sources/multimedia/ffmpeg/libavfilter/af_silencedetect.c`
- **Purpose:** Detects silence intervals and annotates/logs `silence_start`, `silence_end`, `silence_duration`.
- **Important symbols/config:** `SilenceDetectContext`; options `noise`, `duration`, `mono`; function pointer dispatch by sample format.
- **Dependencies:** FFmpeg metadata/timestamp helpers; supports interleaved and planar sample types (dbl/flt/s32/s16).
- **Integration role:** Metadata-only filter; scans each sample (or per-channel sample in mono mode), tracks consecutive below-threshold counts, emits events in frame metadata and log.
- **Risks:** Per-sample scanning cost on long/high-rate streams; semantics differ between mono/non-mono modes (`independent_channels`); sample-rate changes rescale in-progress counters.
- **Study notes:** Examine `update` event state machine and macro-generated detectors (`SILENCE_DETECT*`) for format-specific behavior.

## `sources/multimedia/ffmpeg/libavfilter/af_silenceremove.c`
- **Purpose:** Removes silence at start/stop (optionally repeating), with selectable detection metrics and timestamp strategies.
- **Important symbols/config:** `SilenceRemoveContext`; start/stop periods/durations/thresholds/modes, `detection` (`avg/rms/peak/median/ptp/dev`), `window`, `timestamp` (`write/copy`).
- **Dependencies:** Includes `silenceremove_template.c` twice (float/double specializations) for core per-sample trim logic.
- **Integration role:** Stateful timeline-internal filter; buffers windows/queues, computes detection statistics, conditionally outputs trimmed frames, rewrites or preserves PTS.
- **Risks:** Many interacting knobs (start/stop/restart/window) can produce non-obvious behavior; significant state/memory setup per channel; only FLT/DBL supported.
- **Study notes:** Understand lifecycle in `config_input`/`config_output`, then follow `activate` fast-paths and `filter_start_*`/`filter_stop_*` flow from template code.

## `sources/multimedia/ffmpeg/libavfilter/af_sofalizer.c`
- **Purpose:** Binaural virtualization using SOFA HRTF data, producing stereo from arbitrary input layouts.
- **Important symbols/config:** `SOFAlizerContext`; options `sofa`, `gain`, `rotation/elevation/radius`, `type` (`time`/`freq`), `speakers`, `lfegain`, `framesize`, `normalize`, `interpolate`, `minphase`, neighbor steps.
- **Dependencies:** `mysofa` for HRTF loading/interpolation; FFmpeg TX FFT API + `AVFloatDSP`; multithreaded slice execution.
- **Integration role:** Loads and preprocesses SOFA dataset, maps input channel positions to virtual speakers, builds per-ear IR/HRTF data, then convolves in time or frequency domain each frame.
- **Risks:** High memory/CPU footprint; strict SOFA validity and channel-position assumptions; clipping risk (explicit warning); many allocations and error paths in `load_data`.
- **Study notes:** Start with `preload_sofa` + `get_speaker_pos`, then `load_data` (IR/HRTF preparation), and compare `sofalizer_convolute` vs `sofalizer_fast_convolute` execution paths.

