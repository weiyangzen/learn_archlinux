# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajadeviceprovider.cpp

Source group: `group-024517-858dacca0de0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/.clang-format`
- **Purpose:** Local formatting policy for this AJA plugin subtree.
- **Important config:** `Language: Cpp`, `BasedOnStyle: Google`.
- **Dependencies/integration:** Affects contributor/editor/CI formatting behavior where clang-format is used.
- **Risks:** Very minimal config; style drift may still happen for options not explicitly pinned.
- **Study notes:** Treat as inherited-style marker, not a full style contract.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/README.md`
- **Purpose:** User-facing build/runtime overview and pipeline examples for AJA source/sink plugin.
- **Important config:** Requires AJA NTV2 SDK `>=16`; Meson option `aja-sdk-dir`; fallback builds NTV2 SDK as subproject.
- **Dependencies:** GStreamer core + AJA SDK + card driver/device node access.
- **Integration role:** Entry point for operators/developers to validate capture, playback, and loop-through pipelines.
- **Risks:** Examples assume specific caps/rates/channel layouts; may fail on cards with different capability matrices.
- **Study notes:** Good quick map of element topology: `ajasrc -> ajasrcdemux` and `ajasinkcombiner -> ajasink`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajacommon.cpp`
- **Purpose:** Core shared runtime for AJA plugin: format mapping, caps/video-info conversion, custom meta, DMA allocator, device handle/locking, frame-range allocation, enum type registration.
- **Important symbols/configuration:** `format_map`, `gst_ntv2_supported_caps`, conversion helpers (`*_from_caps`, `*_to_caps`), `GstAjaAudioMeta`, `GstAjaAllocator`, `gst_aja_ntv2_device_find_unallocated_frames`, `gst_aja_common_init`.
- **Dependencies:** Heavy AJA NTV2 API usage (`CNTV2*`, frame/format helpers, DMA lock/unlock), GStreamer core/video/base types, GLib atomics and type system.
- **Integration role:** Shared foundation consumed by source/sink/provider/combiner for negotiation, buffer ownership, and hardware-safe global coordination.
- **Risks:**
  - Mapping table appears inconsistent: duplicate `GST_AJA_VIDEO_FORMAT_720p_5000` entry where one maps to `NTV2_FORMAT_720p_2500` (likely intended `GST_AJA_VIDEO_FORMAT_720p_2500`).
  - Uses `g_assert`/`g_assert_not_reached` in conversion paths; bad inputs can hard-abort in debug-enabled builds.
  - Freed DMA cache keeps up to 8 blocks; memory pressure and lock/unlock behavior depend on traffic pattern.
- **Study notes:** This is the highest-leverage file for understanding plugin behavior and most likely regression surface.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajacommon.h`
- **Purpose:** Public internal header for shared AJA plugin ABI: types, enums, allocator/device APIs, conversion APIs, and RAII device locker.
- **Important symbols/configuration:** `GstAjaAudioMeta`, `GstAjaNtv2Device`, `GstAjaAllocator`, large enum set (`AudioSystem`, `InputSource`, `VideoFormat`, etc.), function declarations used across modules.
- **Dependencies:** AJA headers (`ajabase`, `ajantv2`) and GStreamer (`gst`, `video`, `base`).
- **Integration role:** Contract layer binding all AJA plugin units to consistent type registration and conversion behavior.
- **Risks:** Macro naming typo style (`GST_IS_Aja_ALLOCATOR`) is inconsistent; likely harmless but maintainability noise.
- **Study notes:** Keep this file side-by-side with `gstajacommon.cpp` when tracing enum/property flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajadeviceprovider.cpp`
- **Purpose:** Implements GStreamer `GstDeviceProvider` for AJA device discovery and `GstDevice` wrappers that instantiate `ajasrc`/`ajasink`.
- **Important symbols/configuration:** `gst_aja_device_provider_probe`, `gst_aja_device_new`, `gst_aja_device_create_element`.
- **Dependencies:** AJA device scanner/features API; GStreamer device/provider APIs; shared caps helper `gst_ntv2_supported_caps`.
- **Integration role:** Enables dynamic discovery (`gst-device-monitor`, autoselection UIs) and pre-populates rich per-device properties.
- **Risks:** Device capability snapshot is probe-time only; hot changes after probe are not reflected automatically.
- **Study notes:** Properties exported here (IO counts, SDI/4k/8k support, etc.) are key for runtime selection heuristics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajadeviceprovider.h`
- **Purpose:** Type declarations for provider/device classes.
- **Important symbols:** `GstAjaDeviceProvider`, `GstAjaDevice` with `is_capture` and `device_index`.
- **Dependencies:** GStreamer GObject type macros and AJA scanner include.
- **Integration role:** Minimal class contract used by plugin registration and provider implementation.
- **Risks:** Low; mostly boilerplate definitions.
- **Study notes:** Confirms only index + capture/sink mode are stored in device object state.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasink.cpp`
- **Purpose:** Main `ajasink` element implementation: caps negotiation, board programming/routing, queueing, output thread/autocirculate transfer, audio/timecode/ANC handling.
- **Important symbols/configuration:** element properties (`channel`, `queue-size`, `start/end-frame`, `audio-system`, `sdi-mode`, `reference-source`, `handle-ancillary-meta`, etc.), `gst_aja_sink_set_caps`, `gst_aja_sink_render`, `output_thread_func`.
- **Dependencies:** AJA NTV2 + ANC SDK, shared common allocator/device helpers, GStreamer BaseSink, captions/timecode/ancillary metas.
- **Integration role:** Terminal hardware output stage; consumes video buffers with attached audio meta from `ajasinkcombiner`, programs global device routing, pushes frames via AutoCirculate.
- **Risks:**
  - Complex routing matrix logic (quad/TSI/SQD/quad-quad/HFR) is high regression risk.
  - Property docs mention `-1=disabled` for CEA line numbers, but properties are `guint` (cannot express `-1` directly).
  - Internal queue overrun drops frames and posts QoS; mis-sizing `queue-size` can destabilize output.
  - File header doc block says `SECTION:element-ajasrc` though file is sink (documentation mismatch).
- **Study notes:** Debug logs here are very detailed; enable `ajasink` and `aja` categories during bring-up.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasink.h`
- **Purpose:** `GstAjaSink` state layout and type macros.
- **Important symbols/configuration:** queue synchronization primitives, device/allocator/pools, all property-backed fields, runtime configuration (`video_format`, `quad_mode`, `vanc_mode`, `tc_indexes`).
- **Dependencies:** GStreamer base/video + shared common header.
- **Integration role:** Defines concurrency and lifecycle ownership model used by sink implementation.
- **Risks:** Macro bug: `GST_IS_AJA_SINK_CLASS(obj)` references `klass` instead of `obj`.
- **Study notes:** Field grouping (queue-lock-protected region vs others) is important when auditing threading correctness.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasinkcombiner.cpp`
- **Purpose:** Aggregator that pairs per-frame video with optional aligned audio and attaches `GstAjaAudioMeta` for `ajasink`.
- **Important symbols/configuration:** pad templates (`video` always sink, `audio` request sink, `src` video), `gst_aja_sink_combiner_aggregate`, `sink_event`, `sink_query`.
- **Dependencies:** GStreamer `GstAggregator`; shared audio meta API from `gstajacommon`.
- **Integration role:** Glue element between generic audio/video sources and hardware sink expectations (single video buffer carrying side-band audio buffer ref).
- **Risks:**
  - Assumes upstream delivers frame-aligned synchronized streams with no gaps.
  - Allocation query is proxied to sink; behavior depends on downstream availability/configuration.
- **Study notes:** Caps propagation injects `audio-channels` into outgoing video caps, which sink uses for audio system setup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasinkcombiner.h`
- **Purpose:** Class/instance declarations for combiner element.
- **Important symbols:** `GstAjaSinkCombiner` fields: `audio_sinkpad`, `video_sinkpad`, cached caps, `caps_changed`.
- **Dependencies:** GStreamer base/video + common header.
- **Integration role:** Lightweight state contract for aggregator logic.
- **Risks:** Low; mainly state container.
- **Study notes:** `caps_changed` is the trigger for regenerating src caps with `audio-channels`.

