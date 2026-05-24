# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultihandlesink.h

Source group: `group-024812-92f0613cdc4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/README`
- **Purpose:** Legacy usage/test notes for TCP-related elements (`tcpclientsrc/sink`, `tcpserversrc/sink`) plus design notes for `multifdsink`.
- **Important symbols/config:** Manual test pipelines with `nc` and `gst-launch-1.0`; TODO explicitly calls out missing DNS resolution (historical note).
- **Dependencies:** External test tools (`nc`, `gst-launch-1.0`) and fd-based elements (`fdsrc`, `fdsink`).
- **Integration role:** Serves as operator/developer quick validation guide, not runtime code.
- **Risks:** Design note says streamheader handling was “wrong” when treated globally, signaling potential historical correctness issue around per-client stream position.
- **Study notes:** Useful for reproducing basic I/O behavior quickly; not authoritative for current implementation details.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultifdsink.c`
- **Purpose:** `multifdsink` implementation: sends stream buffers to multiple integer file descriptors.
- **Important symbols/config:** `handle-read` property; action signals `add`, `add-full`, `remove`, `remove-flush`, `get-stats`; client lifecycle signals `client-added`, `client-removed`, `client-fd-removed`.
- **Dependencies:** `GstMultiHandleSink` base class, `GstPoll`, POSIX I/O (`fcntl`, `ioctl(FIONREAD)`, `read`, `write`, `send`, `fstat`).
- **Integration role:** FD-specialized subclass wiring base queue/recovery logic to poll-based fd readiness and concrete write/read behavior.
- **Risks:** Read path check `if (nread < -1)` looks suspicious (likely intended `< 0`), which can miss read errors; fd ownership is external, misuse of removal callbacks can cause close/reuse races.
- **Study notes:** Key concurrency boundary is `gst_multi_fd_sink_handle_clients()` in worker thread + base-class client lock/cookie restart logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultifdsink.h`
- **Purpose:** Public/private type definitions for `GstMultiFdSink`.
- **Important symbols/config:** `GstTCPClient` (inherits `GstMultiHandleClient`, stores `GstPollFD`, `is_socket`); class vfuncs for add/remove/stats and optional `wait`.
- **Dependencies:** `gstmultihandlesink.h`, GStreamer base types.
- **Integration role:** Declares the fd-specific subclass contract and data layout used by `gstmultifdsink.c`.
- **Risks:** Header exposes legacy macros/ABI patterns (`G_TYPE_INSTANCE_GET_CLASS`) and fd-centric model that requires strict application-side fd lifetime control.
- **Study notes:** Minimal logic here; most behavior lives in base class + `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultihandlesink.c`
- **Purpose:** Core shared sink engine for multi-client delivery with queueing, sync-on-connect, lag recovery, and client lifecycle management.
- **Important symbols/config:**  
  `GstRecoverPolicy`, `GstSyncMethod`, `GstClientStatus` types; properties like `units-max`, `units-soft-max`, `time-min/bytes-min/buffers-min`, `recover-policy`, `timeout`, `sync-method`, `burst-*`, `qos-dscp`, `resend-streamheader`.
- **Dependencies:** `GstBaseSink`, GLib threading/collections, optional socket DSCP (`setsockopt`), subclass hooks (`new_client`, `hash_*`, `thread`, etc.).
- **Integration role:** Base class consumed by `multifdsink` and `multisocketsink`; handles queue policy and per-client state independent of transport object type.
- **Risks:** Complex lock/unlock and cookie restart loops are race-sensitive; `find_limits` has FIXME noting possible unit-handling issues; some queued-bytes/time properties are effectively unimplemented.
- **Study notes:** Most important paths: `gst_multi_handle_sink_queue_buffer()`, `gst_multi_handle_sink_new_client_position()`, `gst_multi_handle_sink_remove_client_link()`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultihandlesink.h`
- **Purpose:** API/ABI definition of multi-handle sink base classes, client struct, enums, and hooks.
- **Important symbols/config:** `GstMultiSinkHandle` union (`pointer/fd/socket`), `GstMultiHandleClient` state fields (queue position, sending list, burst config, stats), class vfunc contract for subclasses.
- **Dependencies:** GStreamer base sink, GIO (`GSocket`), GLib mutex/list/hash.
- **Integration role:** Common contract allowing fd-based and `GSocket`-based sinks to reuse buffering/synchronization core.
- **Risks:** Handle union type-safety depends on subclass discipline; callback contracts require careful lifetime and locking behavior.
- **Study notes:** Read with `.c` side-by-side; header alone hides many invariants (e.g., `bufpos == -1` semantics).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultisocketsink.c`
- **Purpose:** `multisocketsink` implementation using `GSocket` handles and `GMainContext` event sources.
- **Important symbols/config:** `send-dispatched`, `send-messages` properties; socket lifecycle signals mirroring `multifdsink`; control-message passthrough via `GstNetControlMessageMeta`.
- **Dependencies:** `GstMultiHandleSink`, GIO sockets/sources/cancellable, `gst/net/gstnetcontrolmessagemeta.h`.
- **Integration role:** Socket-object subclass of base engine; transport-aware read/write plus optional upstream custom events for bidirectional message signaling.
- **Risks:** `send-messages` path may allocate large temporary buffers based on available bytes; event-driven source churn (`ensure_condition`) and timeout-source recreation can be overhead-sensitive.
- **Study notes:** Write path uses scatter/gather (`g_socket_send_message`) and preserves ancillary control messages from buffer meta.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstmultisocketsink.h`
- **Purpose:** Type definitions for `GstMultiSocketSink` and per-client socket wrapper.
- **Important symbols/config:** `GstSocketClient` (inherits base client, holds `GSource` + `GIOCondition`), class methods for socket add/remove/stats.
- **Dependencies:** GIO socket APIs + `gstmultihandlesink.h`.
- **Integration role:** Declares socket-specific subclass data model used by `gstmultisocketsink.c` and `tcpserversink`.
- **Risks:** Source/condition lifecycle is subtle and tied to thread/context correctness.
- **Study notes:** Lightweight header; behavior concentrated in `.c`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstsocketsrc.c`
- **Purpose:** Generic `socketsrc` that reads from externally managed `GSocket`, with optional upstream message handling for bidirectional flows.
- **Important symbols/config:** Properties `socket`, `caps`, `send-messages`; signal `connection-closed-by-peer`; fill via `g_socket_receive_message`.
- **Dependencies:** `GstPushSrc`, GIO sockets/cancellable, `GstNetControlMessageMeta`.
- **Integration role:** Generalized source counterpart to `multisocketsink`; decouples socket creation/ownership from read logic.
- **Risks:** Requires caller to manage socket lifecycle correctly; EOS socket-swap logic is race-prone if external reconfiguration timing is poor.
- **Study notes:** Not TCP-specific by creation; transport establishment happens outside element.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gstsocketsrc.h`
- **Purpose:** Type and signal declarations for `GstSocketSrc`.
- **Important symbols/config:** Stored fields `caps`, `socket`, `send_messages`, `cancellable`; class signal `connection_closed_by_peer`.
- **Dependencies:** `GstPushSrc`, GIO.
- **Integration role:** Public contract consumed by users embedding custom socket management around GStreamer pipelines.
- **Risks:** No internal reconnection policy specified; behavior depends on external signal handlers.
- **Study notes:** Straightforward wrapper header.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpclientsink.c`
- **Purpose:** `tcpclientsink` sends sink buffers to a remote TCP server.
- **Important symbols/config:** Properties `host`, `port`; start/stop lifecycle with cancellable connect/send; render loops until full buffer sent.
- **Dependencies:** Shared helpers `tcp_get_addresses()` and `tcp_create_socket()`, GIO socket APIs.
- **Integration role:** Simple one-connection sink (contrast with multi-client sinks).
- **Risks:** No reconnect/backoff strategy; `set_caps` is a no-op; connection failure handling depends on state transitions/cancellation.
- **Study notes:** Good reference for minimal TCP sink path and address iteration pattern.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpclientsink.h`
- **Purpose:** Declarations/fields for `GstTCPClientSink`.
- **Important symbols/config:** Open flag enum, `host`/`port`, `socket`, `cancellable`, `data_written`.
- **Dependencies:** `GstBaseSink`, GIO.
- **Integration role:** ABI for client sink implementation.
- **Risks:** `data_written` is internal and not surfaced as property/stats here.
- **Study notes:** Simple struct with no policy logic.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpclientsrc.c`
- **Purpose:** `tcpclientsrc` connects to server and emits received bytes as buffers.
- **Important symbols/config:** Properties `host`, `port`, `timeout`, read-only `stats`; read size capped by `MAX_READ_SIZE` (4 KiB); timeout in seconds.
- **Dependencies:** Shared TCP helper functions, GIO socket APIs, `gsttcpsrcstats` integration for socket stats.
- **Integration role:** Basic TCP source counterpart to `tcpclientsink`.
- **Risks:** `bytes_received` increments by requested `read` not actual `rret` (possible overcount on short reads); behavior on `avail==0` relies on condition wait/check semantics.
- **Study notes:** Stats lifecycle caches structure on stop for post-stop reads.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpclientsrc.h`
- **Purpose:** Type definitions for `GstTCPClientSrc`.
- **Important symbols/config:** Open flag enum, connection params (`host/port/timeout`), live socket/cancellable, stats fields.
- **Dependencies:** `GstPushSrc`, GIO.
- **Integration role:** ABI for client source.
- **Risks:** Timeout unit is seconds (not ns), easy to misconfigure relative to other elements using ns.
- **Study notes:** Keep this mismatch in mind during pipeline tuning.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpelements.c`
- **Purpose:** Shared utility module for TCP plugin debug init, address resolution, and socket creation across candidate addresses.
- **Important symbols/config:** `tcp_element_init()`, `tcp_get_addresses()`, `tcp_create_socket()`.
- **Dependencies:** GLib/GIO resolver, inet address/socket APIs, GStreamer logging.
- **Integration role:** Central helper used by client/server TCP elements to avoid duplicated resolver/socket setup code.
- **Risks:** No advanced connection policy (e.g., parallel v4/v6 race); caller must handle iterative connect failures.
- **Study notes:** `tcp_create_socket()` advances iterator; callers must preserve iteration state correctly.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpelements.h`
- **Purpose:** Shared constants, element registration declarations, and helper prototypes for the TCP plugin family.
- **Important symbols/config:** `TCP_DEFAULT_HOST`, `TCP_DEFAULT_PORT`, `TCP_HIGHEST_PORT`; declarations for all TCP/multi-sink elements.
- **Dependencies:** GStreamer + GIO headers.
- **Integration role:** Common include for cross-file linkage and plugin element registration.
- **Risks:** Defaults (localhost:4953) may surprise users expecting wildcard/server defaults.
- **Study notes:** Confirms which elements are part of this plugin unit.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpplugin.c`
- **Purpose:** Plugin entry point registering TCP-related elements.
- **Important symbols/config:** `plugin_init()` with `GST_ELEMENT_REGISTER(...)`; `GST_PLUGIN_DEFINE(...)` metadata.
- **Dependencies:** Element register declarations from `gsttcpelements.h`.
- **Integration role:** Ties module into GStreamer plugin system.
- **Risks:** Uses `ret |= ...` with initial `FALSE`; this reports success if any registration succeeds, potentially masking partial registration failures.
- **Study notes:** `multifdsink` registration is conditional on `HAVE_SYS_SOCKET_H`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpserversink.c`
- **Purpose:** `tcpserversink` server-side sink; listens on host/port, accepts clients, and feeds them through multi-socket sink machinery.
- **Important symbols/config:** Properties `host`, `port`, read-only `current-port`; backlog constant `TCP_BACKLOG=5`; hooks `init`, `close`, `removed`.
- **Dependencies:** Inherits `GstMultiSocketSink`; uses shared TCP helpers for address/socket creation; GIO source callbacks for accept loop.
- **Integration role:** Composes acceptor + client fanout engine (`GstMultiHandleSink`) for broadcast-style streaming.
- **Risks:** Accept/listen/bind failures raise element errors (pipeline impact); small backlog may drop bursts of incoming connections.
- **Study notes:** `current-port` is important when configured `port=0` (ephemeral binding discovery).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/tcp/gsttcpserversink.h`
- **Purpose:** Type definitions for `GstTCPServerSink`.
- **Important symbols/config:** Atomic-ish `current_port`, configured `server_port`, `host`, plus `server_socket` and `server_source`.
- **Dependencies:** `GstMultiSocketSink`, GIO.
- **Integration role:** ABI and state container for server acceptor element.
- **Risks:** Port state correctness depends on lifecycle (`init_send`/`close`) and notification timing.
- **Study notes:** Struct clarifies ownership: element manages listening socket/source, per-client sockets delegated via parent removal hooks.

