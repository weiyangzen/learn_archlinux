# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/gstbpmdetect.hh

Source group: `group-024333-be74314b3591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/gstbpmdetect.cc`

- **Purpose**: Implements `bpmdetect`, a `GstAudioFilter` analyzer element that estimates BPM from incoming PCM audio using SoundTouch `BPMDetect`, while passing audio through unchanged.
- **Important symbols/config**:
  - `G_DEFINE_TYPE_WITH_PRIVATE (GstBPMDetect, ..., GST_TYPE_AUDIO_FILTER)` and `GST_ELEMENT_REGISTER_DEFINE (bpmdetect, ...)`.
  - Private state: `gfloat bpm` (last emitted BPM) and `BPMDetect* detect`.
  - Compile-time format gating via `INTEGER_SAMPLES`/`FLOAT_SAMPLES` -> `ALLOWED_CAPS` (`S16` or `F32`, 8kHz+, mono/stereo).
  - Handles SoundTouch API namespace split with `HAVE_SOUNDTOUCH_1_4`.
- **Dependencies**:
  - GStreamer core/audio/base transform APIs.
  - SoundTouch BPM detector (`BPMDetect.h`).
  - C++ allocation/lifetime for detector instance.
- **Integration role**:
  - Lifecycle hooks (`setup`, `stop`, `finalize`, sink events) reset detector on caps/segment/EOS/flush transitions.
  - `transform_ip` ingests samples in 2048-frame chunks and emits `GST_TAG_BEATS_PER_MINUTE` tag events when BPM stabilizes enough (`>=1` and changed by `>=1`).
  - Stereo path copies chunk to temp buffer before `inputSamples()` to avoid in-place downmix mutation by SoundTouch.
- **Risks**:
  - Chunk loop decrements by fixed `2048` even on smaller final chunk; logic still terminates but is non-obvious and brittle for maintenance.
  - BPM emission threshold may suppress small but real BPM drift updates.
  - Frequent detector reset on segment/EOS/flush loses historical detection continuity by design.
- **Study notes**:
  - Good reference for tag-based analysis elements (no custom src metadata, uses tag events).
  - Demonstrates safe workaround for third-party library mutating input buffers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/gstbpmdetect.hh`

- **Purpose**: Public type declaration/header for `bpmdetect`.
- **Important symbols/config**:
  - Standard GObject/GStreamer type macros: `GST_TYPE_BPM_DETECT`, `GST_BPM_DETECT(...)`, etc.
  - `struct _GstBPMDetect` extends `GstAudioFilter`, stores `bpm` and `priv`.
  - `GST_ELEMENT_REGISTER_DECLARE (bpmdetect)` for plugin registration linkage.
- **Dependencies**:
  - `gst/gst.h`, `gst/base/gstbasetransform.h`, `gst/audio/gstaudiofilter.h`.
- **Integration role**:
  - Connects C plugin entry (`plugin.c`) to C++ implementation unit via declared type/registration symbol.
- **Risks**:
  - `bpm` appears both in public instance struct and private struct usage path; potential confusion about authoritative field if future edits diverge.
- **Study notes**:
  - Conventional GStreamer header pattern; useful for mapping object layout and registration surface quickly.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/gstpitch.cc`

- **Purpose**: Implements `pitch`, an audio transform element for tempo/rate/pitch manipulation using SoundTouch, with timestamp/segment/query handling.
- **Important symbols/config**:
  - `G_DEFINE_TYPE_WITH_PRIVATE (GstPitch, ..., GST_TYPE_ELEMENT)` and `GST_ELEMENT_REGISTER_DEFINE (pitch, ...)`.
  - Properties: `pitch`, `tempo`, `rate`, `output-rate` (`GST_PARAM_CONTROLLABLE`).
  - Private state: `stream_time_ratio`, `pending_segment`, `soundtouch::SoundTouch *st`.
  - `SUPPORTED_CAPS`: interleaved PCM `S16` or `F32`, 8k–192kHz, 1–16 channels.
- **Dependencies**:
  - GStreamer pads/events/queries/state APIs and `GstAudioInfo`.
  - SoundTouch `SoundTouch.h` runtime processor (`setTempo`, `setRate`, `setPitch`, `putSamples`, `receiveSamples`).
- **Integration role**:
  - Custom sink/src pads with chain/event/query handlers (not `GstBaseTransform`).
  - `gst_pitch_chain` feeds SoundTouch, handles reverse playback sample reversal, pulls processed output, recalculates PTS/duration/offset.
  - `gst_pitch_process_segment` rescales incoming segments and applied rates; supports `TIME`/`DEFAULT` formats.
  - Query handling rewrites duration/position/convert/latency according to `stream_time_ratio` and internal buffering.
- **Risks**:
  - Timestamp/offset math is complex; reverse playback and segment-rate interactions are high-regression areas.
  - Latency model tracks min/max via derived diff and posts latency messages; comment notes ambiguity around LATENCY event semantics.
  - Segment stalling (`pending_segment`) depends on later data availability; mis-ordering could produce flow errors.
  - Manual sample reversal/copy paths can be costly for large buffers.
- **Study notes**:
  - Strong example of nontrivial GStreamer time-domain transforms: segment rewriting, seek translation, query rewriting, and buffer metadata consistency.
  - Useful to compare against `audiofx` base classes when evaluating whether custom pad-level implementation is still necessary.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/gstpitch.hh`

- **Purpose**: Public declaration for `pitch` element instance/class and state fields.
- **Important symbols/config**:
  - Type macros: `GST_TYPE_PITCH`, `GST_PITCH(...)`, etc.
  - Instance fields include runtime parameters (`tempo`, `rate`, `output_rate`, `pitch`), negotiated `GstAudioInfo`, segment tracking, latency tracking, pads, and private pointer.
  - Registration declaration: `GST_ELEMENT_REGISTER_DECLARE (pitch)`.
- **Dependencies**:
  - `gst/gst.h`, `gst/audio/audio.h`.
- **Integration role**:
  - Defines the data contract used by `gstpitch.cc` event/query/chain logic and plugin registration.
- **Risks**:
  - Many mutable runtime fields on the public instance struct increase coupling and lock-discipline sensitivity.
- **Study notes**:
  - Header comments clearly distinguish semantic differences among `tempo`, `rate`, and `pitch`, helpful for behavior debugging.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/meson.build`

- **Purpose**: Build wiring for the `gstsoundtouch` plugin library and dependency detection across SoundTouch package naming variants.
- **Important symbols/config**:
  - Sources: `plugin.c`, `gstpitch.cc`, `gstbpmdetect.cc`; headers listed for docs export.
  - Dependency probing order: `soundtouch`, then `soundtouch-1.4`, then `soundtouch-1.0`.
  - Defines `-DHAVE_SOUNDTOUCH`; adds `-DHAVE_SOUNDTOUCH_1_4` when matched.
  - C++ exception handling logic:
    - `cpp_eh=none` -> `-DST_NO_EXCEPTION_HANDLING`.
    - Android host -> adds supported `-fexceptions`.
  - Adds `-Wno-undef` due to SoundTouch headers.
  - Builds shared plugin with `cpp_std=c++14`.
- **Dependencies**:
  - Meson options (`soundtouch`, `cpp_eh`), `gstaudio_dep`, detected SoundTouch pkg-config dep.
- **Integration role**:
  - Controls whether plugin is built/installed and how compile-time macros shape source compatibility paths.
- **Risks**:
  - Package-name fallback heuristics may miss distro-specific pkg-config aliases (explicitly noted in comment).
  - Exception flag handling differs by toolchain; misconfiguration can cause runtime terminate behavior across C++/C boundaries.
- **Study notes**:
  - Key file for diagnosing “plugin missing” or ABI/config mismatches before inspecting C++ code.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/soundtouch/plugin.c`

- **Purpose**: GStreamer plugin entrypoint registering both SoundTouch-based elements.
- **Important symbols/config**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER (pitch, plugin)` and `GST_ELEMENT_REGISTER (bpmdetect, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `soundtouch`, description, version/license/package origin.
- **Dependencies**:
  - GStreamer plugin API; headers `gstpitch.hh` and `gstbpmdetect.hh`.
- **Integration role**:
  - Aggregates element registration into one loadable plugin module (`gstsoundtouch` from Meson build).
- **Risks**:
  - Uses `ret |= ...` pattern; works for boolean accumulation but is less explicit than short-circuit checks for failure reporting granularity.
- **Study notes**:
  - Minimal registrar file; debugging element availability should first check this registration path plus Meson dependency gating.

