# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpelements.h

Source group: `group-024313-8783b39fcadf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/README](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/README)
- **Purpose:** Build/use note for `rtmpsrc`/`rtmpsink` legacy plugin pair.
- **Important config:** Requires external `librtmp`; explicitly requires building it with `-fPIC` (`make XCFLAGS="-fPIC"`).
- **Dependencies:** `librtmp` from RTMPDump project.
- **Integration role:** Operational prerequisite for successful plugin linking/loading.
- **Risks:** Missing `-fPIC` can break shared-library linkage for the GStreamer plugin.
- **Study notes:** This is legacy guidance; codebase also marks these elements deprecated in favor of `rtmp2*`.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmp.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmp.c)
- **Purpose:** Plugin entrypoint and registration for `rtmpsrc` and `rtmpsink`.
- **Important symbols/config:** `plugin_init`, `GST_ELEMENT_REGISTER(rtmpsrc/rtmpsink)`, `GST_PLUGIN_DEFINE(...)`, `gst_plugin_add_status_warning(...)`.
- **Dependencies:** GStreamer plugin API; declarations from `gstrtmpelements.h`.
- **Integration role:** Bridges element implementations into one loadable `rtmp` plugin.
- **Risks:** Uses `ret |= ...`; if first registration succeeds and second fails, return can still be `TRUE` (partial registration not surfaced cleanly).
- **Study notes:** Explicit runtime deprecation warning pushes users toward `rtmp2`.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpelement.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpelement.c)
- **Purpose:** Shared RTMP-element initialization and librtmp log forwarding into GStreamer debug system.
- **Important symbols/config:** `gst_rtmp_log_callback`, `_set_debug_level`, `rtmp_element_init`, `g_once_init_enter/leave`.
- **Dependencies:** `librtmp` logging API (`RTMP_LogSetCallback`, `RTMP_LogSetLevel`) and GStreamer debug categories.
- **Integration role:** Ensures both src/sink use one-time debug/log setup.
- **Risks:** Debug-level mapping is coarse; nonstandard levels map to trace/all, potentially noisy logs.
- **Study notes:** Logic is compiled out with `GST_DISABLE_GST_DEBUG`, so behavior differs between debug/non-debug builds.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpelements.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpelements.h)
- **Purpose:** Shared declarations for plugin-wide init and element registration declarations.
- **Important symbols/config:** `rtmp_element_init`, `GST_ELEMENT_REGISTER_DECLARE(rtmpsink/rtmpsrc)`.
- **Dependencies:** Core GStreamer headers.
- **Integration role:** Common header consumed by entrypoint and element units.
- **Risks:** Include guard is `__GST_RSVG_H__` (likely copy/paste typo), which is misleading and could conflict conceptually.
- **Study notes:** Lightweight but central for cross-file symbol visibility.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsink.c)
- **Purpose:** `GstBaseSink` implementation sending FLV payloads to RTMP endpoints.
- **Important symbols/config:** `location` property, sink pad caps `video/x-flv`, URI handler interface, lifecycle (`start/stop/render/set_caps/event`), first-buffer header prepend logic.
- **Dependencies:** GStreamer base sink + URI APIs, `librtmp` (`RTMP_*`), optional WinSock init/cleanup on Windows.
- **Integration role:** Network egress endpoint for RTMP publishing pipelines (`... ! flvmux ! rtmpsink`).
- **Risks:**  
  - `write_failed` path unmaps buffer even when map may not be active (e.g., early `have_write_error`), risking invalid unmap.  
  - `set_caps` logs header size even after unexpected `streamheader` type, where `header` may be `NULL`.  
  - URI getter notes non-thread-safe access.
- **Study notes:** Deprecated at runtime (`rtmp2sink` preferred); supports multiple RTMP-family URI schemes via URI handler.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsink.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsink.h)
- **Purpose:** Type and instance layout for `GstRTMPSink`.
- **Important symbols/config:** GObject type macros, fields: `uri`, `RTMP *rtmp`, `rtmp_uri`, `header`, `first`, `have_write_error`.
- **Dependencies:** `gstbasesink` and `librtmp` headers (`rtmp.h`, `log.h`, `amf.h`).
- **Integration role:** Defines state used by sink lifecycle/data-path functions.
- **Risks:** Internal mutable state (`uri`, error flag, header buffer) has limited synchronization expectations.
- **Study notes:** Header mirrors C file behavior closely; useful map for troubleshooting connection/write state.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsrc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsrc.c)
- **Purpose:** `GstPushSrc` implementation reading bytes from RTMP streams, with limited seek/query support.
- **Important symbols/config:** `location` and `timeout` properties, URI handler, `create()` read loop, `query()` handlers (URI/position/duration/scheduling), seek hooks (`prepare_seek_segment`, `do_seek`), reconnect logic.
- **Dependencies:** GStreamer base/push source APIs, `librtmp`, optional WinSock.
- **Integration role:** Network ingress source for RTMP-based pipelines.
- **Risks:**  
  - `cur_offset` increments by requested block size, not actual `bsize`, causing offset drift on short reads.  
  - URI parse failure path frees `playpath.av_val` despite uncertain ownership/initialization (already marked FIXME).  
  - URI get/set is noted non-thread-safe.
- **Study notes:** Deprecation warning directs to `rtmp2src`; seekability derives from `RTMP_LF_LIVE` flag and can downgrade permanently after seek failure.

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsrc.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/gstrtmpsrc.h)
- **Purpose:** Type/struct declaration for `GstRTMPSrc`.
- **Important symbols/config:** Type macros; fields include `uri`, `timeout`, `cur_offset`, `last_timestamp`, `seekable`, `discont`, plus legacy placeholders `swf_url`/`page_url`.
- **Dependencies:** `gstbasesrc`, `gstpushsrc`, `librtmp`.
- **Integration role:** Shared contract for src instance state across lifecycle/read/seek/query functions.
- **Risks:** Some fields (`swf_url`, `page_url`) appear unused in provided code, suggesting stale API surface.
- **Study notes:** Good quick reference for mutable runtime state transitions (connect/read/seek/disconnect).

### FILE: [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/rtmp/meson.build)
- **Purpose:** Build-system definition for compiling/installing the `gstrtmp` plugin.
- **Important symbols/config:** `rtmp_sources`, `rtmp_headers`, `plugin_sources` doc mapping, `dependency('librtmp', required: get_option('rtmp'))`, conditional `library('gstrtmp', ...)`.
- **Dependencies:** `librtmp`, `gstbase_dep`, platform `winsock2`, include dirs `configinc/libsinc`.
- **Integration role:** Enables optional plugin build tied to Meson option `rtmp`; installs into GStreamer plugin directory.
- **Risks:** If `rtmp` option is required and dependency missing, configuration/build behavior depends on project-wide option policy; plugin silently absent when optional and not found.
- **Study notes:** Confirms this module is cleanly optional and externally dependency-gated.

