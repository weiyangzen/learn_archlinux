# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/spectrum/gstspectrum.c

Source group: `group-025024-38bb1adc46aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/spectrum/gstspectrum.c`
- **Purpose**: Implements the `spectrum` GStreamer audio analyzer element (`GstAudioFilter` subclass) that runs FFT over incoming audio and optionally posts `"spectrum"` element bus messages (magnitude/phase per band) at a configurable time interval.
- **Important symbols/configuration**:
  - Type/registration: `G_DEFINE_TYPE(GstSpectrum, ..., GST_TYPE_AUDIO_FILTER)`, `GST_ELEMENT_REGISTER_DEFINE(spectrum, ...)`, `GST_PLUGIN_DEFINE(...)`.
  - Caps: `ALLOWED_CAPS` accepts interleaved `S16/S24/S32/F32/F64`.
  - Key properties: `post-messages`, `message-magnitude`, `message-phase`, `interval`, `bands`, `threshold`, `multi-channel`.
  - Core lifecycle/hooks: `gst_spectrum_start/stop/setup/transform_ip`, `gst_spectrum_reset_state`, `gst_spectrum_alloc_channel_data`.
  - FFT path: `gst_spectrum_run_fft` uses Hamming window + `gst_fft_f32_fft`, accumulates dB magnitude and phase, then averages in `gst_spectrum_prepare_message_data`.
  - Message building: `gst_spectrum_message_new` emits timing fields (`timestamp`, `stream-time`, `running-time`, `duration`, deprecated `endtime`) plus magnitude/phase containers (`GST_TYPE_LIST` or nested `GST_TYPE_ARRAY` in multichannel mode).
- **Dependencies**:
  - GStreamer core/base/audio/FFT APIs (`GstBaseTransform`, `GstAudioFilter`, `gst_fft_f32_*`, `gst_segment_*`, `gst_element_post_message`).
  - GLib (`GObject`, `GValue`, `GMutex`, memory helpers).
  - `libm` (`log10`, `atan2`).
- **Integration role**:
  - In-place transform (`transform_ip`) with `passthrough_on_same_caps=TRUE`; audio flows unchanged while analysis side-effects are posted to bus.
  - `setup` selects format-specific sample readers and (re)initializes analysis state on caps/property changes.
  - Interval accounting includes nanosecond-to-frame rounding correction via `error_per_interval`/`accumulated_error`.
- **Risks / notable issues**:
  - `input_data_mixed_int24_max()` initializes `v` once outside frame loop and does not reset per sample frame, which appears to cause cumulative contamination across frames.
  - `gst_spectrum_transform_ip()` holds `spectrum->lock` while mapping/processing full buffer; heavy lock scope may increase contention with runtime property updates.
  - Some property writes (`threshold`, `message_*`, `post_messages`) are unsynchronized while processing reads them under lock; potential data race semantics in strict C memory model.
  - Magnitude path computes `log10(val)` where `val` can be zero (silence), relying on threshold clamp afterward.
  - Backward-compat field `endtime` is kept despite being deprecated.
- **Study notes**:
  - Follow state variables together: `num_frames`, `num_fft`, `frames_todo`, `message_ts`, `input_pos` to understand when FFT vs message emission happens.
  - Multi-channel mode changes both ingestion behavior and message schema shape (array-of-arrays), so consumers must branch accordingly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/spectrum/gstspectrum.h`
- **Purpose**: Declares public/semipublic type and internal instance/channel state for the spectrum plugin.
- **Important symbols/configuration**:
  - Type macros: `GST_TYPE_SPECTRUM`, `GST_SPECTRUM(...)`, class checks.
  - `GstSpectrumInputData` function pointer abstracts format/channel-specific sample extraction.
  - `GstSpectrumChannel` holds per-channel FFT context and working buffers:
    - `input`, `input_tmp`, `freqdata`, `spect_magnitude`, `spect_phase`, `fft_ctx`.
  - `GstSpectrum` instance fields capture:
    - User properties (`interval`, `bands`, `threshold`, `multi_channel`, message flags).
    - Runtime scheduling/state (`frames_per_interval`, `frames_todo`, `num_frames`, `num_fft`, `message_ts`, rounding-error fields).
    - Synchronization (`GMutex lock`) and selected input reader (`input_data`).
- **Dependencies**:
  - Includes `gst/gst.h`, `gst/audio/gstaudiofilter.h`, `gst/fft/gstfftf32.h`.
- **Integration role**:
  - Defines ABI contract used by `gstspectrum.c`; channels are dynamically allocated based on negotiated audio channels and `multi-channel`.
- **Risks / notes**:
  - Large mutable state in one struct increases coupling; changes to processing logic can easily affect timing/message semantics.
  - Comment typo (`mangitude`) hints low-risk maintenance roughness but no functional impact.
- **Study notes**:
  - Treat `GstSpectrumChannel` as the core per-channel analysis unit; most algorithm changes should localize there.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/spectrum/meson.build`
- **Purpose**: Build wiring for the `gstspectrum` plugin shared library and doc source registration.
- **Important symbols/configuration**:
  - Source/header lists: `spectrum_sources`, `spectrum_headers`.
  - Plugin docs mapping: `plugin_sources += { 'spectrum': ... }`.
  - Feature gate: early `subdir_done()` when Meson option `spectrum` is disabled.
  - Library target: `library('gstspectrum', ...)` with install into `plugins_install_dir`.
- **Dependencies**:
  - Build deps: `gstbase_dep`, `gstfft_dep`, `gstaudio_dep`, `libm`.
  - Compile args/include come from shared project settings (`gst_plugins_good_args`, `configinc`).
- **Integration role**:
  - Registers this element as part of `gst-plugins-good` plugin set; controls whether it is built/installed in distribution builds.
- **Risks / study notes**:
  - If `gstfft_dep` or `libm` linkage changes, this plugin can fail at build/link time even if other audio plugins build.
  - Option gating means runtime availability depends on Meson feature configuration, not just source presence.

