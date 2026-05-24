# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/audioresample/gstaudioresample.h

Source group: `group-024792-9859b2da6300`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstaudioresample.c`
- **Purpose**: Implements the `audioresample` GStreamer element (`GstBaseTransform` subclass) that converts raw audio sample rates while preserving timestamps/offsets and handling discontinuities, gaps, latency, and caps negotiation.
- **Important symbols/configuration**:
  - Registration/type: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`, `GST_PLUGIN_DEFINE`.
  - Defaults: `DEFAULT_QUALITY`, `DEFAULT_RESAMPLE_METHOD`, `DEFAULT_SINC_FILTER_MODE`, `DEFAULT_SINC_FILTER_AUTO_THRESHOLD`, `DEFAULT_SINC_FILTER_INTERPOLATION`.
  - Properties: `quality`, `resample-method`, `sinc-filter-mode`, `sinc-filter-auto-threshold`, `sinc-filter-interpolation`.
  - Core vfuncs: `transform_caps`, `fixate_caps`, `set_caps`, `transform_size`, `transform`, `submit_input_buffer`, `sink_event`, `query`.
  - Converter lifecycle: `gst_audio_resample_update_state()`, `gst_audio_resample_reset_state()`, `gst_audio_converter_new/update_config/free/reset`.
- **Dependencies**:
  - GStreamer core/base/audio APIs (`gst/gstutils.h`, `gst/base/gstbasetransform.h`, `gst/audio/audio.h`).
  - Uses `GstAudioConverter` as DSP backend rather than implementing resampling math directly.
  - `libm` indirectly for math support (declared in build file).
- **Integration role**:
  - Negotiates broad audio caps with unrestricted `rate` range and then fixates near peer-preferred rate.
  - Tracks sample-domain and time-domain continuity (`t0`, `samples_in/out`, offsets) and emits proper `DISCONT`.
  - Adds/adjusts latency in `GST_QUERY_LATENCY` based on converter filter history.
  - Handles `GAP` buffers explicitly by zero-filling and filter-state-aware drain behavior.
- **Risks / edge cases**:
  - Multiple `/* FIXME locking! */` markers in property setters imply potential thread-safety races when properties change during streaming.
  - Drain logic around format/rate changes is subtle; mistakes can cause audible clicks, truncated tails, or timestamp drift.
  - `transform_size` uses `resample->in` BPF for both directions; correctness depends on stable format assumptions.
  - Discontinuity tolerance (`rate >> 5`) is heuristic; unusual upstream jitter might still trigger reset artifacts.
- **Study notes**:
  - Read call flow in order: `start` -> `set_caps` -> `submit_input_buffer` -> `transform` -> `process`.
  - Focus on `gst_audio_resample_check_discont()` and gap handling to understand audible artifact prevention.
  - Compare `push_drain` vs `dump_drain`: one emits downstream, one only advances converter state internally.

### `gstaudioresample.h`
- **Purpose**: Declares the `GstAudioResample` final type and private instance state used by the `.c` implementation.
- **Important symbols/configuration**:
  - `GST_TYPE_AUDIO_RESAMPLE`, `G_DECLARE_FINAL_TYPE(...)`, `GST_ELEMENT_REGISTER_DECLARE(audioresample)`.
  - State fields for continuity: `need_discont`, `t0`, `in_offset0`, `out_offset0`, `samples_in`, `samples_out`.
  - Gap tracking: `num_gap_samples`, `num_nongap_samples`.
  - Tunables mirrored from properties: `method`, `quality`, sinc filter fields.
  - Negotiated/runtime state: `GstAudioInfo in/out`, `GstAudioConverter *converter`.
- **Dependencies**:
  - `gst/gst.h`, `gst/base/gstbasetransform.h`, `gst/audio/audio.h`.
- **Integration role**:
  - Serves as the ABI-visible struct definition within plugin source, enabling base-transform inheritance and per-instance resampler state.
- **Risks / edge cases**:
  - Mutable property and runtime fields in same struct reinforce need for synchronization discipline in streaming/property threads.
- **Study notes**:
  - Map each field to where it is reset/updated in `.c` to understand lifecycle correctness.

### `meson.build`
- **Purpose**: Build/install definition for the `audioresample` plugin library and its doc-source registration.
- **Important symbols/configuration**:
  - Source/header lists: `resample_sources`, `resample_headers`.
  - Docs integration: `plugin_sources += { 'audioresample': pathsep.join(doc_sources) }`.
  - Feature gate: `if get_option('audioresample').disabled() subdir_done() endif`.
  - Target: `library('gstaudioresample', ...)` installed to `plugins_install_dir`.
- **Dependencies**:
  - Compile args: `gst_plugins_base_args`.
  - Include dirs: `[configinc, libsinc]`.
  - Link deps: `[audio_dep, gst_base_dep, libm]`.
- **Integration role**:
  - Wires this element into gst-plugins-base build graph and plugin installation pipeline.
- **Risks / edge cases**:
  - Build depends on option toggles and availability of declared deps/includes; missing `libsinc`/audio deps will break this module.
- **Study notes**:
  - Verify `-Daudioresample` Meson option behavior when troubleshooting missing plugin binaries.

