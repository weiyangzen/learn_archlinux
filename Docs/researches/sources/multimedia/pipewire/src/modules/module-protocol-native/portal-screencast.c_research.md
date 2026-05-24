# Research: sources/multimedia/pipewire/src/modules/module-protocol-native/portal-screencast.c

Source group: `group-025637-999ef5873daf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/pipewire/src/modules/module-protocol-native/connection.c`

- **Purpose**: Implements low-level native protocol transport over a socket: message framing, buffering, FD passing (`SCM_RIGHTS`), protocol version handling, and re-entrant-safe receive semantics.
- **Important symbols/configuration**:
  - Limits: `MAX_BUFFER_SIZE` (32 KiB growth quantum), `MAX_FDS` (1024), `MAX_FDS_MSG` (28 per sendmsg batch).
  - Header versions: `HDR_SIZE_V0` (8), `HDR_SIZE` (16), runtime `impl->version` auto-detected in `prepare_packet()`.
  - Core APIs: `*_begin/end/flush/get_next/add_fd/get_fd/enter/leave/get_footer`.
  - Reentry machinery: `reenter_stack`, `pending_reentering`, `ensure_stack_level()`.
- **Dependencies**:
  - POSIX socket syscalls (`recvmsg/sendmsg`, ancillary data).
  - SPA POD builder/parser utilities and PipeWire hook/event system.
  - `get_first_pod_from_data()` from `defs.h` for footer extraction.
- **Integration role**: This is the transport backbone used by higher protocol marshal/demarshal layers; emits listener events (`start`, `need_flush`, `error`, `destroy`) to drive upper-layer protocol state.
- **Risks**:
  - Memory/FD lifecycle complexity (partial flushes, duplicated FDs, buffer realloc path) is correctness-critical.
  - Reentry stack logic is subtle; misuse of `enter/leave` can cause stale-buffer assumptions.
  - Header/FD count mismatch is guarded (`-EPROTO`), but this remains a key attack/corruption boundary.
- **Study notes**:
  - Trace handshake path in `prepare_packet()` (id=0/opcode=1) to understand version switches.
  - Follow one full TX/RX cycle: `begin -> add_fd -> end -> flush` and `get_next -> get_fd`.
  - Reentry correctness is validated by `test-connection.c::test_reentering`.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/connection.h`

- **Purpose**: Public interface for native protocol connection object and event callbacks.
- **Important symbols/configuration**:
  - Limits exposed for parser safety: `MAX_DICT`, `MAX_PARAM_INFO`, `MAX_PERMISSIONS`.
  - Event vtable: `pw_protocol_native_connection_events` (`destroy`, `error`, `need_flush`, `start`).
  - API surface for lifecycle, RX/TX, FD mapping, reentry, footer retrieval.
- **Dependencies**:
  - SPA hook/defs and `pipewire/extensions/protocol-native.h` message types.
- **Integration role**: Contract between transport implementation (`connection.c`) and protocol/object marshalling layer (`protocol-native.c` and related code).
- **Risks**:
  - Callers must respect ownership/timing of returned message data, especially around reentry.
- **Study notes**:
  - Treat this as the minimal API map before diving into implementation internals.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/defs.h`

- **Purpose**: Shared declarations for connection helpers and transport endpoint connectors.
- **Important symbols/configuration**:
  - Connector entry points: `pw_protocol_native_connect_local_socket()`, `..._portal_screencast()`.
  - `get_first_pod_from_data()` validates/locates POD at offset with alignment and bounds checks.
- **Dependencies**:
  - SPA macros/types (`SPA_ROUND_DOWN_N`, `SPA_POD_BODY_SIZE`, `SPA_PTROFF`).
- **Integration role**: Utility boundary used by connection/footer parsing and client connect paths.
- **Risks**:
  - POD size/offset validation here is safety-critical for footer parsing.
- **Study notes**:
  - Cross-check callers (`connection_get_footer`) to understand expected data layout.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/local-socket.c`

- **Purpose**: Implements client connection strategy for native protocol over local Unix sockets.
- **Important symbols/configuration**:
  - Remote name resolution order: `PIPEWIRE_REMOTE` env -> props `PW_KEY_REMOTE_NAME` -> `PW_DEFAULT_REMOTE`.
  - Runtime dir resolution: `PIPEWIRE_RUNTIME_DIR` -> `XDG_RUNTIME_DIR` -> `USERPROFILE`; fallback system dir `/run/pipewire`.
  - Supports manager-intention suffixing (`-manager`) and JSON array remote lists.
- **Dependencies**:
  - Unix domain sockets, PipeWire protocol client API (`pw_protocol_client_connect_fd`), SPA JSON parser.
- **Integration role**: Front-door transport bootstrap for clients before connection framing code takes over.
- **Risks**:
  - Path length (`sun_path`) constraints, abstract socket handling (`@` -> `\0`), environment-dependent behavior.
  - Async connect handling relies on protocol client layer semantics.
- **Study notes**:
  - Read `try_connect_name()` as policy logic and `try_connect()` as syscall logic.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/portal-screencast.c`

- **Purpose**: Stub for portal screencast transport connect path.
- **Important symbols/configuration**:
  - `pw_protocol_native_connect_portal_screencast()` currently returns `-ENOTSUP`.
- **Dependencies**:
  - PipeWire protocol client types only.
- **Integration role**: Placeholder extension point for non-local-socket connection mode.
- **Risks**:
  - Callers must handle unsupported path gracefully.
- **Study notes**:
  - No current implementation details to analyze beyond API contract.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/protocol-footer.c`

- **Purpose**: Marshals/demarshals protocol “footer” metadata (currently generation counters) independent of object-specific payloads.
- **Important symbols/configuration**:
  - `footer_builder` helper encapsulates optional footer struct emission.
  - Opcodes: `FOOTER_CORE_OPCODE_GENERATION`, `FOOTER_CLIENT_OPCODE_GENERATION`.
  - Demarshal tables: `footer_core_demarshal[]`, `footer_client_demarshal[]`.
- **Dependencies**:
  - SPA POD builder/parser, PipeWire core/private structs (`pw_core`, `pw_impl_client`).
- **Integration role**: Adds low-frequency state sync (registry generation tracking) to message tail, consumed via footer dispatch logic elsewhere.
- **Risks**:
  - Footer format evolution must stay backward-compatible with version gating in transport.
- **Study notes**:
  - Pair this with `connection_get_footer()` to see how footer POD is discovered on receive.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/protocol-footer.h`

- **Purpose**: Declares footer opcode enums, global state structs, demarshal contract, and marshal entry points.
- **Important symbols/configuration**:
  - Separate core/client opcode spaces and demarshal table externs.
  - State carriers: `footer_core_global_state` (`last_recv_generation`), empty `footer_client_global_state`.
- **Dependencies**:
  - SPA parser type and PipeWire core/client types via function signatures.
- **Integration role**: Shared protocol metadata schema between producer and consumer units.
- **Risks**:
  - Enum/table size coupling (`*_OPCODE_LAST`) must remain synchronized with array definitions.
- **Study notes**:
  - Header is compact; treat as map for `protocol-footer.c`.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/protocol-native.c`

- **Purpose**: Main native protocol binding layer: per-interface method/event marshalling and demarshalling between SPA POD wire format and PipeWire object APIs.
- **Important symbols/configuration**:
  - Serialization helpers/macros: `push_dict`, `parse_dict*`, `push_params`, `parse_params_struct`, `parse_permissions_struct`.
  - Hard parse caps from `connection.h`: `MAX_DICT`, `MAX_PARAM_INFO`, `MAX_PERMISSIONS`.
  - Interface marshal registries for Core/Registry/Module/Factory/Device/Node/Port/Client/Link/SecurityContext.
  - Permission checks embedded in demarshal tables (e.g., `PW_PERM_W` on mutating methods).
- **Dependencies**:
  - SPA POD builder/parser/result APIs, PipeWire impl/proxy/resource/protocol/security-context APIs.
  - Transport APIs from `connection.h` indirectly via `pw_protocol_native_begin_*`/`end_*` helpers.
- **Integration role**: Central codec/dispatch table for the native protocol module; `pw_protocol_native_init()` registers all interface marshals into protocol core.
- **Risks**:
  - Very large manual marshal/demarshal surface; drift between method/event signatures and POD schema is a maintenance risk.
  - Extensive stack allocation via `alloca` on parsed counts (guarded by max constants, but still sensitive).
  - Backward-compat signaling patterns (`bound_id` + `bound_props`) rely on careful dual notification behavior.
- **Study notes**:
  - Best read by interface blocks (Core -> Registry -> others), not top-to-bottom.
  - Track one interface end-to-end (e.g., Device) to learn pattern reuse.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/security-context.c`

- **Purpose**: Implements server-side `SecurityContext` global and method handling for creating FD-backed security-context servers.
- **Important symbols/configuration**:
  - `security_context_create()` validates caller protocol/client state, rejects nested security context (`PW_KEY_SEC_ENGINE`), and calls `pw_protocol_add_fd_server(...)`.
  - Global lifecycle: `protocol_native_security_context_init/free`, `global_bind`, `global_free`.
  - Resource wiring: resource events + object listener bound to `pw_security_context_methods`.
- **Dependencies**:
  - PipeWire impl/private/global/resource APIs and security-context extension headers.
- **Integration role**: Extends protocol-native module with privileged control-plane object for secure connection setup.
- **Risks**:
  - Security-sensitive checks (current client identity/protocol, nested-context prohibition) are critical policy boundaries.
  - Error propagation uses resource errors; callers must consume protocol errors correctly.
- **Study notes**:
  - Focus on `security_context_create()` guard clauses and how globals/resources are registered.

---

## `sources/multimedia/pipewire/src/modules/module-protocol-native/test-connection.c`

- **Purpose**: Unit/integration-style tests for connection transport behavior over `socketpair`.
- **Important symbols/configuration**:
  - Coverage areas:
    - Basic lifecycle (`test_create`).
    - Normal write/read + FD transfer (`test_read_write`).
    - Reentry buffer safety (`test_reentering`).
    - Spoofed FD-count rejection (`test_spoofed_fds`, expects `-EPROTO`).
- **Dependencies**:
  - PipeWire main loop/context, SPA POD tools, Unix sockets, `connection.h`.
- **Integration role**: Regression safety net for transport invariants, especially protocol parsing and FD safety boundaries.
- **Risks**:
  - Tests are behavior-focused and may miss timing/race issues under real nonblocking event loops.
- **Study notes**:
  - `test_spoofed_fds` is especially useful to understand the security check added in `prepare_packet()` (`msg.n_fds + fds_offset <= n_fds`).

