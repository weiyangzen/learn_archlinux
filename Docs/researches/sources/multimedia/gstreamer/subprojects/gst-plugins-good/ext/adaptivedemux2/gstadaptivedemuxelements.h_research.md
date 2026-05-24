# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemuxelements.h

Source group: `group-024931-f0b9f87a8828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux.c`
- **Purpose:** Core `GstAdaptiveDemux2` abstract bin implementation: ingests manifest on sink pad, manages adaptive stream/track lifecycle, downloading, output scheduling, seeking, buffering, and period transitions.
- **Important symbols/config:** `OutputSlot`; pad templates (`audio_%02u`, `video_%02u`, `subtitle_%02u`); properties (bitrate limits, buffering watermarks, retries/backoff, current bandwidth/levels); task control (`scheduler_task`, `output_task`); manifest update callbacks; `GST_ADAPTIVE_DEMUX_FLOW_*` handling.
- **Dependencies:** `gstadaptivedemux.h` + private header; `downloadhelper`; stream/period/track helpers; `GstAdapter`, `GstTask`, `GstFlowCombiner`; custom loop/clock/event-store utilities.
- **Integration role:** Base engine used by HLS/DASH/MSS subclasses via vfuncs (`process_manifest`, `seek`, `update_manifest_data`, `get_live_seek_range`, `advance_period`, etc.). Exposes stream collections and selectable streams to streams-aware bins.
- **Risks:** Very high concurrency complexity (manifest/scheduler/tracks/segment locks + task join paths); many lock drop/reacquire windows; subtle correctness around period migration, pending track replacement, and seek/snap-seek behavior; retry backoff uses `(1 << retry)` which can overflow for large retry counts.
- **Study notes:** Read with a state-machine lens: `change_state` -> manifest ingestion (`sink_chain`/`EOS`) -> `prepare_streams` -> `start_tasks` -> `output_loop`; then separately trace seek path and stream-selection path.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemux.h`
- **Purpose:** Public/semi-public API contract and core data structures for adaptivedemux2 base class, period/track internals, and subclass vfunc interface.
- **Important symbols/config:** `GstAdaptiveDemux`, `GstAdaptiveDemuxClass`, `GstAdaptiveDemuxTrack`, `GstAdaptiveDemuxPeriod`; flow codes (`RESTART_FRAGMENT`, `LOST_SYNC`, `BUSY`); stats message name; utility APIs (`gst_adaptive_demux2_add_stream`, manual manifest update, retry helpers, play rate).
- **Dependencies:** GStreamer core/base/app; download helper/request APIs; adaptivedemux stream/types/utils headers.
- **Integration role:** Defines the ABI boundary subclasses (dash/hls/mss demux2) must implement and the shared track/period model they operate on.
- **Risks:** Struct fields are extensive and mutable across threads; callers must honor lock expectations from implementation; some APIs are effectively internal despite header visibility.
- **Study notes:** Map each class vfunc to where it is invoked in `gstadaptivedemux.c` to understand subclass responsibilities.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemuxelement.c`
- **Purpose:** Shared plugin-level base initialization for adaptivedemux2 elements.
- **Important symbols/config:** `adaptivedemux2_base_element_init`; debug category init; optional runtime libsoup loading when not linked (`LINK_SOUP` guard).
- **Dependencies:** `gstadaptivedemuxelements.h`, soup loader (`../soup/gstsouploader.h`).
- **Integration role:** Centralizes one-time debug/soup setup used by concrete element registrations.
- **Risks:** If dynamic libsoup load fails, element init path returns `FALSE`, disabling plugin functionality.
- **Study notes:** Useful for diagnosing plugin-load failures in environments with missing soup runtime deps.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemuxelements.h`
- **Purpose:** Small registration/init header for plugin elements.
- **Important symbols/config:** `adaptivedemux2_base_element_init`; `GST_ELEMENT_REGISTER_DECLARE` for `mssdemux2`, `hlsdemux2`, `dashdemux2`.
- **Dependencies:** GStreamer core headers and optional `config.h`.
- **Integration role:** Shared declaration point consumed by `plugin.c` and element sources.
- **Risks:** Low; mostly glue declarations.
- **Study notes:** Good entry to locate all demux2 element registration paths.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemuxutils.c`
- **Purpose:** Utility implementations for demux clock abstraction, scheduler/main-context loop abstraction, HTTP Date parsing, and sticky-event store.
- **Important symbols/config:** `GstAdaptiveDemuxClock` (`clock_offset` UTC correction); `GstAdaptiveDemuxLoop` (`start/stop/call/call_delayed/pause_and_lock`); `gst_adaptive_demux_util_parse_http_head_date`; `GstEventStore` functions.
- **Dependencies:** GLib threading/mainloop; GStreamer clock/events/pbutils.
- **Integration role:** Provides thread orchestration and event bookkeeping primitives used heavily by core demux and streams.
- **Risks:** Loop pause/unpause and context locking are deadlock-sensitive; event-store ordering assumptions can produce warnings on sticky misordering; HTTP date parser only handles specific RFC5322 variants/timezone forms.
- **Study notes:** Understand `gst_adaptive_demux_loop_pause_and_lock` + `unlock_and_unpause` before modifying scheduler call sites.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstadaptivedemuxutils.h`
- **Purpose:** Declarations for utility primitives from `gstadaptivedemuxutils.c`.
- **Important symbols/config:** Opaque `GstAdaptiveDemuxClock`/`GstAdaptiveDemuxLoop`; loop scheduling APIs; HTTP date parser; `GstEventStore` struct + helpers.
- **Dependencies:** GStreamer core.
- **Integration role:** Shared utility API surface for core demux and related modules.
- **Risks:** Exposes low-level synchronization helpers; misuse can break scheduler-thread invariants.
- **Study notes:** Keep this header/API in sync with lock/thread expectations documented in `gstadaptivedemux.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstisoff.c`
- **Purpose:** ISO BMFF parsing helpers for fragmented MP4 metadata (`moof`, `traf`, `trun`, `tfhd`, `tfdt`, `moov`, `trak`, `sidx`) including MSS-specific UUID boxes (`tfrf`, `tfxd`).
- **Important symbols/config:** `gst_isoff_parse_box_header`; box parsers/free functions; incremental `GstSidxParser` state machine (`INIT/HEADER/DATA/FINISHED`).
- **Dependencies:** `gst/base/gstbytereader.h`, GLib arrays/memory, `gstisoff.h`.
- **Integration role:** Shared parser backend for adaptive protocols needing fragment timing/offset metadata (notably DASH/MSS paths).
- **Risks:** Strict parse expectations (version/flags/required boxes) return failure quickly; partial-buffer handling in parser must be respected by callers; malformed box sizes can abort parse.
- **Study notes:** For debugging timeline issues, inspect `tfdt`, `trun` sample fields, and `sidx` cumulative PTS/offset computation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/gstisoff.h`
- **Purpose:** Public/internal header for ISOFF parser types, constants, and APIs.
- **Important symbols/config:** FOURCC constants; sample flag bit macros; box structs (`GstMoofBox`, `GstTrafBox`, `GstMoovBox`, `GstSidxBox`); parser result/status enums; exported parse/free APIs.
- **Dependencies:** GStreamer core/base.
- **Integration role:** Defines parser data model consumed by demux/protocol code.
- **Risks:** Callers must free parsed box allocations correctly (`*_free`, parser clear) to avoid leaks.
- **Study notes:** Use alongside `gstisoff.c` to map binary box fields to runtime structures.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/meson.build`
- **Purpose:** Build definition for adaptivedemux2 plugin (sources, headers, deps, static/shared behavior, pkg-config, docs list, test dependency exposure).
- **Important symbols/config:** `adaptive_sources`, `adaptive_headers`; optional feature gate `adaptivedemux2`; dependency checks for libsoup and libxml2; `-DGST_ISOFF_API=G_GNUC_INTERNAL`; platform split (Windows vs others).
- **Dependencies:** GStreamer deps (`gst`, `gstbase`, `gstapp`, `gstpbutils`, etc.), `libxml-2.0`, libsoup (linked or dlopen modes), `libm`, optional `libdl`.
- **Integration role:** Controls whether plugin builds, how soup is linked/loaded, and which artifact enters plugin discovery/docs.
- **Risks:** Misconfigured soup/libxml2 options silently disable build via `subdir_done()` messages; static/shared dependency differences can affect runtime behavior.
- **Study notes:** Key file for packaging/debugging “plugin missing” or linkage inconsistencies across targets.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/adaptivedemux2/plugin.c`
- **Purpose:** GStreamer plugin entrypoint registering concrete demux2 elements.
- **Important symbols/config:** `plugin_init`; `GST_ELEMENT_REGISTER(hlsdemux2/dashdemux2/mssdemux2)`; `GST_PLUGIN_DEFINE`.
- **Dependencies:** `gstadaptivedemuxelements.h`.
- **Integration role:** Final plugin registration glue that exposes adaptivedemux2 elements to GStreamer.
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` with `ret` initialized `TRUE` means failures are effectively masked (bitwise-OR with `TRUE` stays true); likely intended `&=` behavior.
- **Study notes:** If an element fails to register but plugin still loads, this logic is a prime suspect.

