# Research: sources/base-system/systemd/src/socket-proxy/socket-proxyd.c

Source group: `group-008832-98ccd29e47d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/socket-proxy/meson.build`

- **Purpose**: Registers `systemd-socket-proxyd` as a built libexec executable in the systemd Meson build graph.
- **Important symbols/configuration**:
  - `executables += [ ... ]`: appends target metadata to global executable list.
  - `libexec_template + { ... }`: inherits common libexec build defaults, then overrides:
    - `name: "systemd-socket-proxyd"`
    - `public: true` (installed/exposed as public binary)
    - `sources: files("socket-proxyd.c")`
- **Dependencies**: Relies on Meson-side variables/macros (`executables`, `libexec_template`) defined elsewhere in systemd build system.
- **Integration role**: Build-system entry point connecting the socket proxy source file to systemd’s standard executable packaging/install flow.
- **Risks**:
  - If `libexec_template` defaults change, runtime/install characteristics of this binary may change implicitly.
  - Single-source target means all functionality concentrated in `socket-proxyd.c`; build breakage there blocks this tool.
- **Study notes**:
  - To understand compilation/link flags and install location, inspect where `libexec_template` is defined in systemd’s Meson tree.

---

### FILE: `sources/base-system/systemd/src/socket-proxy/socket-proxyd.c`

- **Purpose**: Implements `systemd-socket-proxyd`, a socket-activated bidirectional TCP/UNIX proxy that accepts inherited listening sockets and forwards each accepted connection to a configured backend endpoint.

- **Important symbols/configuration**:
  - Global args:
    - `arg_connections_max` (default `256`): max concurrent tracked connections.
    - `arg_remote_host`: required positional backend target (`HOST[:PORT]` or UNIX socket path/abstract `@...`).
    - `arg_exit_idle_time` (default infinity): optional idle auto-exit timer.
    - `arg_proxy_protocol` (`none`/`v1`): optional PROXY protocol header emission.
  - Types:
    - `Context`: owns event loop, resolver, idle timer source, listen-source set, active connection set.
    - `Connection`: per-client state (`server_fd`, outbound `client_fd`, async connect source, forwarding object, DNS query handle).
  - Key flow:
    - `run()` -> parse args -> initialize `sd_event` + `sd_resolve` -> consume activation FDs via `sd_listen_fds()` -> `add_listen_socket()` -> event loop.
    - `accept_cb()` -> `context_add_connection()` -> `resolve_remote()` -> `connection_start()` (nonblocking connect) -> `connect_cb()` -> `connection_complete()` -> `socket_forward_new()`.
    - Completion/teardown via `connection_forward_done()` and `connection_release()`.
  - CLI parsing (`parse_argv`):
    - `--connections-max=NUMBER`
    - `--exit-idle-time=TIME`
    - `--proxy-protocol=v1`
    - exactly one positional backend argument.

- **Dependencies**:
  - systemd libs/APIs: `sd-daemon`, `sd-event`, `sd-resolve`.
  - Internal systemd utilities: logging, option parsing, socket helpers, forwarding helper (`socket-forward.h`), address formatting/parsing, timer helpers, container set utilities.
  - POSIX networking primitives: `accept4`, `connect`, `getsockopt(SO_ERROR)`, `getsockname`, `getpeername`.

- **Integration role**:
  - Intended for systemd socket activation deployments: listener sockets are provided by parent (typically `systemd`), while this process handles per-connection backend forwarding.
  - Supports watchdog integration (`sd_event_set_watchdog`) and service readiness/stopping notifications (`notify_start`).

- **Risks / behavior edges**:
  - Connection limit check uses `if (set_size(context->connections) > arg_connections_max)`; this allows one extra connection at equality boundary (potential off-by-one policy mismatch).
  - PROXY v1 generation falls back to `PROXY UNKNOWN` on socket/type/address failures; backend policy may reject such connections.
  - Host:port split uses last `:`; IPv6 literals without bracket syntax may be ambiguous for parsing in some input forms.
  - Accept loop uses ONESHOT re-enable pattern; robust for shared acceptors, but any failure to re-enable would stall that listener (errors are returned/logged).

- **Study notes**:
  - `socket_forward_new()` is the core data-plane engine; inspect its implementation for buffering/backpressure/half-close semantics.
  - Resolver behavior is async via `resolve_getaddrinfo`; follow `resolve-private` paths for DNS timeout/cancellation semantics.
  - Idle-exit behavior depends on active connection set transitions (`context_reset_timer()` only arms timer when set is empty).

