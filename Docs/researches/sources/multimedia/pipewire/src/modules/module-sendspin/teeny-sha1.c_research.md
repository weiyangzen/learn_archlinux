# Research: sources/multimedia/pipewire/src/modules/module-sendspin/teeny-sha1.c

Source group: `group-025645-abbecb4bf81d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/src/modules/module-sendspin/regress.h`
- **Purpose**: Header-only incremental linear regression helper (`y = a*x + b`) with a warm-up phase and then fixed smoothing window behavior.
- **Important symbols/config**
  - `struct spa_regress`: state (`meanX`, `meanY`, `varX`, `covXY`, sample counters `n`, `m`, and precomputed `a=1.0/m`).
  - `spa_regress_init(r, m)`: zeroes state, sets effective window parameter `m`.
  - `spa_regress_update(r, x, y)`: updates running means/variance/covariance.
  - `spa_regress_get(r, &a, &b)`: computes slope/intercept from current moments.
  - `spa_regress_calc_y/calc_x`: forward/inverse prediction helpers.
- **Dependencies**: standard C math on `double`, `uint32_t`, and `memset` (implies `<string.h>` must be available at include site).
- **Integration role**: lightweight estimator likely used for timing/drift mapping in sendspin without external math libs.
- **Risks**
  - Division by zero in `spa_regress_get` when `varX == 0`.
  - `m == 0` causes `1.0/m` in init.
  - No NaN/Inf guarding.
- **Study notes**: Update rule is exponential-style once `n >= m`, but warm-up uses varying `a`; verify intended statistical behavior vs true sliding-window regression.

---

### `sources/multimedia/pipewire/src/modules/module-sendspin/sendspin.h`
- **Purpose**: Public constants for sendspin service discovery/network defaults.
- **Important symbols/config**
  - Service types: `PW_SENDSPIN_SERVER_SERVICE_TYPE` (`_sendspin-server._tcp`), `PW_SENDSPIN_CLIENT_SERVICE_TYPE` (`_sendspin._tcp`).
  - Default ports: server `8927`, client `8928`.
  - Default path: `"/sendspin"`.
- **Dependencies**: includes PipeWire core header (`<pipewire/pipewire.h>`), C/C++ compatibility guards.
- **Integration role**: shared config contract between publisher/client modules and discovery/connection code.
- **Risks**: hardcoded ports/path can conflict with deployment expectations if not overridden in higher-level config.
- **Study notes**: This file is declarative only; behavior comes from modules consuming these constants.

---

### `sources/multimedia/pipewire/src/modules/module-sendspin/teeny-sha1.c`
- **Purpose**: Embedded SHA-1 implementation (`sha1digest`) used to hash arbitrary bytes and optionally output hex.
- **Important symbols/config**
  - `sha1digest(uint8_t *digest, char *hexdigest, const uint8_t *data, size_t databytes)`.
  - Internal constants/round functions follow standard SHA-1 schedule.
  - Allows either binary output (`20` bytes) or hex output (`41` bytes incl NUL), or both.
- **Dependencies**: `stdio.h`, `stdint.h`, `stdlib.h`, `string.h`; no external crypto library.
- **Integration role**: in websocket handshake, computes SHA-1 of `Sec-WebSocket-Key + GUID` before Base64.
- **Risks**
  - SHA-1 is cryptographically weak for general security; acceptable here because WebSocket protocol mandates it for handshake compatibility.
  - Static inline in `.c` include pattern may duplicate code if reused broadly.
- **Study notes**: This is vendored third-party code path; check license alignment (MIT noted) and watch for endianness/overflow assumptions if porting.

---

### `sources/multimedia/pipewire/src/modules/module-sendspin/websocket.c`
- **Purpose**: Event-loop-based WebSocket client/server implementation for PipeWire module use, including HTTP upgrade, framing, send/receive queues, and connection lifecycle.
- **Important symbols/config**
  - Core types: `struct pw_websocket`, `struct pw_websocket_connection`, internal `struct server`, queued `struct message`.
  - Lifecycle APIs implemented: `pw_websocket_new/destroy`, `pw_websocket_listen/connect/cancel`, connection send/disconnect/destroy.
  - I/O state machine:
    - `receiver_expect()` configures expected bytes and callback.
    - `receive_http_request()` parses server-side upgrade request.
    - `receive_http_reply()` parses client-side upgrade reply.
    - `receive_websocket()` parses frames, unmasks payload, handles `PING/PONG/CLOSE`.
  - Handshake helpers:
    - `make_accept()` = SHA-1 + Base64 over key+GUID.
    - `connection_upgraded_send()` emits `101 Switching Protocols`.
  - Output queue/pending replies:
    - `queue_message()`, `flush_output()`, `find_pending()`.
- **Dependencies**
  - POSIX sockets (`accept4`, `connect`, `send`, `read`, `setsockopt`, etc.).
  - PipeWire/SPA infra: loops, hooks, arrays, lists, overflow helpers, logging.
  - Local deps: `teeny-sha1.c`, `network-utils.h`, RAOP `base64.h`.
- **Integration role**: transport substrate for module-sendspin signaling/control over WebSocket with both active (client) and passive (listener) modes.
- **Risks**
  - HTTP parser is minimal and permissive; no comprehensive header validation.
  - Frame handling appears single-frame oriented (no explicit continuation/fragment reassembly).
  - `strncpy(conn->key, ...)` may silently truncate malformed key; validation is limited.
  - Potential protocol edge cases around large payloads/partial reads rely on custom state machine correctness.
  - `MAX_CONNECTIONS` fixed at `64`.
- **Study notes**: Good file to trace end-to-end flow: `pw_websocket_connect` -> `handle_connect` -> `receive_http_reply` -> `complete_upgrade` and server mirror via `on_server_connect` -> `receive_http_request`.

---

### `sources/multimedia/pipewire/src/modules/module-sendspin/websocket.h`
- **Purpose**: Public interface for the websocket subsystem used by module-sendspin.
- **Important symbols/config**
  - Opaque handles: `struct pw_websocket`, `struct pw_websocket_connection`.
  - Opcode constants: `TEXT`, `BINARY`, `CLOSE`, `PING`, `PONG`.
  - Event vtables:
    - `pw_websocket_connection_events` (`destroy`, `error`, `disconnected`, `message`).
    - `pw_websocket_events` (`destroy`, `connected`).
  - APIs for create/destroy, listener registration, connect/listen/cancel, send helpers, address query, disconnect.
- **Dependencies**: PipeWire headers, socket/iovec related types expected from include chain, C++ extern guards.
- **Integration role**: stable boundary between websocket implementation and higher-level sendspin logic.
- **Risks**: version macros are `0`; ABI evolution must be managed carefully in callers.
- **Study notes**: Pair this header with `websocket.c` for event contract expectations (especially when `connected` fires and when `error` vs `disconnected` are emitted).

