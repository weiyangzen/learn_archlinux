# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/adaptivedemux/adaptive-demux-prelude.h

Source group: `group-024366-bbda5fc5b43b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/adaptivedemux/adaptive-demux-prelude.h`
- **Purpose:** Small prelude header that defines `GST_ADAPTIVE_DEMUX_API` for symbol visibility when building vs consuming the adaptivedemux library.
- **Important symbols/config:**
  - `BUILDING_GST_ADAPTIVE_DEMUX` controls export/import mode.
  - Maps to `GST_API_EXPORT` / `GST_API_IMPORT` from GStreamer config headers.
- **Dependencies:** Only `gst/gst.h`; relies on GStreamer visibility macros.
- **Integration role:** Included by public headers (`gstadaptivedemux.h`) so API annotations are consistent across platforms/toolchains.
- **Risks:** Misconfigured `BUILDING_GST_ADAPTIVE_DEMUX` or missing visibility macros can cause missing symbols or ABI exposure issues.
- **Study notes:** This is standard GStreamer-style ABI prelude wiring, not business logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/adaptivedemux/gstadaptivedemux.c`
- **Purpose:** Core abstract base implementation for adaptive streaming demuxers (manifest-driven, self-downloading streams, bitrate adaptation, live updates, seeking, stream/pad lifecycle).
- **Important symbols/config:**
  - Core type: `GstAdaptiveDemux` (`GST_TYPE_BIN` abstract subtype).
  - Locking model: `manifest_lock` (`GRecMutex`), `api_lock` (`GMutex`), `segment_lock` (`GMutex`) with strict acquisition order (`api_lock` then `manifest_lock`).
  - Stream/task model: per-stream `download_task`, global live `updates_task`.
  - Properties: `connection-speed` (kbps override), `bitrate-limit` (default `0.8f`).
  - Flow sentinels: internal `GST_ADAPTIVE_DEMUX_FLOW_SWITCH`; deprecated support for `GST_ADAPTIVE_DEMUX_FLOW_END_OF_FRAGMENT`.
  - Tunables/constants: `MAX_DOWNLOAD_ERROR_COUNT`, `SRC_QUEUE_MAX_BYTES`, `NUM_LOOKBACK_FRAGMENTS`.
- **Dependencies:**
  - GStreamer core/base (`gst/gst.h`, `gst/base/gstadapter.h`), GLib threading/cond primitives, `GstUriDownloader`.
  - Internal subclass contracts via vfuncs (manifest parsing, fragment selection, seek/period logic, bitrate selection).
- **Integration role:**
  - Acts as shared runtime engine used by adaptive protocol demux subclasses (e.g., HLS/DASH-style classes) that implement format-specific vfuncs.
  - Owns stream source bins (`uri_handler -> queue -> internal pad`), publishes src pads/events/caps/tags, and posts statistics/duration/error messages upstream in pipeline.
- **Key behavior highlights:**
  - Manifest arrives on sink pad, buffered by `GstAdapter`, parsed on EOS, then streams are created/prepared/exposed.
  - Live playback can run periodic manifest-refresh task and wake blocked stream tasks via `manifest_cond`.
  - Seek handling is comprehensive: flush/non-flush, instant rate change, live range clamping, snap-seek leader stream behavior, per-stream segment re-mapping.
  - Bitrate adaptation uses moving average of recent fragment rates and optional user cap (`bitrate-limit`).
- **Risks / tricky areas:**
  - High concurrency complexity with intentional lock drop/reacquire around `gst_task_join`, pad push, and element state changes; regression risk is deadlock/race.
  - Cancellation correctness depends on many repeated `stream->cancelled` checks after lock reacquisition.
  - TODO/FIXME markers indicate known rough edges (segment seeks, naming cleanup, possible duplicated EOS-finish signaling path, timing-stat bias after queue, period/segment refactor debt).
  - Error-path behavior mixes retries, status-code heuristics, and EOS conversion; edge cases in live boundaries/range requests are subtle.
- **Study notes:**
  - Read in passes: lifecycle/state changes, lock discipline, download loop, seek path, manifest-update loop.
  - For subclass work, focus on required vfuncs: `process_manifest`, `stream_update_fragment_info`, `stream_advance_fragment`, `seek`, `update_manifest_data`, live-range helpers.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/adaptivedemux/gstadaptivedemux.h`
- **Purpose:** Public/semipublic API for the adaptive demux base class, stream structs, and subclass vfunc contract.
- **Important symbols/config:**
  - Type/macros for casting/access (`GST_ADAPTIVE_DEMUX`, `GST_ADAPTIVE_DEMUX_SINK_PAD`, stats message name, etc.).
  - Public structs:
    - `GstAdaptiveDemuxStreamFragment` (URI/range/header/index/timing/bitrate).
    - `GstAdaptiveDemuxStream` (tasking, state flags, pending events/caps/tags, download stats).
    - `GstAdaptiveDemux` instance state (streams, manifest URIs, segment, clocks, props).
    - `GstAdaptiveDemuxClass` vfunc table (manifest, seek, live update, bitrate switching, chunking, period handling).
  - Exported helper APIs for stream creation, pushing buffers/events, fragment advancement, timing/QOS helpers.
- **Dependencies:** GStreamer core/base headers plus `gsturidownloader` and prelude visibility header.
- **Integration role:** Defines ABI boundary between the base engine and protocol-specific subclasses; consumers implement vfuncs and call helper APIs to cooperate with base threading/streaming behavior.
- **Risks:**
  - Macro bug risk: `GST_IS_ADAPTIVE_DEMUX_CLASS(obj)` references `klass` instead of `obj` in the provided macro body, which is likely a typo hazard.
  - Several mutable fields in public structs increase accidental misuse risk if lock/ownership expectations are not followed.
  - API marked unstable via build flags (seen in Meson), implying compatibility caution.
- **Study notes:** Treat comments in vfunc docs as contract requirements; many `.c` assumptions rely on subclass honoring them exactly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/adaptivedemux/meson.build`
- **Purpose:** Build definition for shared library `gstadaptivedemux-<api_version>` and corresponding pkg-config/dependency override.
- **Important symbols/config:**
  - Source set: `gstadaptivedemux.c`, header `gstadaptivedemux.h`.
  - Compile args include:
    - `-DGST_USE_UNSTABLE_API`
    - `-DBUILDING_GST_ADAPTIVE_DEMUX` (enables export macro path)
    - `-DG_LOG_DOMAIN="GStreamer-AdaptiveDemux"`
  - Package name: `gstreamer-adaptivedemux-1.0`.
  - Registers dependency via `meson.override_dependency(...)`.
- **Dependencies:** Links against `gstbase_dep` and `gsturidownloader_dep`; includes `configinc` and `libsinc`.
- **Integration role:** Makes adaptivedemux available as reusable library for other plugin components/subprojects and documentation source indexing (`libs_c_sources`).
- **Risks:** Marking unstable API signals potential ABI churn; downstreams should pin compatible versions and avoid assuming long-term stable symbols.
- **Study notes:** Build flags directly explain symbol-export behavior in `adaptive-demux-prelude.h` and unstable API posture in header/API surface.

