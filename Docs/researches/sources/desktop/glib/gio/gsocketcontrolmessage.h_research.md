# Research: sources/desktop/glib/gio/gsocketcontrolmessage.h

Source group: `group-009776-8aefbd97b213`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/gsocketclient.c`
- **Purpose:** Implements `GSocketClient`, the high-level outbound connection orchestrator (sync + async), including DNS enumeration, TCP connect, proxy negotiation, TLS handshake, and event emission.
- **Important symbols/config:** `HAPPY_EYEBALLS_CONNECTION_ATTEMPT_DELAY_MS` (250ms RFC 8305 pacing), `GSocketClient::event` signal, properties (`family`, `type`, `protocol`, `local-address`, `timeout`, `enable-proxy`, `tls`, deprecated `tls-validation-flags`, `proxy-resolver`), `SocketClientErrorInfo` precedence tracking.
- **Dependencies:** `GSocketConnectable`/enumerators, `GSocketConnection`, `GProxy*`, `GTlsClientConnection`, `GTask`, `GCancellable`, `GNetworkAddress`/`GNetworkService`.
- **Integration role:** Central client path used by `connect*()` helpers (`host`, `service`, `uri`) and async finish APIs; bridges low-level socket ops to user-facing stream connections and progress events.
- **Risks:** Complex async state/refcount/cancellation paths; error-priority logic depends on `GSocketClientEvent` ordering; TLS validation flags API is deprecated and semantically unsafe; proxy/TLS stages may lack strict higher-level timeout guarantees.
- **Study notes:** Track lifecycle in 3 phases in async path: enumerate addresses -> parallel TCP attempts (Happy Eyeballs) -> serial app-layer (proxy/TLS). Pay attention to `successful_connections` queue and cancellation fan-out.

## `sources/desktop/glib/gio/gsocketclient.h`
- **Purpose:** Public API for `GSocketClient`.
- **Important symbols/config:** Type macros, `event` vfunc in class, full sync/async connect surface, property getters/setters, app proxy registration API.
- **Dependencies:** `giotypes.h` types (`GSocketConnectable`, `GSocketConnection`, `GProxyResolver`, `GCancellable`, etc.).
- **Integration role:** Stable ABI contract exposing client behavior implemented in `gsocketclient.c`.
- **Risks:** Consumers may misuse deprecated `tls-validation-flags`; API allows broad config combinations that may not make semantic sense (e.g., datagram type for connection-oriented flow).
- **Study notes:** Version/deprecation annotations (`GIO_AVAILABLE_IN_*`, `GIO_DEPRECATED_IN_2_72`) are key for compatibility mapping.

## `sources/desktop/glib/gio/gsocketconnectable.c`
- **Purpose:** Implements `GSocketConnectable` interface utility entry points.
- **Important symbols/config:** `g_socket_connectable_enumerate()`, `g_socket_connectable_proxy_enumerate()` fallback behavior, `g_socket_connectable_to_string()`.
- **Dependencies:** Interface vtable (`GSocketConnectableIface`) and `GSocketAddressEnumerator`.
- **Integration role:** Common abstraction consumed by `GSocketClient` and other connectors to iterate candidate endpoints/proxy endpoints.
- **Risks:** Behavior depends entirely on implementation-provided vfuncs; missing/poor `to_string` implementations reduce diagnostics.
- **Study notes:** Proxy enumeration fallback to plain enumeration is important for connectables that do not implement proxy-specific logic.

## `sources/desktop/glib/gio/gsocketconnectable.h`
- **Purpose:** Declares `GSocketConnectable` interface.
- **Important symbols/config:** `GSocketConnectableIface` vfuncs: `enumerate`, `proxy_enumerate`, optional `to_string`.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Pluggable endpoint-description contract for network/service/address classes.
- **Risks:** No enforced semantics for enumeration ordering/quality across implementations.
- **Study notes:** Implementers should provide both enumerate methods when proxy semantics differ.

## `sources/desktop/glib/gio/gsocketconnection.c`
- **Purpose:** Implements `GSocketConnection` (`GIOStream` over connected `GSocket`) plus connection-type factory registry.
- **Important symbols/config:** Lazy stream wrappers (`_g_socket_input_stream_new`, `_g_socket_output_stream_new`), `g_socket_connection_connect_async()`, cached remote address support, factory APIs (`register_type`, `lookup_type`, `create_connection`).
- **Dependencies:** `GSocket`, `GIOStream`, `GTask`, socket input/output stream internals, `GHashTable` + global lock for factory map.
- **Integration role:** Returned by clients/listeners as canonical high-level connected stream; factory allows protocol/family/type-specific subclasses (e.g., TCP, UNIX).
- **Risks:** Global factory registry needs correct registration ordering; close/dispose semantics intentionally avoid double-closing when ownership is shared; async connect depends on nonblocking socket behavior.
- **Study notes:** `cached_remote_address` enables pre-connect destination introspection during `CONNECTING` event emission.

## `sources/desktop/glib/gio/gsocketconnection.h`
- **Purpose:** Public declarations for `GSocketConnection` and factory APIs.
- **Important symbols/config:** Connect sync/async API, accessors for socket/local/remote address, factory registration/lookup/creation.
- **Dependencies:** `gsocket.h`, `giostream.h`, GLib object system.
- **Integration role:** ABI surface used by both client-side and server-side socket flows.
- **Risks:** Exposing factory registration permits global behavior changes process-wide.
- **Study notes:** `connect*` APIs were added later (`2.32`) than core class creation (`2.22`).

## `sources/desktop/glib/gio/gsocketcontrolmessage.c`
- **Purpose:** Implements abstract ancillary-data message base (`GSocketControlMessage`) and generic deserializer dispatch.
- **Important symbols/config:** Virtual dispatch for `get_size/get_level/get_msg_type/serialize`, `g_socket_control_message_deserialize()`, built-in type bootstrap (`UNIX_CREDENTIALS`, `UNIX_FD`, `IP_TOS`, `IPV6_TCLASS`).
- **Dependencies:** GType runtime, networking-private headers, platform conditionals (`!G_OS_WIN32`).
- **Integration role:** Used by socket send/receive message APIs to map raw control-message blobs to typed objects.
- **Risks:** Unknown control messages are silently ignored (intentional); deserialization outcome depends on which subclasses are registered at runtime.
- **Study notes:** Deserializer tries app-registered subclasses before built-ins, enabling override/extension patterns.

## `sources/desktop/glib/gio/gsocketcontrolmessage.h`
- **Purpose:** Public abstract class declaration for socket control/ancillary messages.
- **Important symbols/config:** `GSocketControlMessageClass` vfunc contract including static `deserialize(level,type,size,data)`.
- **Dependencies:** `giotypes.h`, GObject.
- **Integration role:** Extension point for custom ancillary message support.
- **Risks:** Incorrect subclass implementations can corrupt message parsing/serialization.
- **Study notes:** Autoptr cleanup macro is provided, useful in modern GLib-style ownership handling.

## `sources/desktop/glib/gio/gsocketinputstream.c`
- **Purpose:** Internal `GInputStream` wrapper over `GSocket`, with pollable and (Unix) FD-based interfaces.
- **Important symbols/config:** Read path uses `g_socket_receive_with_blocking(..., TRUE/FALSE, ...)`; pollable source built from socket `GSource`.
- **Dependencies:** `GSocket`, `GPollableInputStream`, `GCancellable`, `GFileDescriptorBased` (Unix).
- **Integration role:** Backing input stream returned by `GSocketConnection`.
- **Risks:** Blocking read semantics depend on socket state/timeouts; Unix-only fd exposure is conditional.
- **Study notes:** Nonblocking pollable reads use the same socket receive primitive with blocking flag disabled.

## `sources/desktop/glib/gio/gsocketinputstream.h`
- **Purpose:** Internal header for socket input stream type and constructor.
- **Important symbols/config:** `_g_socket_input_stream_get_type()`, `_g_socket_input_stream_new()`.
- **Dependencies:** `ginputstream.h`, `gsocket.h`.
- **Integration role:** Private-ish constructor used by `GSocketConnection`.
- **Risks:** Not part of high-level stable external API surface (underscore-prefixed internals).
- **Study notes:** Minimal class; behavior is in `.c` via interfaces.

## `sources/desktop/glib/gio/gsocketlistener.c`
- **Purpose:** Implements multi-socket server listener abstraction with sync/async accept and address/port binding helpers.
- **Important symbols/config:** `listen-backlog` property, `event` signal (`BINDING/BOUND/LISTENING/LISTENED`), socket set in `GPtrArray`, source-object tagging via `qdata`.
- **Dependencies:** `GSocket`, `GSocketAddress`, `GSocketConnection` factory, `GTask`, `GMainContext`/`GSource`.
- **Integration role:** Base server-side acceptor used directly and as superclass for `GSocketService`.
- **Risks:** Dual-stack IPv4/IPv6 fallback logic is complex; multiple concurrent async accepts rely on nonblocking sockets + `WOULD_BLOCK` handling; listener finalization does not force-close externally-reffed sockets.
- **Study notes:** `add_socket(... set_non_blocking)` rationale is explicit: avoid poll-on-poll races and blocking accept pitfalls.

## `sources/desktop/glib/gio/gsocketlistener.h`
- **Purpose:** Public API for `GSocketListener`.
- **Important symbols/config:** Add socket/address/port APIs, sync/async accept APIs, backlog setter, close API, class hooks (`changed`, `event`).
- **Dependencies:** `giotypes.h`.
- **Integration role:** Primary server listen/accept API for Gio.
- **Risks:** Call order matters (`set_backlog()` before adding sockets for full effect).
- **Study notes:** `source_object` plumbing enables multi-bind services to identify which endpoint accepted a client.

## `sources/desktop/glib/gio/gsocketoutputstream.c`
- **Purpose:** Internal `GOutputStream` wrapper over `GSocket`, with pollable and (Unix) FD-based interfaces.
- **Important symbols/config:** Write paths via `g_socket_send_with_blocking()` and vectored `g_socket_send_message_with_timeout()`, `G_IOV_MAX` clamping.
- **Dependencies:** `GSocket`, `GPollableOutputStream`, `GCancellable`, `GFileDescriptorBased` (Unix).
- **Integration role:** Backing output stream for `GSocketConnection`.
- **Risks:** Large vector writes may be short due to clamping/partial send semantics; timeout behavior delegated to socket/message send primitives.
- **Study notes:** Pollable writev nonblocking path returns `GPollableReturn`, not plain boolean/length.

## `sources/desktop/glib/gio/gsocketoutputstream.h`
- **Purpose:** Internal header for socket output stream type and constructor.
- **Important symbols/config:** `_g_socket_output_stream_get_type()`, `_g_socket_output_stream_new()`.
- **Dependencies:** `goutputstream.h`, `gsocket.h`.
- **Integration role:** Used internally by `GSocketConnection`.
- **Risks:** Internal underscore API; external consumers should prefer higher-level abstractions.
- **Study notes:** Mirror structure of input stream counterpart.

## `sources/desktop/glib/gio/gsocketservice.c`
- **Purpose:** Implements `GSocketService`, a `GSocketListener` subclass that continuously accepts and emits `incoming`.
- **Important symbols/config:** `active` property/state, `incoming` signal, internal cancellable + `outstanding_accept` control, lock-protected start/stop toggling.
- **Dependencies:** `GSocketListener` async accept pipeline, `GSocketConnection`, `GCancellable`, main-loop dispatch.
- **Integration role:** Event-driven server convenience layer; hands accepted connections to handlers.
- **Risks:** Incoming handlers must not block or service throughput stalls; stop/start correctness depends on cancellable reset + lock discipline.
- **Study notes:** Accept loop is self-requeued in `g_socket_service_ready()` after each completion/cancel.

## `sources/desktop/glib/gio/gsocketservice.h`
- **Purpose:** Public API and class definition for `GSocketService`.
- **Important symbols/config:** `incoming` class callback, `new/start/stop/is_active`.
- **Dependencies:** `gsocketlistener.h`.
- **Integration role:** Public server-service entry point built atop listener.
- **Risks:** Thread-safe start/stop does not make all other operations thread-safe.
- **Study notes:** Designed for nonblocking/async request handoff; blocking work should move to threaded service variants.

## `sources/desktop/glib/gio/gsocks4aproxy.c`
- **Purpose:** Implements `GProxy` module for SOCKS4a (and base logic reused by SOCKS4 variant).
- **Important symbols/config:** SOCKS constants, request/reply framing (`set_connect_msg`, `parse_connect_reply`), sync and async handshake pipelines, extension-point registration name `"socks4a"`.
- **Dependencies:** `GProxy`, `GProxyAddress`, `GIOStream` input/output streams, `GTask`, `GInetAddress`, module extension point infra.
- **Integration role:** Plugged into proxy negotiation path used by `GSocketClient` when resolver returns SOCKS4a.
- **Risks:** No IPv6 destination support in SOCKS4 framing; hostname/username length hard limits (`255`); minimal auth semantics.
- **Study notes:** Async implementation is manual state machine for partial write/read completion, not single `*_all_async` calls.

## `sources/desktop/glib/gio/gsocks4aproxy.h`
- **Purpose:** Type declaration for SOCKS4a proxy object.
- **Important symbols/config:** `GSocks4aProxy` includes `supports_hostname` flag used by protocol variant behavior.
- **Dependencies:** `giotypes.h`, GObject type macros.
- **Integration role:** Internal type for proxy module registration and behavior toggling.
- **Risks:** Header guard comment typo references SOCKS5, but functional guard macro names are consistent.
- **Study notes:** Simple data holder; functional logic is in `.c`.

## `sources/desktop/glib/gio/gsocks4proxy.c`
- **Purpose:** Implements SOCKS4 proxy as a subclass of `GSocks4aProxy`.
- **Important symbols/config:** Registers extension-point implementation `"socks4"`, sets `supports_hostname = FALSE`.
- **Dependencies:** `GSocks4aProxy`, `GProxy` extension point infra.
- **Integration role:** Provides strict SOCKS4 behavior while reusing handshake code from SOCKS4a base.
- **Risks:** Destination hostnames unsupported (caller must resolve to IPv4 first).
- **Study notes:** Very thin wrapper; protocol difference is mainly hostname capability toggle.

## `sources/desktop/glib/gio/gsocks4proxy.h`
- **Purpose:** Type declaration for SOCKS4 proxy class.
- **Important symbols/config:** Type macros and `_g_socks4_proxy_get_type()`.
- **Dependencies:** `giotypes.h`.
- **Integration role:** Completes module type plumbing for SOCKS4 proxy.
- **Risks:** Same header guard comment typo pattern as SOCKS4a header.
- **Study notes:** No extra fields; behavior inherited from SOCKS4a base class.

