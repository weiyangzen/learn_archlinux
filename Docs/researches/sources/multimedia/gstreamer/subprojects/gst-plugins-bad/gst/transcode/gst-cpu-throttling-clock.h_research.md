# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gst-cpu-throttling-clock.h

Source group: `group-024502-47b253fd8241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gst-cpu-throttling-clock.c`
- **Purpose:** Implements `GstCpuThrottlingClock`, a custom `GstClock` that injects wait time to keep process CPU usage near a target percentage.
- **Key symbols/config:** `GstCpuThrottlingClockPrivate`, property `cpu-usage` (`0..100`, `0` coerced to `100`), `_wait()`, `_get_internal_time()`, periodic callback `gst_transcoder_adjust_wait_time()`.
- **Dependencies:** Built only with `HAVE_GETRUSAGE`; uses `getrusage(RUSAGE_SELF)`, `gst_poll_new_timer()`, `gst_system_clock_obtain()`, async `GstClockID`.
- **Integration role:** Used as pipeline clock (from `uritranscodebin`) so transcoding speed can be CPU-throttled without changing pipeline graph.
- **Risks:** `CLAMP` call appears argument-swapped (`CLAMP(0, value, GST_SECOND)`), likely producing incorrect wait-time behavior; mixed float/integer arithmetic on `GstClockTime`; only user CPU time (`ru_utime`) is considered.
- **Study notes:** Lifecycle is careful (`GWeakRef` in async callback, unschedule/unref in `dispose`), good spot for targeted unit/behavior tests around throttle dynamics.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gst-cpu-throttling-clock.h`
- **Purpose:** Public type/API declaration for `GstCpuThrottlingClock`.
- **Key symbols/config:** GObject type macros, opaque private struct pointer, constructor `gst_cpu_throttling_clock_new(guint cpu_usage)`.
- **Dependencies:** `glib-object.h`, `gst/gst.h`.
- **Integration role:** Included by `gsturitranscodebin.c` (guarded by `HAVE_GETRUSAGE`) to create and control CPU throttling clock.
- **Risks:** Legacy-style type macros; no API docs beyond boilerplate, so behavior expectations rely on `.c` implementation.
- **Study notes:** Small, stable header; main semantics come from property handling in implementation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsttranscodebin.c`
- **Purpose:** Implements `transcodebin` (`GstBin`) that wires `decodebin3` -> optional per-stream filters/converters -> `encodebin2`, with dynamic stream/pad handling.
- **Key symbols/config:** Pad templates (`sink`, `sink_%u`, `src_%u`), properties `profile`, `avoid-reencoding`, `video-filter`, `audio-filter`; `TranscodingStream` map; callbacks `decodebin_pad_added_cb`, `select_stream_cb`, `encodebin_pad_added_cb`.
- **Dependencies:** Core GStreamer + pbutils; runtime elements `decodebin3`, `encodebin2`, `audioconvert`/`videoconvert`/`identity`; missing-plugin reporting helpers.
- **Integration role:** Core transcoding engine reused by `uritranscodebin`; supports multi-input request pads and exposes encoded outputs as ghost `src_%u` pads.
- **Risks:** Filter reuse across multiple same-kind streams is explicitly unhandled (`FIXME`); sticky stream-start event from `gst_pad_get_sticky_event()` is not unreffed in shown path (leak risk); lock/unlock choreography in `_setup_avoid_reencoding()` is subtle and easy to regress.
- **Study notes:** Most important behavior centers on stream-ID mapping and caps-based encodebin pad selection; good candidate for stream-selection and multi-stream regression tests.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsttranscodeelement.c`
- **Purpose:** One-time plugin-side init helper for transcode elements.
- **Key symbols/config:** `transcodebin_element_init()`, `g_once_init_enter/leave`, `gst_pb_utils_init()`, debug category init.
- **Dependencies:** pbutils.
- **Integration role:** Called from element registration macros (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`) to guarantee shared init.
- **Risks:** Minimal; mostly idempotent bootstrap code.
- **Study notes:** Centralizes common init so both `transcodebin` and `uritranscodebin` avoid duplicated startup logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsttranscodeelements.h`
- **Purpose:** Shared declarations for transcode plugin element registration/init.
- **Key symbols/config:** `transcodebin_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(transcodebin)`, `GST_ELEMENT_REGISTER_DECLARE(uritranscodebin)`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Included by plugin and element implementation files to connect registration flow.
- **Risks:** None notable; thin declaration header.
- **Study notes:** Acts as glue between per-element code and plugin entrypoint.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsttranscodeplugin.c`
- **Purpose:** Plugin entrypoint and element registration for the `transcode` plugin.
- **Key symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** GStreamer plugin system and declarations from `gsttranscodeelements.h`.
- **Integration role:** Registers `transcodebin` and `uritranscodebin` into plugin namespace.
- **Risks:** Uses `res |= GST_ELEMENT_REGISTER(...)`; this can report success if one register succeeds and another fails (partial-init masking).
- **Study notes:** Small but critical for discoverability/loading; registration return semantics are worth validating.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsttranscoding.h`
- **Purpose:** Public type getter declarations for transcode bins.
- **Key symbols/config:** `gst_transcode_bin_get_type()`, `gst_uri_transcode_bin_get_type()`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared include for files needing these GTypes without full class headers.
- **Risks:** No visibility/versioning annotations shown; otherwise straightforward.
- **Study notes:** Pure API surface, no runtime logic.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/gsturitranscodebin.c`
- **Purpose:** Implements `uritranscodebin` (`GstPipeline`) that builds source/transcode/sink from URIs and exposes setup signals.
- **Key symbols/config:** Properties `profile`, `source-uri`, `dest-uri`, `avoid-reencoding`, `cpu-usage`, `video-filter`, `audio-filter`; signals `source-setup`, `element-setup`; constructors `make_source()`, `make_transcodebin()`, `make_dest()`.
- **Dependencies:** `transcodebin`, `urisourcebin`, URI handler infrastructure, pbutils; optional `gst-cpu-throttling-clock` under `HAVE_GETRUSAGE`.
- **Integration role:** High-level turnkey transcoding element: user sets URIs/profile, state change builds dynamic pipeline and links pads automatically.
- **Risks:** Class/is/get-class macros reference `GST_URI_TRANSCODE_BIN_TYPE` (not defined in shown code); `src_pad_removed_cb` is unimplemented (`FIXME`); destination URI error path has copy/paste inconsistencies (dest handling path references `source_uri` in one label).
- **Study notes:** Threading matters: setup signals may run in streaming threads; external handlers must be thread-safe.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/transcode/meson.build`
- **Purpose:** Build definition for `gsttranscode` plugin.
- **Key symbols/config:** `transcode_sources`, `transcode_headers`, option gate `get_option('transcode').disabled()`, library target `gsttranscode`.
- **Dependencies:** `gst_dep`, `gstpbutils_dep`, plugin install dir/config include dirs.
- **Integration role:** Compiles and installs plugin; also feeds source/header paths into `plugin_sources` metadata for docs/introspection tooling.
- **Risks:** CPU throttling source is always in list but internally compile-gated; behavior depends on `HAVE_GETRUSAGE` from config phase.
- **Study notes:** Good entry to trace feature toggle (`-Dtranscode=...`) and dependency wiring for this submodule.

