# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouphttpclientsink.c

Source group: `group-024956-c4af9166dbcd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsoup.c`
- **Purpose:** Plugin entrypoint for the `soup` GStreamer plugin.
- **Important symbols/config:** `plugin_init()`, `GST_PLUGIN_DEFINE(...)`, `GST_ELEMENT_REGISTER(souphttpsrc, ...)`, `GST_ELEMENT_REGISTER(souphttpclientsink, ...)`.
- **Dependencies:** GLib i18n, element registration declarations from `gstsoupelements.h`, loader interfaces from `gstsouploader.h`.
- **Integration role:** Wires both HTTP source and HTTP client sink elements into one plugin module.
- **Risks:** `ret |= ...` means partial registration can still return success; failures of one element may be masked.
- **Study notes:** Start here to trace plugin-level load/registration flow.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsoupelement.c`
- **Purpose:** Shared one-time initialization for soup-based elements.
- **Important symbols/config:** `soup_element_init()`, `GST_DEBUG_CATEGORY_INIT`, NLS `bindtextdomain`, many `g_type_ensure(...)` calls (socket/TLS/proxy types), optional `gst_soup_load_library()` when `!LINK_SOUP`.
- **Dependencies:** GLib/GIO type system, `gstsouploader` dynamic loader, `gstsouputils`.
- **Integration role:** Common bootstrap called from both element-specific init functions.
- **Risks:** Runtime failure to load libsoup returns `FALSE`; callers currently may not propagate failure strictly.
- **Study notes:** `g_once_init_enter/leave` ensures thread-safe one-time setup.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsoupelements.h`
- **Purpose:** Shared declarations for soup plugin elements.
- **Important symbols/config:** `soup_element_init(GstPlugin*)`, `GST_ELEMENT_REGISTER_DECLARE(souphttpsrc)`, `GST_ELEMENT_REGISTER_DECLARE(souphttpclientsink)`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Connects plugin entrypoint (`gstsoup.c`) with element implementation files.
- **Risks:** Minimal; header consistency is key for macro-based registration.
- **Study notes:** Keep this in sync with `GST_ELEMENT_REGISTER_DEFINE_CUSTOM` names in `.c` files.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouphttpclientsink.c`
- **Purpose:** `GstBaseSink` that uploads stream data to HTTP server via `PUT`.
- **Important symbols/config:**  
  - Class/property setup: `location`, `proxy`, auth credentials, cookies, `http-log-level`, `retry-delay`, `retries`, external `session`.  
  - Lifecycle: `start/stop/render/set_caps/unlock`.  
  - Network flow: buffer queueing, `send_message_locked()`, `Content-Range` for resumed offsets, retry scheduling from `Retry-After`.
- **Dependencies:** GStreamer base sink, GLib threading (`GMutex/GCond/GMainLoop/GSource`), libsoup wrapper APIs (`_soup_*`), `gstsouputils` logger.
- **Integration role:** Outbound HTTP uploader counterpart to `souphttpsrc`; shares loader/util layers.
- **Risks:**  
  - `gst_soup_http_client_sink_set_proxy()` always returns `TRUE` and does not validate parse result.  
  - Element init returns `TRUE` when shared soup init fails (possible silent non-registration path).  
  - Sync send on its main-loop thread can stall retries/idle handling under slow network.
- **Study notes:** Concurrency model is “pipeline thread queues buffers, soup thread sends”; error state propagates through `status_code/reason_phrase` checked in `render()`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouphttpclientsink.h`
- **Purpose:** Type and state definition for `GstSoupHttpClientSink`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, struct fields for thread/main-context/session/message, queue lists, retry state, auth/proxy/cookie/logging properties.
- **Dependencies:** `gstbasesink`, soup loader/util headers.
- **Integration role:** Shared ABI contract between sink implementation and registration framework.
- **Risks:** Many mutable fields across threads; correctness depends on disciplined lock usage in `.c`.
- **Study notes:** Read with `.c` to map each field’s owner thread and lifecycle.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouphttpsrc.c`
- **Purpose:** `GstPushSrc` HTTP/HTTPS source with seeking, retries, metadata handling, and optional shared session context.
- **Important symbols/config:**  
  - Private `GstSoupSession` wrapper object (session + thread + loop ownership).  
  - Large property set: location/proxy/auth/cookies, timeout, extra headers, keep-alive, TLS settings, method, retries/backoff, compression, `accept-certificate` signal.  
  - Core flow: `session_open/close`, `build_message`, async send/read via session thread, `create()` retry loop (`GST_FLOW_CUSTOM_ERROR`), range handling, seekability checks, `HEAD` probe, adaptive blocksize tuning.
- **Dependencies:** GStreamer base/push src + URI handler + tags/events/messages, GLib concurrency + cancellables, libsoup wrapper API, tag utilities.
- **Integration role:** Primary inbound network source in this plugin; participates in pipeline context sharing via `GST_SOUP_SESSION_CONTEXT`.
- **Risks:**  
  - High concurrency complexity (multiple mutexes/conds, cross-thread callbacks) increases deadlock/race risk.  
  - Retry/backoff plus seek/reconnect paths are stateful and easy to regress.  
  - Special-case seekability heuristics (e.g., Python `SimpleHTTP`) may misclassify unusual servers.
- **Study notes:** Best entry path is `start()` -> `session_open()` -> `create()` -> `do_request()` -> `read_buffer()`. Track `request_position/read_position/msg/input_stream`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouphttpsrc.h`
- **Purpose:** Public/internal struct and type declarations for `GstSoupHTTPSrc`.
- **Important symbols/config:** `Retry` struct (`max/count/backoff + cond/mutex`), source state fields (positions, seekability, headers/body flags), session sharing fields, TLS/proxy/auth settings.
- **Dependencies:** GIO, `gstpushsrc`, soup loader/util headers.
- **Integration role:** Defines the state machine backing `gstsouphttpsrc.c`.
- **Risks:** Exposes many mutable internals; future maintenance must preserve invariants between request/read/stop fields.
- **Study notes:** Key invariants: `request_position`, `read_position`, `stop_position`, `have_size`, `have_body`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouploader.c`
- **Purpose:** Compatibility/shim layer abstracting libsoup2 vs libsoup3 (linked or dlopen-at-runtime).
- **Important symbols/config:**  
  - `gst_soup_load_library()` dynamic symbol loading and vtable population.  
  - `gst_soup_loader_get_api_version()`.  
  - Dozens of `_soup_*` wrapper functions normalizing API differences.  
  - `HAVE_RTLD_NOLOAD` logic prefers already-loaded libsoup to avoid conflicts.
- **Dependencies:** `gmodule`, `dlopen/dlsym` (UNIX), GLib/GObject, optional compile-time `LINK_SOUP`.
- **Integration role:** Foundation layer used by source/sink/utils so upper code is mostly libsoup-version-agnostic.
- **Risks:**  
  - Missing symbol/ABI mismatches fail at runtime, not compile time.  
  - Older GLib + runtime libsoup3 path has assert-based “should not happen” branches.  
  - URI wrapper allocates struct even when parse fails, so validity checks in callers are weak.
- **Study notes:** For behavior differences, inspect wrappers first before assuming native libsoup semantics.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouploader.h`
- **Purpose:** Public API for soup loader/shim wrappers and URI helper type.
- **Important symbols/config:** Function declarations for all `_soup_*` wrappers; `GstSoupUri` struct; symbol-prefix remapping when `BUILDING_ADAPTIVEDEMUX2`.
- **Dependencies:** `libsoup/soup.h` or `stub/soup.h`, GStreamer, GIO.
- **Integration role:** Single include contract used across source/sink/utils; avoids direct libsoup version branching in those files.
- **Risks:** Macro-based symbol renaming is broad; mismatch between declaration and implementation would be hard to debug.
- **Study notes:** This header is the compatibility surface; changes here ripple through all soup consumers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouputils.c`
- **Purpose:** HTTP session logging helper utilities.
- **Important symbols/config:** `gst_soup_util_log_setup()`, `gst_soup_util_log_printer_cb()`, level tagging (`M/H/B/...`), trace-category gating.
- **Dependencies:** GLib, GStreamer logging, soup loader wrapper (`_soup_logger_new`, `_soup_session_add_feature`, etc.).
- **Integration role:** Optional observability hook used by both src and sink based on `http-log-level`.
- **Risks:** If enabled at high verbosity, logs may expose request/response details (headers/body fragments).
- **Study notes:** Logging activates only when requested level > 0 and category threshold is at least `GST_LEVEL_TRACE`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/gstsouputils.h`
- **Purpose:** Declares soup logging utility API.
- **Important symbols/config:** `gst_soup_util_log_setup(SoupSession*, SoupLoggerLogLevel, GObject*)`.
- **Dependencies:** GLib, GStreamer, libsoup/stub headers.
- **Integration role:** Thin shared interface imported by src/sink.
- **Risks:** None significant; behavior is in `.c`.
- **Study notes:** Minimal surface; convenient place to add future cross-element soup helpers.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/ext/soup/meson.build`
- **Purpose:** Build wiring for the `soup` plugin and docs metadata.
- **Important symbols/config:**  
  - Source/header lists and `plugin_sources` docs mapping.  
  - Options: `soup`, `soup-version`, `soup_lookup_dep`, `default_library`.  
  - Dependency policy: requires libsoup2 or libsoup3 when enabled.  
  - Non-Windows builds static/shared variants differently (static links selected soup target, shared may use dlopen target deps/kwargs).
- **Dependencies:** `gst_dep`, `gstbase_dep`, `gsttag_dep`, `gmodule_dep`, `gio_dep`, optional `libdl`.
- **Integration role:** Controls whether plugin is built, linkage model, pkg-config generation, and plugin list for docs/introspection.
- **Risks:** Static vs shared builds can diverge in runtime behavior due to linked vs dlopen soup paths.
- **Study notes:** Packaging/introspection uses shared plugin when available; `.pc` generation prefers static in non-shared-only builds.

