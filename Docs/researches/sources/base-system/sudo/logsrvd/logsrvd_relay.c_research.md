# Research: sources/base-system/sudo/logsrvd/logsrvd_relay.c

Source group: `group-008307-7cb17c5d9bdd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/logsrvd/logsrvd_relay.c`

- **Purpose**: Implements relay-mode transport inside `logsrvd`: connect to one of configured relay servers, perform optional TLS handshake, forward client `ClientMessage`s upstream, and process upstream `ServerMessage`s back into local server flow.
- **Important symbols/config**:
  - `connect_relay()`, `connect_relay_next()`, `connect_cb()`: relay host failover and async/nonblocking connect.
  - `start_relay()`, `fmt_client_hello()`: protocol bootstrap (`ClientHello` then wait for `ServerHello`).
  - `relay_server_msg_cb()` / `relay_client_msg_cb()`: event-driven framed protobuf I/O with 32-bit network-order length prefix.
  - `handle_server_*` functions: state-gated handling for `HELLO`, `COMMIT_POINT`, `LOG_ID`, `ERROR`, `ABORT`.
  - `cms_relay`: switch table wiring all inbound client message types (`accept/reject/exit/restart/alert/iobuf/suspend/winsize`) to generic relay forwarding (`relay_enqueue_write`).
  - TLS path guarded by `HAVE_OPENSSL` and `relay_addr->tls`; uses `tls_client_closure`, `tls_connect_cb`, `tls_ctx_client_setup`.
- **Dependencies**:
  - Sudo event framework (`sudo_ev_*`), debug/warn helpers, queue macros (`TAILQ`), shared logsrvd helpers (`schedule_error_message`, `schedule_commit_point`, `fmt_server_message`, `start_protocol`, `connection_close`).
  - Generated protobuf-c APIs (`client_message__*`, `server_message__*`).
  - TLS helpers from `tls_client.c`/`tls_common.h`.
- **Integration role**: Bridges local logsrvd client-session state machine to remote relay state machine; acts as a transparent proxy with minimal mutation (explicit TODOs for redirect/log_id rewriting).
- **Risks / edge cases**:
  - Complex TLS WANT_READ/WANT_WRITE cross-callback redirection flags (`read_instead_of_write`, `write_instead_of_read`, `temporary_write_event`) are easy to regress.
  - Relay failover loop retries only on selected errors; behavior under repeated transient failures depends on `errno` transitions.
  - TODOs indicate incomplete multi-relay session continuity (`log_id` not relay-tagged, redirect not handled).
  - Shared closure state updates across callbacks require strict event ordering assumptions.
- **Study notes**:
  - Trace lifecycle: `connect_relay` → `connect_relay_next` → `start_relay` → `ServerHello` → `start_protocol`.
  - Compare framing and error handling paths to `sendlog.c` for protocol symmetry.
  - Review how `closure->state` values are defined/used in broader logsrvd sources (not shown here).

## `sources/base-system/sudo/logsrvd/sendlog.c`

- **Purpose**: CLI tool (`sudo_sendlog`) that replays a local sudo I/O log directory to remote logsrvd/audit server, including metadata (`Accept`/`Reject`/`Restart`) plus timed I/O stream and final `Exit`.
- **Important symbols/config**:
  - CLI options: `-A` accept-only, `-R` reject reason, `-r` restart point, `-i` iolog-id, `-s` stop-after, `-t` parallel test mode, TLS opts (`-b/-c/-k/-n`).
  - `client_closure` state transitions: `RECV_HELLO -> SEND_{RESTART|REJECT|ACCEPT} -> SEND_IO -> SEND_EXIT -> {CLOSING|FINISHED}`.
  - `fmt_*` builders for all outbound protobuf messages and metadata population via `fmt_info_messages`.
  - `fmt_next_iolog()`: reads timing records, applies restart/stop logic, emits typed I/O messages.
  - `server_msg_cb()` / `client_msg_cb()`: nonblocking framed protobuf with TLS fallback redirection logic.
- **Dependencies**:
  - I/O log parsing/reading (`iolog_parse_loginfo`, `iolog_open_all`, `iolog_read_timing_record`, `iolog_seekto`, `iolog_read`).
  - Protobuf-c message pack/unpack APIs.
  - Sudo event loop, utility/time helpers, gettext, hostcheck, TLS helpers.
- **Integration role**: External sender/test harness for logsrvd protocol correctness and throughput; also exercises restart semantics via commit-point feedback.
- **Risks / edge cases**:
  - `fmt_runargv` may mutate `evlog->command` (in-place truncation at first space), which can surprise later consumers.
  - Buffering strategy has TODO on splitting oversized `IoBuffer`; currently assumes message size remains valid.
  - Multiple modes (`accept_only`, `reject`, `restart`) have compatibility constraints enforced in `main`; misuse yields runtime exits.
  - In test mode, many parallel connections share one event base; failures can be hard to isolate per-connection.
- **Study notes**:
  - Follow `main()` setup order: parse args → open/parse iolog → allocate per-connection closures → optional TLS setup or immediate `ClientHello`.
  - Cross-check commit-point completion condition (`elapsed == committed`) for exact-timespec dependency.
  - Review how `finished_transmissions` and `state==FINISHED` interplay with premature EOF warnings.

## `sources/base-system/sudo/logsrvd/sendlog.h`

- **Purpose**: Public/internal header for sendlog client state and closure data model.
- **Important symbols/config**:
  - `enum client_state`: protocol phases and terminal states (`ERROR`, `FINISHED`, etc.).
  - `struct client_closure`: socket/events, TLS client closure, timing/restart/commit tracking, I/O buffers, eventlog pointers, and protocol flags.
  - Protobuf-c version gate (`#error` if `< 1.3.0`).
- **Dependencies**:
  - `log_server.pb-c.h` protobuf definitions.
  - `logsrv_util.h` for buffer/timing structs.
  - `tls_common.h` for `struct tls_client_closure`.
- **Integration role**: Shared contract between `sendlog.c` and TLS/common utility code.
- **Risks / study notes**:
  - `char *buf` / `size_t bufsize` marked `/* XXX */` suggests technical debt around generic I/O payload staging.
  - State enum ordering matters because code compares numeric ranges (for example `state < SEND_IO`).

## `sources/base-system/sudo/logsrvd/tls_client.c`

- **Purpose**: Event-driven TLS client handshake and certificate identity verification glue for logsrvd/sendlog clients.
- **Important symbols/config**:
  - `verify_peer_identity()`: OpenSSL verify callback; validates hostname/IP against peer cert via `validate_hostname()`.
  - `tls_connect_cb()`: progresses nonblocking `SSL_connect` on read/write readiness with timeout handling and callback rescheduling.
  - `tls_ctx_client_setup()`: binds `SSL*` to fd, attaches peer metadata via ex_data slot `1`, queues handshake event.
  - `tls_client_setup()`: creates new `SSL_CTX` via `init_tls_context`, configures peer verification policy, then delegates setup.
- **Dependencies**:
  - OpenSSL APIs (`SSL_*`, `ERR_*`, `X509_*`).
  - Sudo event system and logging.
  - `tls_init.c` (`init_tls_context`) and `hostcheck` matcher.
- **Integration role**: Common TLS client path reused by sendlog and relay connections; keeps handshake state machine outside application protocol code.
- **Risks / edge cases**:
  - Uses fixed `SSL_set_ex_data(..., 1, peer_name)` / `SSL_get_ex_data(..., 1)` convention; fragile if index usage diverges elsewhere.
  - On handshake failure, only `connect_error_fn` is invoked; caller must guarantee robust cleanup/failover.
  - Certificate verification behavior depends on `check_peer` and `verify_server` flags from callers.
- **Study notes**:
  - Map callback contracts: `start_fn` (on success) and `connect_error_fn` (on failure) are key extension points.
  - Compare sendlog vs relay caller setup to understand differing timeout/error behavior.

## `sources/base-system/sudo/logsrvd/tls_common.h`

- **Purpose**: Shared TLS client interface/struct definitions used across logsrvd components.
- **Important symbols/config**:
  - `struct tls_client_closure`: encapsulates `SSL*`, event pointers, peer identity, handshake timeout, and success/failure callbacks.
  - Declarations for `tls_connect_cb`, `tls_client_setup`, `tls_ctx_client_setup`, and `init_tls_context`.
- **Dependencies**:
  - OpenSSL/wolfSSL compatibility includes.
  - `sudo_ssl_compat.h` and `peer_info` (from logsrv utilities).
- **Integration role**: Thin abstraction boundary that decouples protocol code from OpenSSL handshaking details.
- **Risks / study notes**:
  - Comments mark some fields as “duplicated”; ownership/lifetime conventions must remain consistent with parent closures.
  - API shape passes many TLS knobs as positional args; easy to mis-order without wrapper helpers.

## `sources/base-system/sudo/logsrvd/tls_init.c`

- **Purpose**: Constructs/configures `SSL_CTX` with protocol floor, trust store, cert/key, cipher suites, and optional DH params; includes optional local cert chain verification.
- **Important symbols/config**:
  - Defaults: `DEFAULT_CIPHER_LST12 = "HIGH:!aNULL"`, `DEFAULT_CIPHER_LST13 = "TLS_AES_256_GCM_SHA384"`.
  - `init_tls_context()`: central initializer with one-time OpenSSL library init and TLS >=1.2 enforcement.
  - `init_tls_ciphersuites()`: apply configured cipher lists with fallback to defaults.
  - `verify_cert_chain()`: local cert-chain validation (when enabled and API support exists).
  - `set_dhparams()` / `set_dhparams_bio()`: optional DH parameter loading.
- **Dependencies**:
  - OpenSSL context/cert APIs, BIO/DH/EVP support.
  - Sudo logging/gettext helpers.
- **Integration role**: Shared TLS policy/config root consumed by `tls_client_setup` and relay-side TLS context paths.
- **Risks / edge cases**:
  - Older OpenSSL path explicitly notes TODO for full cert verification support.
  - Non-`set0` DH path documents a potential leak on config reload.
  - Cipher misconfiguration falls back to defaults, which may hide operator mistakes unless logs are monitored.
- **Study notes**:
  - Inspect where `verify_cert` is passed true/false in callers to understand trust posture.
  - Review compatibility branches (`HAVE_SSL_CTX_SET_MIN_PROTO_VERSION`, `HAVE_SSL_CTX_SET_CIPHERSUITES`) for platform variance.

