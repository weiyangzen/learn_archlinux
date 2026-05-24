# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsmtpsink.c

Source group: `group-024257-9f3a5585434e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/curltask.h`
- **Purpose:** Shared curl/GStreamer helper macros for option-setting, logging, boolean normalization, and lightweight mutex assertions.
- **Important symbols/config:** `gst_curl_setopt_*` macro family, `GSTCURL_BINARYBOOL`, `GSTCURL_ASSERT_MUTEX`, debug print macros bound to `gst_curl_loop_debug`.
- **Dependencies:** libcurl (`curl_easy_setopt`), GStreamer logging categories/macros, GLib atomics.
- **Integration role:** Used heavily by `curlhttpsrc` to centralize `CURLOPT_*` setup with range/default checks from `gstcurldefaults.h`.
- **Risks:** Macro side effects (arguments may be evaluated multiple times), weak type safety, warning-only behavior may mask unsupported curl options.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurl.c`
- **Purpose:** Plugin entry point; registers all curl-based elements.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, conditional `#ifdef HAVE_SSH2` registration of `curlsftpsink`.
- **Dependencies:** `gstcurlelements.h` declarations and GStreamer plugin registration macros.
- **Integration role:** Connects compiled element types into one `curl` plugin module.
- **Risks:** Uses `ret |= GST_ELEMENT_REGISTER(...)`; success semantics rely on macro returning truthy per element (non-short-circuit OR can hide which registration failed).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlbasesink.c`
- **Purpose:** Core upload engine for sink variants (HTTP/FTP/FILE/SMTP/SFTP), handling threading, buffering, libcurl easy+multi lifecycle, socket/poll integration.
- **Important symbols/config:** properties (`location/user/passwd/file-name/timeout/qos-dscp`), transfer thread (`gst_curl_base_sink_transfer_thread_func`), callbacks (`READ/WRITE/SEEK/SOCKOPT`), DSCP setup.
- **Dependencies:** `GstBaseSink`, GLib threads/conds/mutexes, `gst_poll`, POSIX sockets, libcurl multi API.
- **Integration role:** Protocol sinks subclass this and override vfuncs (`set_options_unlocked`, dynamic options, response verification, buffering behavior).
- **Risks:** Complex lock/cond choreography can deadlock if subclass callbacks violate lock expectations; EOS waits on response path; error handoff via shared `sink->error`/`flow_ret` is race-sensitive; DSCP setup depends on socket timing/family support.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlbasesink.h`
- **Purpose:** Public internal interface for curl sink inheritance.
- **Important symbols/config:** `GstCurlBaseSink` state fields (curl handles, poll fdset, transfer buffers/conds, flags), vfunc-rich `GstCurlBaseSinkClass`.
- **Dependencies:** GStreamer base sink API, libcurl types, GLib threading primitives.
- **Integration role:** Defines subclass contract for protocol-specific setup and transfer behavior customization.
- **Risks:** Many mutable fields are exposed to subclasses; misuse can break base thread/state invariants.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurldefaults.h`
- **Purpose:** Central constants for curlsrc defaults and numeric bounds.
- **Important symbols/config:** `GSTCURL_HANDLE_DEFAULT_*`, `MIN/MAX_*` ranges, HTTP response class macros, connection defaults.
- **Dependencies:** libcurl constants (e.g., HTTP version enums).
- **Integration role:** Consumed by `curltask.h` macros and `curlhttpsrc` property specs/init defaults.
- **Risks:** Defaults and accepted ranges can diverge from newer libcurl behavior over time; macro naming contract is strict (`GSTCURL_HANDLE_DEFAULT_##type`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlelement.c`
- **Purpose:** One-time i18n/textdomain setup for plugin messages.
- **Important symbols/config:** `curl_element_init`, `g_once_init_enter/leave`, `bindtextdomain`.
- **Dependencies:** GLib once-init + gettext bindings.
- **Integration role:** Called at element registration (`GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`).
- **Risks:** Minimal; mostly startup localization plumbing.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlelements.h`
- **Purpose:** Shared declarations for curl element registration and common init.
- **Important symbols/config:** `curl_element_init`, `GST_ELEMENT_REGISTER_DECLARE(...)` for each sink/src type.
- **Dependencies:** GStreamer headers/config.
- **Integration role:** Included by plugin init and per-element C files for registration symbols.
- **Risks:** Low; header-level glue.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlfilesink.c`
- **Purpose:** FILE protocol sink subclass; uploads to `file://` targets.
- **Important symbols/config:** property `create-dirs`; overrides dynamic URL construction and transfer preparation.
- **Dependencies:** `GstCurlBaseSink`, libcurl `CURLOPT_UPLOAD`, GLib filesystem helpers (`g_filename_from_uri`, `g_mkdir_with_parents`).
- **Integration role:** Lightweight specialization of base sink for local/remote filesystem URI semantics.
- **Risks:** URL+filename concatenation assumes sane slash handling; directory creation error paths must be checked by caller (`basesink->error`).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlfilesink.h`
- **Purpose:** Type definition for FILE sink subclass.
- **Important symbols/config:** `GstCurlFileSink` with `create_dirs`.
- **Dependencies:** Inherits `GstCurlBaseSink`.
- **Integration role:** Exposes GType and instance/class layout.
- **Risks:** None beyond subclass state correctness.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlftpsink.c`
- **Purpose:** FTP sink specialization (active/passive mode, temporary upload+rename, optional remote directory creation).
- **Important symbols/config:** properties `ftp-port`, `epsv-mode`, `create-tmp-file`, `temp-file-name`, `create-dirs`; `CURLOPT_POSTQUOTE` rename flow.
- **Dependencies:** `GstCurlTlsSink` parent, libcurl FTP options.
- **Integration role:** Adds FTP-specific robustness patterns (upload temp then RNFR/RNTO) atop base sink.
- **Risks:** String/path manipulation around `last_slash` and temp naming is delicate; headerlist lifecycle must remain consistent across transfers; runtime property mutation restrictions are strict.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlftpsink.h`
- **Purpose:** Type/state declaration for FTP sink.
- **Important symbols/config:** fields for rename command list, FTP mode/auth/temp-file settings.
- **Dependencies:** Inherits `GstCurlTlsSink`.
- **Integration role:** Stores FTP protocol-specific mutable transfer config.
- **Risks:** `headerlist` and string ownership must align with finalize/reset patterns.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlhttpsink.c`
- **Purpose:** HTTP/HTTPS sink specialization with headers, proxy handling, optional content-length mode, response validation.
- **Important symbols/config:** properties `proxy*`, `use-content-length`, `content-type`; header builder (`Transfer-Encoding` vs `Content-Length`), proxy auth/tunnel logic, response code check `<100 || >=300` failure.
- **Dependencies:** `GstCurlTlsSink`, libcurl HTTP/proxy APIs, environment vars `http_proxy`/`https_proxy`.
- **Integration role:** Main web upload sink; plugs protocol-specific setup into base transfer loop.
- **Risks:** Proxy auth detection via URL credential parsing can be brittle; connection-established workaround modifies multi handle mid-flow; header rebuilding/state sync across transfers must stay correct.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlhttpsink.h`
- **Purpose:** Type declaration for HTTP sink with proxy/header state.
- **Important symbols/config:** `header_list`, proxy credentials/flags, content-type fields, proxy handshake tracking.
- **Dependencies:** Inherits `GstCurlTlsSink`.
- **Integration role:** Carries per-instance HTTP upload behavior flags between callbacks.
- **Risks:** Mutable state spans setup + transfer callbacks; stale flags can affect next transfer if stop/reset paths regress.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlhttpsrc.c`
- **Purpose:** HTTP/HTTPS source (`GstPushSrc`) using a shared class-level curl-multi worker thread and per-instance easy handles.
- **Important symbols/config:** large property set (URI/auth/proxy/cookies/headers/compress/redirect/timeout/SSL/retries/connection limits/http-version), URI handler interface, range seek support, retry loop, header parsing into `GstStructure`, custom downstream sticky headers event.
- **Dependencies:** libcurl easy+multi, `curltask.h` macros, `gstcurldefaults.h`, queue helpers (`gstcurlqueue`), GLib/GStreamer threading and state APIs.
- **Integration role:** Network source counterpart to sinks; central piece for streaming/HTTP fetch including HTTP/2 preference and shared multi loop across instances.
- **Risks:** High concurrency complexity (explicit lock ordering rules), custom `strcasestr` is nonstandard and has noted edge limitations, retries only safe pre-data-receipt, potential buffer growth from repeated reallocs, state machine transitions (`UNLOCK/REMOVED/DONE`) are subtle.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlhttpsrc.h`
- **Purpose:** Full internal data model for `curlhttpsrc`, including per-instance transfer state and class-level multi-task context.
- **Important symbols/config:** enums for HTTP version, seekable state, transfer state, connection status; multi-loop context with queue/refcount/task; HTTP header field-name constants.
- **Dependencies:** GStreamer pushsrc/task primitives, libcurl types, `curltask.h`.
- **Integration role:** Defines synchronization and state contracts used by `gstcurlhttpsrc.c` and queue helpers.
- **Risks:** Large mutable struct shared across threads; incorrect lock discipline can corrupt state or deadlock.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlqueue.c`
- **Purpose:** Singly-linked queue utilities for source multi-loop scheduling and completion/removal signaling.
- **Important symbols/config:** `add_queue_item`, `remove_queue_item`, `remove_queue_handle`; `running` atomic flag.
- **Dependencies:** `gstcurlqueue.h` / `gstcurlhttpsrc.h`, GLib memory and atomics.
- **Integration role:** Bridge between per-instance source state and class-level multi worker; handles connect/disconnect state flips and wakeups.
- **Risks:** Manual linked-list memory management; correctness depends on caller holding expected mutexes (not enforced internally).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlqueue.h`
- **Purpose:** Queue node definition and function prototypes for curlhttpsrc scheduler queue.
- **Important symbols/config:** `GstCurlHttpSrcQueueElement` with `p`, `running`, `next`.
- **Dependencies:** Includes `gstcurlhttpsrc.h`.
- **Integration role:** Shared contract for queue operations between source and worker logic.
- **Risks:** Tight coupling to source internals.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsftpsink.c`
- **Purpose:** SFTP sink specialization on SSH base sink.
- **Important symbols/config:** property `create-dirs`; dynamic URL per filename; `CURLOPT_UPLOAD`; optional `CURLOPT_FTP_CREATE_MISSING_DIRS`; chains SSH options from parent.
- **Dependencies:** `GstCurlSshSink` parent class, libcurl SFTP/SSH support.
- **Integration role:** Protocol adapter reusing base sink threading + SSH option handling.
- **Risks:** Directory creation behavior relies on FTP-style curl option semantics for SFTP; runtime property change constraints same as other sinks.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsftpsink.h`
- **Purpose:** Type declaration for SFTP sink.
- **Important symbols/config:** `create_dirs` flag.
- **Dependencies:** Inherits `GstCurlSshSink`.
- **Integration role:** Minimal subtype state holder.
- **Risks:** Low.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsmtpsink.c`
- **Purpose:** SMTP sink specialization supporting message headers/body + one or more attachments via base64-encoded MIME multipart payloads.
- **Important symbols/config:** properties for recipients/sender/subject/body/content-type/SSL/attachment count/optional POP auth pre-step; custom buffering overrides (`transfer_data_buffer`, `flush_data_unlocked`, `has_buffered_data_unlocked`); EOS path adds final MIME boundary.
- **Dependencies:** `GstCurlTlsSink`, libcurl SMTP + optional POP operations, GLib base64/date utilities.
- **Integration role:** Most complex sink subclass; transforms incoming buffers into SMTP-compliant multipart stream while cooperating with base transfer thread.
- **Risks:** EOS wait can block indefinitely if transfer thread errors (explicit FIXME); substantial state machine around attachments/live mode/final boundary; memory ownership of payload/base64 arrays must remain tightly synchronized.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/curl/gstcurlsmtpsink.h`
- **Purpose:** Type/state declaration for SMTP sink.
- **Important symbols/config:** `Base64Chunk`, payload/header buffers, recipient list, POP fields, transfer-end condition variable and multipart control flags.
- **Dependencies:** Inherits `GstCurlTlsSink`.
- **Integration role:** Stores SMTP/MIME assembly state consumed across transfer callbacks and EOS handling.
- **Risks:** Many cross-callback mutable flags (`reset_transfer_options`, `final_boundary_added`, `eos`, `transfer_end`) increase race/ordering sensitivity.

**Study notes (cross-cutting):**
- The architecture splits into two systems: sink hierarchy on `GstCurlBaseSink` and source path (`curlhttpsrc`) with its own shared multi-loop framework.
- Concurrency correctness is the main maintenance burden; lock ordering comments in `curlhttpsrc` are critical invariants.
- Error propagation is often via shared string + `flow_ret`; reviewers should trace all wakeup paths on failure to prevent hangs.

