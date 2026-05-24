# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gsthdv1394src.h

Source group: `group-024954-7b1b377c6de8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gst1394.c`
- **Purpose**: Plugin entrypoint for the `1394` GStreamer plugin; registers IEEE1394 source elements.
- **Important symbols/config**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(dv1394src, plugin)`.
  - `hdv1394src` registration is conditional on `HAVE_LIBIEC61883`.
  - `GST_PLUGIN_DEFINE(..., "1394", ..., plugin_init, VERSION, ...)`.
- **Dependencies**: GStreamer core; local element headers (`gstdv1394src.h`, optional `gsthdv1394src.h`).
- **Integration role**: Connects compiled elements into plugin discovery/registry.
- **Risks**:
  - `ret |= ...` means partial registration can still yield truthy success behavior depending on macro return conventions.
  - Build-time feature mismatch (`HAVE_LIBIEC61883`) changes runtime element availability.
- **Study notes**: Start here for plugin composition; actual behavior is in `gstdv1394src.c` and `gsthdv1394src.c`.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gst1394clock.c`
- **Purpose**: Custom `GstSystemClock` subclass deriving timestamps from IEEE1394 cycle timer.
- **Important symbols/config**:
  - Type registration: `gst_1394_clock_get_type()` -> `GST_TYPE_SYSTEM_CLOCK`.
  - Clock capability: `GST_CLOCK_FLAG_CAN_SET_MASTER`.
  - Core timing: `gst_1394_clock_get_internal_time()` uses `raw1394_read_cycle_timer()`.
  - Wrap handling via `cycle_timer_lo`/`cycle_timer_hi`.
  - Public API: `gst_1394_clock_new`, `gst_1394_clock_set_handle`, `gst_1394_clock_unset_handle`.
- **Dependencies**: GObject type system, GStreamer clock API, `libraw1394`.
- **Integration role**: Provided by `dv1394src` as pipeline clock source to align capture timing with bus timing.
- **Risks**:
  - If `handle` is unset, returns `GST_CLOCK_TIME_NONE`; downstream timing depends on state transitions being correct.
  - Cycle overflow logic assumes monotonic progression and correct read cadence.
  - Locking is local to clock object; correctness depends on external handle lifecycle discipline.
- **Study notes**: Time conversion formula is central: seconds from high bits + microseconds from cycle count bits.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gst1394clock.h`
- **Purpose**: Public declaration of `Gst1394Clock`.
- **Important symbols/config**:
  - `G_DECLARE_FINAL_TYPE(Gst1394Clock, ..., GstSystemClock)`.
  - Struct fields include `raw1394handle_t handle`, `cycle_timer_lo`, `cycle_timer_hi`.
  - API: `gst_1394_clock_new/set_handle/unset_handle`.
- **Dependencies**: `gst/gst.h`, `gst/gstsystemclock.h`, `libraw1394/raw1394.h`.
- **Integration role**: Shared interface used by source element(s), especially `dv1394src`.
- **Risks**: Exposes internal struct fields in header (not fully opaque), increasing coupling.
- **Study notes**: Confirms clock is intentionally hardware-handle-aware, not generic system time.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gst1394probe.c`
- **Purpose**: Historical/property-probe support for discovering 1394 device GUIDs.
- **Important symbols/config**:
  - Entire implementation is disabled under `#if 0`.
  - Contains helper for GUID enumeration and `GstPropertyProbe` interface glue.
- **Dependencies**: `libraw1394`, `libavc1394`, `rom1394`, GStreamer.
- **Integration role**: Currently none at runtime due to compile-time exclusion.
- **Risks**:
  - Dead code can drift from current APIs.
  - Uses deprecated `GValueArray`/property probe patterns (legacy maintenance burden).
- **Study notes**: Useful as reference for GUID scan logic; active code instead updates device name in source files.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gst1394probe.h`
- **Purpose**: Header placeholder for probe-related APIs.
- **Important symbols/config**:
  - Probe API declaration also disabled with `#if 0`.
- **Dependencies**: Minimal (`gst/gst.h`).
- **Integration role**: Included by source files but functionally inert.
- **Risks**: Signals transitional/legacy architecture; may confuse readers expecting active probing interface.
- **Study notes**: Treat as compatibility scaffold, not active feature surface.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gstdv1394src.c`
- **Purpose**: `dv1394src` element implementation; captures DV stream over FireWire and outputs `video/x-dv`.
- **Important symbols/config**:
  - Element type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE`.
  - Properties: `port`, `channel`, `consecutive`, `skip`, `drop-incomplete`, `use-avc`, `guid`, `device-name`.
  - Signal: `"frame-dropped"`.
  - Dual receive paths:
    - `HAVE_LIBIEC61883`: `gst_dv1394src_iec61883_receive()` gets full DV frame callback.
    - Else: `gst_dv1394src_iso_receive()` reconstructs frame from DIF sections manually.
  - Live source behavior: `gst_base_src_set_live(TRUE)`, time format, timestamps enabled.
  - Clock integration: provides `Gst1394Clock`; posts `clock-lost`/`clock-provide` on state changes.
  - Bus reset handler posts `"ieee1394-bus-reset"` element message with `nodecount` and `current-device-change`.
  - URI handler supports `dv://<port>`.
- **Dependencies**:
  - Core: GStreamer base/push src APIs.
  - System: sockets/poll/fcntl/unistd.
  - FireWire stack: `libraw1394`, `libavc1394`, `rom1394`, optional `libiec61883`.
- **Integration role**: Primary DV ingest source for pipelines using FireWire camcorders/decks.
- **Risks**:
  - Complex lifecycle across callbacks, poll loop, and unlock socket signaling; race/leak risk if stop/start paths diverge.
  - Hardware/permission errors are common (EACCES/ENOENT paths).
  - Legacy code paths use old buffer/caps idioms in non-iec61883 branch.
  - Frame drop/skip logic can affect continuity and latency assumptions.
- **Study notes**:
  - `gst_dv1394src_start()` is the control center (device discovery, handle setup, AV/C transport control, capture start).
  - Compare bus reset and device GUID handling with HDV counterpart for shared behavior patterns.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gstdv1394src.h`
- **Purpose**: Struct/type declaration for `GstDV1394Src`.
- **Important symbols/config**:
  - `G_DECLARE_FINAL_TYPE(..., GstPushSrc)`.
  - State fields for capture policy (`consecutive`, `skip`, `drop_incomplete`), bus/device (`port`, `channel`, `guid`, `avc_node`), runtime buffers (`buf`, `frame`, sizes/counters), control socket pair, URI/device name, connection state.
  - `provided_clock` field links to `Gst1394Clock`.
- **Dependencies**: GStreamer pushsrc/base types, `gst1394clock.h`, raw1394, optional iec61883.
- **Integration role**: Shared ABI between implementation and registration code.
- **Risks**: Large mutable struct increases coupling and makes thread-safety auditing harder.
- **Study notes**: Field layout mirrors start/create/receive/stop flow in `.c`, helpful for tracing state transitions.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gsthdv1394src.c`
- **Purpose**: `hdv1394src` element; captures MPEG-TS (HDV) from FireWire and outputs `video/mpegts`.
- **Important symbols/config**:
  - Properties: `port`, `channel`, `use-avc`, `guid`, `device-name`.
  - Uses `libiec61883` MPEG2 receive callbacks (`gst_hdv1394src_iec61883_receive`).
  - Allocates per-create buffer (`2048 * 188`) and appends incoming TS packets.
  - Bus reset messaging mirrors DV element (`"ieee1394-bus-reset"`).
  - Start path includes CMP connect (`iec61883_cmp_connect`) to negotiate channel.
  - URI handler supports `hdv://<port>`.
- **Dependencies**:
  - GStreamer base/push source APIs.
  - FireWire libs: raw1394, avc1394, rom1394, iec61883 (required here).
  - POSIX socket/poll/fcntl APIs.
- **Integration role**: HDV ingest source complementing `dv1394src`; same plugin family, similar operational model.
- **Risks**:
  - Manual buffer accumulation per `create()` can fail on overflow (`outoffset > 2048*188-len`) and returns `-1` in callback path.
  - URI updates in AVC discovery use `"dv://%d"` string (likely copy/paste bug; should be `hdv://`), causing inconsistent URI identity.
  - Stop/start robustness depends on proper cleanup of iec61883/raw1394 handles.
- **Study notes**:
  - Structurally parallel to DV source; good candidate for refactor/shared helper extraction.
  - Channel negotiation via CMP is HDV-specific behavior to focus on.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/gsthdv1394src.h`
- **Purpose**: Struct/type declaration for `GstHDV1394Src`.
- **Important symbols/config**:
  - `G_DECLARE_FINAL_TYPE(..., GstPushSrc)`.
  - Fields for bus/device selection, receive buffer (`outdata`, `outoffset`), counters, control sockets, URI/device name, connection state, `iec61883_mpeg2_t`.
- **Dependencies**: GStreamer, raw1394, optional compile guard for iec61883 include (but `.c` assumes it).
- **Integration role**: Data model backing HDV source runtime.
- **Risks**: Shared mutable state (`outdata/outoffset/frame_sequence`) touched across callback + create loop requires careful ordering.
- **Study notes**: Minimal API surface; behavior primarily driven by `.c` callbacks and start/create logic.

---

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/raw1394/meson.build`
- **Purpose**: Build definition for the `gst1394` plugin and documentation source mapping.
- **Important symbols/config**:
  - Dependencies gated by option `dv1394`: `libraw1394 >=2.0.0`, `libavc1394 >=0.5.4`, `libiec61883 >=1.0.0`.
  - `gst1394_sources` and `gst1394_headers` enumerate plugin files.
  - `plugin_sources += {'1394': ...}` contributes to plugin docs/introspection tooling.
  - `have_1394` requires deps plus functions `avc1394_send_command` and `rom1394_free_directory`.
  - If enabled, builds `library('gst1394', ...)` with `-DHAVE_LIBIEC61883`.
- **Dependencies**: Meson, compiler feature checks, GStreamer deps (`gstvideo_dep`, `gstbase_dep`), 1394 userspace libs.
- **Integration role**: Single feature gate controlling whether raw1394 plugin is built/installed.
- **Risks**:
  - Build enforces iec61883 presence for plugin; non-iec61883 runtime code paths in C may be effectively dead in this build config.
  - Function checks tie buildability to specific lib symbol availability; distro variations may disable plugin unexpectedly.
- **Study notes**: This file defines actual feature matrix; read alongside `#ifdef HAVE_LIBIEC61883` branches to understand reachable code.

