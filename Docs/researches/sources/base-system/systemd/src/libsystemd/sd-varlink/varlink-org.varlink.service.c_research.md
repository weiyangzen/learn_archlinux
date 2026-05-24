# Research: sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-org.varlink.service.c

Source group: `group-008719-e89bdc32e63e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/test-varlink.c`

**Purpose**
- Comprehensive integration/behavior test suite for `sd-varlink` client/server state machine, JSON dispatch, fd-passing, sentinel behavior, fibers, overload handling, protocol upgrade, and directory fanout helpers.

**Important symbols/configuration**
- `OVERLOAD_CONNECTIONS 333`: tuned to stress listener/backlog without exhausting typical `RLIMIT_NOFILE`.
- Global test coordination: `n_done`, `block_write_fd`.
- Core test methods:
  - Request/response: `method_something`, `method_something_more`.
  - FD passing: `method_passfd`, `test_fd`.
  - Error mapping: `method_fail_with_errno`, `reply_ctrunc`, `reply_fiber_errno`.
  - Sentinel semantics: `method_with_error_sentinel`, `method_with_empty_sentinel`, `method_with_sentinel_but_reply`, plus fiber/oneway variants.
  - Upgrade path: `method_upgrade`, `method_upgrade_without_flag`, client fibers for normal/pipelined upgrade.
  - Bulk execute helper validation: `TEST(execute_directory)` using `varlink_execute_directory`.
- `DEFINE_TEST_MAIN(LOG_DEBUG)` enables test entry with debug logging.

**Dependencies**
- Public APIs: `sd-event`, `sd-future`, `sd-json`, `sd-varlink`.
- Internal/systemd helpers: memfd utils, fd/socket/path helpers, rm-rf, varlink utility wrappers, test macros.
- Kernel primitives: UNIX sockets, `socketpair`, `pipe2`, `shutdown`, `setrlimit/getrlimit`.

**Integration role**
- Acts as regression coverage for tricky protocol and transport edge cases:
  - multi-reply `more` flows,
  - strict invalid-parameter reporting,
  - local disconnect/timeout/system error shaping,
  - fiber post-callback behavior,
  - fd truncation (`MSG_CTRUNC`/`ENXIO`) normalization,
  - varlink-to-raw-socket upgrade correctness.

**Risks / fragile areas**
- Timing/state sensitivity: event loop ordering, deferred callbacks, oneway handling.
- Resource-limit manipulation (`RLIMIT_NOFILE`) is process-global during test.
- Heavy reliance on exact state/error conventions (`SD_VARLINK_ERROR_*`) can break with protocol/internal refactors.
- Overload test assumes specific backlog/descriptor dynamics; could be environment-sensitive.

**Study notes**
- Good map of intended semantics; use as executable spec when modifying `sd-varlink.c` state transitions.
- Sentinel + fiber tests clarify implicit contract: no explicit reply is valid only with sentinel or stashed ref/deferred reply.
- Upgrade tests document boundary between varlink framing and post-upgrade raw stream handling.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-idl-util.h`

**Purpose**
- Internal validation/query API for varlink IDL metadata and runtime payload checking.

**Important symbols/configuration**
- Name validators:
  - `varlink_idl_field_name_is_valid`
  - `varlink_idl_symbol_name_is_valid`
  - `varlink_idl_interface_name_is_valid`
  - `varlink_idl_qualified_symbol_name_is_valid`
- Interface consistency checker: `varlink_idl_consistent(...)`.
- Lookup helpers: `varlink_idl_find_symbol`, `varlink_idl_find_field`.
- Payload validators:
  - `varlink_idl_validate_method_call`
  - `varlink_idl_validate_method_reply`
  - `varlink_idl_validate_error`
  - optional bad-field output pointers for precise error reporting.

**Dependencies**
- `sd-varlink.h`, `sd-varlink-idl.h`, `sd-forward.h`.

**Integration role**
- Bridges static IDL definitions and dynamic JSON payload checks, likely used to generate `InvalidParameter`-style protocol errors consistently.

**Risks / fragile areas**
- Header-only view: validation strictness (unknown fields, flags interplay) is implementation-defined elsewhere.
- ABI coupling to `sd_varlink_symbol`/`sd_varlink_field` layouts.

**Study notes**
- Central surface for schema enforcement; inspect implementation when debugging parameter-validation regressions.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-internal.h`

**Purpose**
- Core internal data model/state definitions for varlink connections and servers.

**Important symbols/configuration**
- `VarlinkState` enum: full client/server lifecycle plus disconnect/timeout/failure paths.
- Macros:
  - `VARLINK_STATE_IS_ALIVE(state)`: operational liveness predicate.
  - `VARLINK_STATE_WANTS_REPLY(state)`: whether server-side call expects reply.
- `sd_varlink` internals:
  - state, server backpointer, transport `JsonStream`, pending counters, protocol-upgrade marker, callback slots, current/previous message+fd bundles, sentinel, userdata, event sources, peer exec pidref.
- `sd_varlink_server` internals:
  - method/fiber/interface/symbol hashmaps, callbacks, event binding, connection accounting (`connections_max`, per-UID limits), metadata strings.
- `VarlinkServerSocket` list node for listening sockets.

**Dependencies**
- `json-stream.h`, list/hashmap infra, `pidref`, `sd-forward`.

**Integration role**
- Defines contract between high-level protocol engine (`sd-varlink.c`) and transport/event/socket layers; all major behavior hinges on these states/fields.

**Risks / fragile areas**
- State-machine complexity; invalid transitions can produce silent disconnects or stuck pending states.
- Multiple fd arrays (`pushed_fds`, `previous_fds`) and sentinel interactions are easy to mishandle.
- Connection/accounting hashmaps and limits must stay consistent under async disconnect.

**Study notes**
- Keep this enum/macro set synchronized with tests in `test-varlink.c`; many tests assert behavior rooted in these states.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-io.systemd.c`

**Purpose**
- Declares systemd-local varlink interface `io.systemd` and error symbols used by library/runtime.

**Important symbols/configuration**
- Local-only synthesized errors: `Disconnected`, `TimedOut`, `Protocol`.
- Wire-visible generic system error: `System` with nullable fields:
  - `origin`
  - `errnoName`
  - `errno`
- `SD_VARLINK_DEFINE_INTERFACE(io_systemd, "io.systemd", ...)` exports symbol set.

**Dependencies**
- Generated/IDL macro layer from `varlink-io.systemd.h`/`sd-varlink-idl.h`.

**Integration role**
- Standardizes error vocabulary for transport/runtime failures and errno propagation (`SD_VARLINK_ERROR_SYSTEM` seen in tests/utils).

**Risks / fragile areas**
- Schema compatibility: changing fields/names impacts error decoding (`sd_varlink_error_to_errno` callers).

**Study notes**
- Acts as canonical definition for system-level failures across varlink users in systemd.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-io.systemd.h`

**Purpose**
- Public declaration hook for `io.systemd` interface descriptor.

**Important symbols/configuration**
- `extern const sd_varlink_interface vl_interface_io_systemd;`

**Dependencies**
- `sd-varlink-idl.h`.

**Integration role**
- Allows other units to register/reference the `io.systemd` interface object.

**Risks / fragile areas**
- Minimal; mostly linkage contract.

**Study notes**
- Companion header to the macro-defined interface body in `.c`.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-org.varlink.service.c`

**Purpose**
- Defines standard Varlink service interface `org.varlink.service` per varlink spec.

**Important symbols/configuration**
- Methods:
  - `GetInfo` (vendor/product/version/url/interfaces)
  - `GetInterfaceDescription` (input `interface`, output `description`)
- Errors:
  - `InterfaceNotFound`
  - `MethodNotFound`
  - `MethodNotImplemented`
  - `InvalidParameter`
  - `PermissionDenied`
  - `ExpectedMore`
- Assembled into `SD_VARLINK_DEFINE_INTERFACE(org_varlink_service, "org.varlink.service", ...)`.

**Dependencies**
- `varlink-org.varlink.service.h` + IDL macros.

**Integration role**
- Provides baseline introspection/error semantics expected from compliant varlink services; used implicitly by dispatch/error handling paths.

**Risks / fragile areas**
- Error naming/field schema must remain spec-compatible; clients may hardcode these identifiers.

**Study notes**
- Useful reference when evaluating library behavior for unknown method/interface and invalid argument cases.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-org.varlink.service.h`

**Purpose**
- Exposes interface object declaration for `org.varlink.service`.

**Important symbols/configuration**
- `extern const sd_varlink_interface vl_interface_org_varlink_service;`

**Dependencies**
- `sd-varlink-idl.h`.

**Integration role**
- Enables registration/reuse of the standard service interface metadata.

**Risks / fragile areas**
- Minimal; declaration-only.

**Study notes**
- Direct counterpart to `.c` interface definition.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-util.c`

**Purpose**
- Utility layer around `sd-varlink` for logging-friendly calls, peer identity extraction, multi-client fanout replies, server construction defaults, privilege checks, and directory-wide method execution.

**Important symbols/configuration**
- `varlink_get_peer_pidref`: prefers `SO_PEERPIDFD`; falls back to PID (returns `1` secure pidfd, `0` insecure fallback).
- Call wrappers:
  - `varlink_call_and_log`
  - `varlink_callb_and_log`
  - convert remote/system errors via `sd_varlink_error_to_errno`.
- Multi-connection helpers:
  - `varlink_many_notify(_b)`
  - `varlink_many_reply`
  - `varlink_many_error`
- Server defaults:
  - `varlink_set_info_systemd` sets vendor/product/version/url.
  - `varlink_server_new` enforces `SD_VARLINK_SERVER_FD_PASSING_INPUT_STRICT`.
- Access gate: `varlink_check_privileged_peer` (UID 0 required).
- Hash ops: `varlink_hash_ops` with `sd_varlink_unref` destructor.
- Directory dispatch:
  - `VARLINK_EXECUTE_SOCKETS_MAX 255`.
  - `varlink_execute_directory(...)` scans socket files, connects nonblocking, attaches temporary event loop, invokes/observes method, runs until idle/finished, returns contacted socket count.

**Dependencies**
- Event loop (`sd-event`), varlink/json APIs, fd/socket/path/readdir/set utilities, logging/version helpers, internal varlink structures.

**Integration role**
- Shared convenience/runtime glue for higher-level systemd services using varlink hooks and broadcast-style RPC.

**Risks / fragile areas**
- `varlink_execute_directory` partial-failure policy: skips connect failures but hard-fails on many setup errors.
- Socket cap (255) silently skips extras (debug log only).
- Idle-finish logic depends on accurate `sd_varlink_is_idle` and connection closure semantics.
- Privilege check only UID-based; no finer-grained policy here.

**Study notes**
- `varlink_execute_directory` is key for hook-directory patterns; tests in `test-varlink.c` validate nominal/missing/empty directory behavior.
- Return semantics in `varlink_get_peer_pidref` are intentionally tri-state; callers must not treat `0` as hard failure.

---

### FILE: `sources/base-system/systemd/src/libsystemd/sd-varlink/varlink-util.h`

**Purpose**
- Public/internal header for varlink utility helpers and convenience macros.

**Important symbols/configuration**
- Declares all helpers implemented in `varlink-util.c`.
- Macros:
  - `varlink_callbo_and_log(...)`
  - `varlink_many_notifybo(...)`
  - `varlink_server_bind_fiber_many(...)` varargs terminator wrapper.
- Exposes `extern const struct hash_ops varlink_hash_ops`.
- Declares `varlink_execute_directory(...)` API.

**Dependencies**
- `sd-varlink.h`, `sd-forward.h`.

**Integration role**
- Stable include surface for consumers needing common varlink patterns without duplicating boilerplate.

**Risks / fragile areas**
- Varargs macro misuse can be subtle; relies on correct JSON builder token usage and NULL termination in fiber bind-many wrapper.

**Study notes**
- Keep header in sync with utility behavior and error conventions, especially around logging wrappers and directory execution contract.

