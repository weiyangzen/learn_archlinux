# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasrcdemux.cpp

Source group: `group-024518-778123b793da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasrc.cpp`
- **Purpose:** Implements `ajasrc`, a live `GstPushSrc` that captures AJA video/audio/ANC data, timestamps it, and emits video buffers with attached audio/meta.
- **Important symbols/configuration:**  
  - Property set is extensive (`device-identifier`, `channel`, `video-format`, `audio-system`, `input-source`, `sdi-input-mode`, `timecode-index`, `closed-caption-capture-mode`, `attach-ancillary-meta`, queue/buffer tuning).  
  - `QueueItem` union drives cross-thread handoff (`FRAME`, `SIGNAL_CHANGE`, `ERROR`, `FRAMES_DROPPED`).  
  - State flow: `open/close`, `start/stop`, `create`, `capture_thread_func`, `gst_aja_src_configure`.  
  - Uses custom clock provisioning and observation-based clock calibration for smoother PTS.
- **Dependencies:** GStreamer base/video/audio APIs; AJA NTV2 + ANC APIs (`ajantv2`, `ajaanc`); internal helpers from `gstajacommon.*`.
- **Integration role:** Core ingest element of this plugin; intended upstream of `ajasrcdemux` (or custom consumers) and downstream negotiates dynamic caps with `audio-channels` sideband.
- **Risks / notable edge cases:**  
  - Complex global device routing changes (quad/non-quad, mux routing) can interfere with other channels/users on same card.  
  - Multi-threaded queue + condition signaling is delicate; flush/shutdown/play transitions can be race-prone.  
  - Several suspicious code patterns worth audit: duplicated condition `had_quad_enabled || had_quad_enabled` (likely typo), and a no-frame path that emits `SIGNAL_CHANGE` with `have_signal=TRUE` then flips local `have_signal=false` (inconsistent semantics).  
  - Heavy mode- and hardware-specific branching; regressions likely when adding new formats/boards.
- **Study notes:** Trace in this order: `change_state` → capture thread startup → `gst_aja_src_configure` (routing/mode/audio/reference/buffer pools) → `capture_thread_func` transfer loop → `gst_aja_src_create` metadata/caps handling (timecode, CC, AFD/bar, ancillary meta).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasrc.h`
- **Purpose:** Declares `GstAjaSrc` object layout and type macros.
- **Important symbols/configuration:**  
  - `GstAjaSrc` fields show concurrency model (`queue_lock`, `queue`, flags), hardware handles, pools, clock, all runtime properties, and configured/current video info.  
  - Capturing thread handle `AJAThread *capture_thread`.
- **Dependencies:** GStreamer core/base/video; shared AJA wrapper types from `gstajacommon.h`.
- **Integration role:** ABI-facing contract for `gstajasrc.cpp` and plugin registration/type system.
- **Risks:** Macro typo risk in `GST_IS_AJA_SRC_CLASS(obj)` body referencing `klass` instead of `obj`.
- **Study notes:** Use header as quick map of mutable state ownership and which fields are queue-lock protected.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasrcdemux.cpp`
- **Purpose:** Implements `ajasrcdemux`, splitting `ajasrc`’s combined video buffer + `GstAjaAudioMeta` into separate always-present `video` and `audio` src pads.
- **Important symbols/configuration:**  
  - Pads: sink `video/x-raw`, src pads `video/x-raw` and `audio/x-raw`.  
  - `sink_chain`: extracts/removes `GstAjaAudioMeta`, pushes audio buffer; if absent sends GAP on audio pad; pushes video buffer separately.  
  - `sink_event(CAPS)`: derives audio caps (`S32LE`, `48kHz`, channels from `audio-channels` field) and strips `audio-channels` from video caps.  
  - Pad query handlers synthesize caps from current caps, peer caps, or template.
- **Dependencies:** GStreamer core/audio APIs; custom `GstAjaAudioMeta` from `gstajacommon`.
- **Integration role:** Canonical splitter after `ajasrc` so downstream can process audio/video independently.
- **Risks:** Hardcoded audio format/rate assumptions (`S32LE`, 48k) could mismatch future source behavior if capture format support expands.
- **Study notes:** Verify flow-combination rules in `sink_chain` when one branch is unlinked/flushes/errors.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/gstajasrcdemux.h`
- **Purpose:** Declares `GstAjaSrcDemux` type and struct with sink/video/audio pads.
- **Important symbols/configuration:** Type macros + minimal element state (`GstPad *sink`, `*video_src`, `*audio_src`).
- **Dependencies:** GStreamer core/base/video; `gstajacommon.h`.
- **Integration role:** Public declaration for demux element implementation/registration.
- **Risks:** Same class-macro typo pattern as src header (`GST_IS_AJA_SRC_DEMUX_CLASS(obj)` uses `klass` token).
- **Study notes:** This element is intentionally stateless apart from pads; behavior is primarily in chain/event/query functions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/meson.build`
- **Purpose:** Build wiring for `gstaja` plugin and dependency resolution for AJA SDK.
- **Important symbols/configuration:**  
  - Feature option gate: `-Daja=` plus Linux-only requirement.  
  - AJA compile defines (`AJALinux`, `AJASTATIC`, `NTV2_USE_CPLUSPLUS11`, etc.).  
  - Optional explicit paths: `aja-include-dir`, `aja-lib-dir`.  
  - Discovery strategy: system headers/libs first, then fallback `dependency('libajantv2')` subproject.  
  - Plugin outputs include source/header list for docs and build `library('gstaja', ...)`.
- **Dependencies:** threads, optional `rt` and `dl`, GStreamer deps, AJA SDK (`ajantv2` or subproject).
- **Integration role:** Controls whether AJA support is compiled and how linked in gst-plugins-bad build graph.
- **Risks:** Path/autodetect complexity may fail in cross builds unless options are explicitly set; compile flags may diverge from distro-packaged SDK builds.
- **Study notes:** When build fails, inspect header check (`ntv2card.h`) and whether fallback subproject is available.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/aja/plugin.cpp`
- **Purpose:** Plugin entrypoint registering AJA elements and device provider with GStreamer.
- **Important symbols/configuration:**  
  - `plugin_init()` calls `AJADebug::Open()` and `gst_aja_common_init()`.  
  - Registers `ajasrc`, `ajasrcdemux`, `ajasink`, `ajasinkcombiner`, and `ajadeviceprovider`.  
  - `GST_PLUGIN_DEFINE` metadata declares plugin identity/version/license.
- **Dependencies:** GStreamer plugin API, AJA debug subsystem, all local element headers.
- **Integration role:** Top-level glue that makes all AJA components discoverable by GStreamer runtime.
- **Risks:** Minimal logic; main risk is registration drift if type names/headers change.
- **Study notes:** Good first file to confirm runtime plugin load path and what components are expected in pipelines.

