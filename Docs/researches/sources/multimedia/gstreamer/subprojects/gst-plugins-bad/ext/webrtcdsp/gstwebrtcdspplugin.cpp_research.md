# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcdspplugin.cpp

Source group: `group-024355-900daf2dd3fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcdsp.cpp`

- **Purpose**: Implements `webrtcdsp`, a `GstAudioFilter`/`GstBaseTransform` element that runs WebRTC AudioProcessing (HPF, AEC, NS, AGC, optional VAD) on capture audio in fixed 10ms frames.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE(webrtcdsp, ...)`.
  - Caps: sink/src accept `S16 interleaved` and `F32 non-interleaved`, rates `{8000,16000,32000,48000}`, channels `[1, MAX]`.
  - Core state: `_GstWebrtcDsp` holds `GstAudioInfo`, adapters, `webrtc::AudioProcessing` instance (`apm`), probe linkage (`probe_name`, `probe`), and property-backed flags.
  - Frame model: `period_samples = rate / 100`, `period_size = period_samples * bpf`; output duration forced to `10ms`.
  - Config path: `gst_webrtc_dsp_setup()` builds `webrtc::AudioProcessing::Config` then `ApplyConfig`.
  - Echo integration: `gst_webrtc_dsp_analyze_reverse_stream()` pulls far-end data from `gst_webrtc_echo_probe_read()` and feeds `ProcessReverseStream`.
  - Processing path: `submit_input_buffer` -> adapters -> `generate_output` -> reverse analyze -> `ProcessStream`.
- **Dependencies**
  - GStreamer base/audio (`GstAudioFilter`, `GstAdapter`, `GstPlanarAudioAdapter`, buffer/meta/time APIs).
  - WebRTC APM headers/API (`modules/audio_processing/include/audio_processing.h`).
  - Local probe API (`gstwebrtcechoprobe.h`).
  - Build-time ABI branch via `HAVE_WEBRTC1`.
- **Integration role**
  - Capture-side preprocessor; needs matching-rate `webrtcechoprobe` in same top-level pipeline for AEC.
  - Posts voice activity element messages (`"voice-activity"`) and `GstAudioLevelMeta` when VAD is enabled and supported.
- **Risks / sharp edges**
  - Several properties are exposed but intentionally no-op/deprecated (`echo-suppression-level`, `experimental-agc`, `extended-filter`, `delay-agnostic`, VAD frame size/likelihood).
  - Strict AEC rate matching with probe; mismatch raises stream error.
  - Probe must exist before start; acquire-by-name can fail at runtime.
  - 10ms chunking + adapter buffering can introduce latency/behavior surprises on discontinuities.
  - Interleaved path checks `MAX_DATA_SIZE_SAMPLES`; very high channel/rate combos may fail setup.
- **Study notes**
  - Trace locking model: object lock vs probe lock to avoid deadlocks.
  - Compare `HAVE_WEBRTC1` branches (VAD support, `StreamConfig` constructor, stats API).
  - Validate property docs vs actual config fields to spot compatibility shims vs active controls.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcdsp.h`

- **Purpose**: Public type declaration/macros for `GstWebrtcDsp` element.
- **Important symbols/config**
  - GObject/GStreamer type macros for cast/check/class access.
  - `gst_webrtc_dsp_get_type()` and `GST_ELEMENT_REGISTER_DECLARE(webrtcdsp)`.
  - Includes unstable planar adapter API (`GST_USE_UNSTABLE_API` + `gstplanaraudioadapter.h`).
- **Dependencies**
  - GStreamer core/base/audio headers.
- **Integration role**
  - Shared interface boundary between plugin implementation and registration unit.
- **Risks / sharp edges**
  - Depends on unstable GStreamer API surface for planar buffering.
- **Study notes**
  - Minimal header; behavior is entirely in `.cpp`. Good anchor for locating type registration chain.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcdspplugin.cpp`

- **Purpose**: Plugin entrypoint; registers both `webrtcdsp` and `webrtcechoprobe`.
- **Important symbols/config**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(...)` for both elements.
  - `GST_PLUGIN_DEFINE(...)` metadata (`name=webrtcdsp`, description, license, package fields).
- **Dependencies**
  - Depends on element declarations in `gstwebrtcdsp.h` and `gstwebrtcechoprobe.h`.
- **Integration role**
  - Single loadable module that exposes both elements together, enabling AEC pairing by default deployment.
- **Risks / sharp edges**
  - Uses `ret |= ...` pattern with boolean; functionally OK but non-idiomatic.
- **Study notes**
  - Confirm plugin metadata/version wiring from build system (`VERSION`, `GST_PACKAGE_*`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcechoprobe.cpp`

- **Purpose**: Implements `webrtcechoprobe`, a passthrough audio element that records playback-side audio for DSP reverse-stream AEC analysis.
- **Important symbols/config**
  - Type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE(webrtcechoprobe, ...)`.
  - Global probe registry: `gst_aec_probes` list + `gst_webrtc_acquire_echo_probe` / `gst_webrtc_release_echo_probe`.
  - Threading: dedicated `GMutex` per probe (`GST_WEBRTC_ECHO_PROBE_LOCK`) rather than object lock.
  - Latency tracking: handles `GST_EVENT_LATENCY` in `src_event`, stores `latency` + upstream `delay`.
  - Buffer capture: `transform_ip` copies buffers, rewrites PTS to running-time, appends to adapter, trims to `MAX_ADAPTER_SIZE`.
  - Read API: `gst_webrtc_echo_probe_read()` aligns near capture time, computes skip/offset/size, pads silence when missing data.
- **Dependencies**
  - GStreamer audio/base + adapters, WebRTC constants via header include path, local header/API.
- **Integration role**
  - Feeds far-end reference stream to `webrtcdsp` for AEC; decouples pipeline timing via internal queue and delay estimation.
- **Risks / sharp edges**
  - Name-based singleton-style acquisition (`acquired` flag) can fail in multi-DSP/probe naming mistakes.
  - Time alignment logic falls back to heuristics when timestamps/latency unavailable.
  - Silent padding can mask starvation/timing issues while degrading AEC effectiveness.
  - Adapter cap (`1 MiB`) avoids unbounded growth but may drop old context under heavy backlog.
- **Study notes**
  - `gst_webrtc_echo_probe_read()` is the key algorithmic hotspot; inspect with timing diagrams.
  - Verify lock ordering assumptions against DSP side (object lock then probe lock).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/gstwebrtcechoprobe.h`

- **Purpose**: Public declarations for echo probe element and cross-element probe access/read APIs.
- **Important symbols/config**
  - Type macros and explicit probe lock/unlock macros.
  - `MAX_DATA_SIZE_SAMPLES` from WebRTC `audio_frame.h` rationale.
  - `_GstWebrtcEchoProbe` state fields: format, period sizing, latency/delay, adapters, acquisition flag.
  - Exported functions: `gst_webrtc_acquire_echo_probe`, `gst_webrtc_release_echo_probe`, `gst_webrtc_echo_probe_read`.
- **Dependencies**
  - GStreamer core/base/audio, unstable planar adapter API.
- **Integration role**
  - Contract used by `webrtcdsp` to discover and consume far-end audio safely.
- **Risks / sharp edges**
  - Shared mutable state exposed through C API; correctness depends on strict lock discipline.
- **Study notes**
  - Comments explain deadlock avoidance design; important for any concurrency refactor.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/webrtcdsp/meson.build`

- **Purpose**: Build wiring for optional `gstwebrtcdsp` plugin and WebRTC APM dependency resolution.
- **Important symbols/config**
  - Option gate: `webrtcdsp_opt`; early `subdir_done()` when disabled.
  - Source/header/doc aggregation into `plugin_sources` for docs tooling.
  - C++ standard default `c++17`; switches to `c++20` for MSVC fallback case.
  - Dependency strategy:
    - Prefer system `webrtc-audio-processing-2 (>=2.0)`.
    - Fallback to `webrtc-audio-processing-1 (>=1.0)` and set `HAVE_WEBRTC1`.
    - Final retry allows Meson fallback subproject for v2 (`allow_fallback: true`), requiredness tied to option.
  - Library target: `gstwebrtcdsp` linked with `gstbase`, `gstaudio`, `gstbadaudio`, `webrtc_dep`.
- **Dependencies**
  - Meson options/toolchain, GStreamer deps, WebRTC APM pkg-config/subproject availability.
- **Integration role**
  - Controls whether plugin is built, and which WebRTC API branch source compiles against.
- **Risks / sharp edges**
  - ABI/API differences between v1/v2 are compile-time gated; runtime behavior differs (notably VAD path).
  - MSVC standard override indicates compatibility sensitivity in fallback dependency code.
- **Study notes**
  - For reproducibility, capture which dependency path resolved in your environment; it changes feature behavior (`HAVE_WEBRTC1`).

