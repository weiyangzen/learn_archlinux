# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2locationhandler.c

Source group: `group-024490-af6ce2c1f92e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/TODO`
- **Purpose:** Backlog/design notes for RTMP2 plugin evolution.
- **Important items:** reconnect/resume for `rtmp2sink`, AMF refactor, connection/read-write layer refactor, common src/sink context object, URI property model cleanup, post-connect `onStatus` handling, new mux/demux model, multi-stream client element, server mode, protocol expansion (`rtmpe/rtmpt/rtmpte/rtmpts/rtmfp`), testing gaps.
- **Integration role:** Captures architectural pressure points not yet reflected in code.
- **Risks:** Current implementation likely has known behavior gaps (reconnect drops clients, timestamp wraparound complexity, compatibility tradeoffs with flvmux/demux assumptions).
- **Study notes:** Use this as roadmap for where current code is intentionally transitional.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2.c`
- **Purpose:** Plugin entrypoint; registers RTMP2 elements.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE`, `GST_ELEMENT_REGISTER(rtmp2src/rtmp2sink)`.
- **Dependencies:** `gstrtmp2elements.h`, GStreamer plugin macros.
- **Integration role:** Declares plugin metadata and exposes elements to GStreamer registry.
- **Risks:** Uses `ret |= ...`; partial registration could still return success if one registration succeeds.
- **Study notes:** Minimal bootstrap file; behavior lives in element sources.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2element.c`
- **Purpose:** One-time plugin API type exposure.
- **Important symbols/config:** `rtmp2_element_init()`, `g_once_init_enter/leave`, `gst_type_mark_as_plugin_api()` for `GST_TYPE_RTMP_SCHEME`, `GST_TYPE_RTMP_AUTHMOD`, `GST_TYPE_RTMP_STOP_COMMANDS`.
- **Dependencies:** `rtmp/rtmpclient.h` type definitions; GStreamer type API markers.
- **Integration role:** Makes RTMP enums/flags discoverable/stable at plugin API boundary.
- **Risks:** If not called from registration paths, API types would be less visible; currently invoked via element registration macro hook.
- **Study notes:** Pure type-registration plumbing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2elements.h`
- **Purpose:** Shared declarations for plugin-level element registration/init.
- **Important symbols/config:** `rtmp2_element_init()`, `GST_ELEMENT_REGISTER_DECLARE(rtmp2sink/src)`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Common header included by plugin entry and element files to unify registration contract.
- **Risks:** Low; mostly compile-time linkage glue.
- **Study notes:** Central include for RTMP2 element declarations.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2locationhandler.c`
- **Purpose:** Implements `GstRtmpLocationHandler` interface + `GstURIHandler` behavior (URI/property mapping).
- **Important symbols/config:**
  - Default RTMP connection fields (`scheme/host/app/stream/auth/timeout/tls/flash-version`).
  - Interface properties installed via `g_object_interface_install_property`.
  - `uri_handler_set_uri()` parses URI, validates scheme/host/path, maps to split properties, handles `userinfo`.
  - `gst_rtmp_location_handler_set_uri()` wrapper resets location to defaults on parse failure.
- **Dependencies:** `rtmp/rtmputils.h`, `rtmp/rtmpclient.h`, GLib URI/GObject APIs, GStreamer URI APIs.
- **Integration role:** Shared URI semantics used by both `rtmp2src` and `rtmp2sink`.
- **Risks:**
  - Requires `user:pass` pair if userinfo exists; username-only URIs rejected.
  - Manual path splitting (`last '/'`) may be sensitive to unusual stream/app path expectations.
  - On set-uri failure, fields are reset (potentially surprising runtime state change).
- **Study notes:** Core of property boilerplate noted in TODO; likely target for future simplification.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2locationhandler.h`
- **Purpose:** Public interface declaration for RTMP location/URI handling.
- **Important symbols/config:** `GST_TYPE_RTMP_LOCATION_HANDLER`, cast/check macros, `gst_rtmp_location_handler_implement_uri_handler()`, `gst_rtmp_location_handler_set_uri()`.
- **Dependencies:** `<gst/gst.h>`, `rtmp/rtmpclient.h`.
- **Integration role:** Allows src/sink classes to share standardized location properties and URI handler setup.
- **Risks:** Uses older GObject interface macro style; functional but legacy-looking.
- **Study notes:** Read with `.c` file to understand property ownership and URI flow.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2sink.c`
- **Purpose:** `rtmp2sink` element implementation (`GstBaseSink`) for publishing FLV-formatted content over RTMP.
- **Important symbols/config:**
  - Properties: URI/location set, auth/TLS/flash, `async-connect`, `peak-kbps`, `chunk-size`, `stop-commands`, `extra-connect-args`, `stats`.
  - Threading/state: `GstTask` + dedicated `GMainLoop/GMainContext`, guarded by `lock/cond`, cancellable connect lifecycle.
  - Data path: `buffer_to_message()` converts FLV tag -> RTMP message; handles FLV header drop and timestamp wraparound correction.
  - Backpressure: waits when RTMP queued message count `> 3`.
  - EOS behavior: optional stop-publish commands before shutdown.
- **Dependencies:** GStreamer base sink/task APIs, `gio` networking, internal RTMP stack (`rtmpclient`, `rtmpmessage`, AMF/utils).
- **Integration role:** Producer endpoint in plugin; expects `video/x-flv` input (typically from `flvmux`).
- **Risks:**
  - Strong coupling to FLV framing (“only works behind flvmux” comment).
  - Connection model is single-stream; TODO confirms reconnect/resume limitations.
  - Potential lock-order complexity (`self->lock` + `GST_OBJECT_LOCK`) requires strict discipline.
  - Pacing socket option depends on `SO_MAX_PACING_RATE` availability.
- **Study notes:** Good file for async/control-flow study: connect task, publish handshake, queue-driven wakeups, error propagation.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2sink.h`
- **Purpose:** Minimal public type declaration for sink element.
- **Important symbols/config:** `GST_TYPE_RTMP2_SINK`, `gst_rtmp2_sink_get_type()`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Exposes sink GType for registration and external references.
- **Risks:** None beyond standard header guard/type declaration.
- **Study notes:** No behavioral content; use with `.c`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2src.c`
- **Purpose:** `rtmp2src` element implementation (`GstPushSrc`) for pulling RTMP messages and emitting FLV stream bytes.
- **Important symbols/config:**
  - Properties: shared location/auth/TLS + `async-connect`, `idle-timeout`, `no-eof-is-error`, `extra-connect-args`, `stats`.
  - Threading/state similar to sink: task-owned main loop, condvar handoff of one buffered RTMP message.
  - Data path: input handler stores accepted RTMP message; `create()` wraps it into FLV tag header/footer and prepends FLV file header once.
  - Message filtering: accepts video/audio/AMF0 for matching stream; minimum payload size checks.
  - EOS/error behavior: stream-control callback stops on `STREAM_EOF`; `no-eof-is-error` changes closure semantics.
- **Dependencies:** GStreamer pushsrc/base APIs, internal RTMP client/message/meta stack, GLib main-loop/task primitives.
- **Integration role:** Consumer endpoint; outputs `video/x-flv` compatible with downstream demux/decoder.
- **Risks:**
  - `control_callback()` checks `stream_id == 1` (literal) rather than `self->stream_id`; may mis-handle non-1 stream IDs.
  - Single-message buffer model may limit throughput or increase latency under bursty input.
  - Timeout handling relies on per-create source attach/destroy and careful lock timing workaround for GLib issue.
- **Study notes:** Mirrors sink architecture; compare both for shared patterns that TODO suggests extracting.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/gstrtmp2src.h`
- **Purpose:** Minimal public type declaration for source element.
- **Important symbols/config:** `GST_TYPE_RTMP2_SRC`, `gst_rtmp2_src_get_type()`.
- **Dependencies:** `<gst/gst.h>`.
- **Integration role:** Exposes src GType for registration and external references.
- **Risks:** None material.
- **Study notes:** Header-only type exposure.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/rtmp2/meson.build`
- **Purpose:** Build definition for RTMP2 plugin library.
- **Important symbols/config:**
  - `rtmp2_sources` includes element files plus internal RTMP protocol stack (`amf`, chunkstream, client, connection, handshake, message, utils).
  - `rtmp2_headers` and `plugin_sources` doc mapping.
  - Feature gate: `if get_option('rtmp2').disabled() subdir_done()`.
  - Library target `gstrtmp2` with deps: `gstbase_dep`, `gio_dep`, `libm`; installed to plugin dir.
- **Dependencies:** Meson options/infrastructure + GStreamer build vars (`gst_plugins_bad_args`, `plugins_install_dir`, include dirs).
- **Integration role:** Compiles and installs runtime plugin module loaded by GStreamer.
- **Risks:** Build visibility depends on `rtmp2` option and proper dep resolution; no tests wired here.
- **Study notes:** Confirms plugin is self-contained with internal RTMP implementation, not just thin wrapper over external librtmp.

