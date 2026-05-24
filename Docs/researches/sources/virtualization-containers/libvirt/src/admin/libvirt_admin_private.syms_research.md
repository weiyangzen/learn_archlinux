# Research: sources/virtualization-containers/libvirt/src/admin/libvirt_admin_private.syms

Source group: `group-029582-460b513b656c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/src/admin/admin_protocol.x`
- **Purpose:** XDR/RPC contract for libvirt admin channel between remote admin client code and daemon internals; explicitly marked private/unstable.
- **Important symbols/config:** `ADMIN_PROGRAM`, `ADMIN_PROTOCOL_VERSION`, `admin_procedure` enum (RPC IDs 1..20), bounded constants (`ADMIN_STRING_MAX`, list/param max counts), `admin_typed_param` union using `VIR_TYPED_PARAM_*` discriminators.
- **Dependencies:** `libvirt-admin.h` constants, `virxdrdefs.h`, rpcgen/gendispatch codegen flow.
- **Integration role:** Single source for generated `admin_protocol.[ch]` and client/server dispatch stubs; defines payload shapes used by both sides.
- **Risks:** Compatibility break risk (private protocol); hard-coded maxima can reject large payloads; procedure annotations (`@generate`) must stay aligned with actual implementation.
- **Study notes:** Track any new admin API by checking this enum + corresponding generated stubs first.

### `sources/virtualization-containers/libvirt/src/admin/admin_remote.c`
- **Purpose:** Client-side RPC transport/helpers for admin APIs (compiled via inclusion into `libvirt-admin.c`).
- **Important symbols/config:** `remoteAdminPriv` (`virNetClient`, `virNetClientProgram`, call `counter`), `callFull` unlock/relock pattern around `virNetClientProgramCall`, object mappers (`make/get_nonnull_server/client`), typed-param serialize/deserialize paths.
- **Dependencies:** `rpc/rpc.h`, `virtypedparam.h`, generated `admin_protocol.h` and `admin_client.h`, virNetClient async/close callback APIs.
- **Integration role:** Executes protocol calls for high-level public APIs (open/close, threadpool params, client info/limits, logging query, etc.).
- **Risks:** Concurrency correctness depends on lock discipline; lifecycle ordering in `remoteAdminPrivFree`/close callback is subtle; any mismatch in typed-param limits vs protocol constants can fail calls.
- **Study notes:** Read with generated `admin_client.h` to see full set of auto-generated per-procedure wrappers.

### `sources/virtualization-containers/libvirt/src/admin/admin_server.c`
- **Purpose:** Daemon-side business logic for admin operations on servers/clients/logging/limits/TLS reload.
- **Important symbols/config:** `adminServerGet/SetThreadPoolParameters`, `adminClientGetInfo`, `adminServerGet/SetClientLimits`, `adminServerUpdateTlsFiles`; strict `virTypedParamsValidate` keys for writable knobs.
- **Dependencies:** `virnetdaemon/virnetserver`, `viridentity`, `virtypedparam`, error/log infra.
- **Integration role:** Called by RPC dispatch layer to convert internal daemon state/actions into typed params and vice versa.
- **Risks:** Attribute availability is transport-dependent; typed numeric conversions rely on expected sizes; writable param whitelist must be kept consistent with docs/client expectations.
- **Study notes:** This file defines semantic policy (what can be read/changed), not wire encoding.

### `sources/virtualization-containers/libvirt/src/admin/admin_server.h`
- **Purpose:** Internal declarations for daemon admin handlers.
- **Important symbols/config:** Prototypes for connect/server/client operations used by dispatch.
- **Dependencies:** `rpc/virnetdaemon.h` and transitive server/client/typed-param types.
- **Integration role:** Contract between `admin_server_dispatch.c` and `admin_server.c`.
- **Risks:** Signature drift would break dispatch compile/runtime behavior.
- **Study notes:** Keep in sync when adding/removing protocol procedures with server-side handling.

### `sources/virtualization-containers/libvirt/src/admin/admin_server_dispatch.c`
- **Purpose:** RPC method handlers and per-admin-client private context/auth lifecycle.
- **Important symbols/config:** `daemonAdmClientPrivate`, `remoteAdmClientNew` UID gate (`geteuid()==clientuid`), dispatch fns (`adminDispatch*`), logging getters/setters, daemon timeout/shutdown helpers.
- **Dependencies:** generated protocol/stubs, `admin_server.h`, virNetServer/Daemon messaging, virTypedParam serialization, virLog.
- **Integration role:** Bridges wire-level request structs to server logic and maps errors into `virNetMessageError`.
- **Risks:** Auth model is strict local-UID matching; error-path ownership/unref correctness is critical; dispatch/protocol ID mismatches would be hard failures.
- **Study notes:** Generated `admin_server_dispatch_stubs.h` wires these static handlers to procedure table.

### `sources/virtualization-containers/libvirt/src/admin/admin_server_dispatch.h`
- **Purpose:** Exposes dispatch program tables and client private-data hooks to daemon setup code.
- **Important symbols/config:** `adminProcs[]`, `adminNProcs`, `remoteAdmClientNew/Free`, restart pre/post hooks.
- **Dependencies:** `virnetserverprogram.h`, `virnetserverclient.h`, generated `admin_protocol.h`.
- **Integration role:** Header-level glue for registering admin RPC program and client lifecycle callbacks.
- **Risks:** If generated stubs/table declarations change, this interface must remain aligned.
- **Study notes:** Minimal but central for daemon program registration.

### `sources/virtualization-containers/libvirt/src/admin/libvirt-admin.c`
- **Purpose:** Public libvirt-admin API implementation and connection lifecycle; wraps remote RPC calls.
- **Important symbols/config:** global init (`virAdmInitialize`), URI/socket resolution (`getSocketPath`), default URI selection (`LIBVIRT_ADMIN_DEFAULT_URI`, config `uri_default`, root/system vs user/session), public APIs `virAdm*`.
- **Dependencies:** core libvirt infra (`virerror`, `virlog`, `virconf`, `viruri`, `virobject`), and embedded `admin_remote.c`.
- **Integration role:** User-facing ABI entrypoints; validates args, dispatches errors, forwards to remote layer, manages object refs/callbacks.
- **Risks:** URI parsing/alias behavior can reject unknown params/schemes; callback/refcount lifecycle is non-trivial; embedding `admin_remote.c` increases coupling.
- **Study notes:** API doc comments here are authoritative for caller semantics and version introductions.

### `sources/virtualization-containers/libvirt/src/admin/libvirt-admin.conf`
- **Purpose:** Sample config for admin URI aliases and default URI.
- **Important symbols/config:** `uri_aliases`, `uri_default` (commented templates).
- **Dependencies:** Parsed by `virConfLoadConfig` in `virAdmConnectOpen`.
- **Integration role:** Runtime policy input for connection target resolution.
- **Risks:** Misconfigured aliases/defaults can silently redirect or fail connect attempts.
- **Study notes:** Environment variable `LIBVIRT_ADMIN_DEFAULT_URI` overrides config.

### `sources/virtualization-containers/libvirt/src/admin/libvirt_admin_private.syms`
- **Purpose:** Private symbol export list for `libvirt-admin` internal ABI.
- **Important symbols/config:** XDR functions from `admin_protocol.x`, internal datatype/callback helpers (`virAdmGetServer`, close-callback internals).
- **Dependencies:** Meson symbol generation pipeline.
- **Integration role:** Controls internal symbol visibility needed across build artifacts/plugins while keeping public ABI separate.
- **Risks:** Missing entry causes link/runtime failures for internal consumers; accidental exposure broadens unsupported ABI surface.
- **Study notes:** File is intended sorted; maintenance hygiene matters.

### `sources/virtualization-containers/libvirt/src/admin/libvirt_admin_public.syms`
- **Purpose:** Version-script map of supported public libvirt-admin ABI.
- **Important symbols/config:** Version blocks `LIBVIRT_ADMIN_2.0.0`, `3.0.0`, `8.6.0`, `11.2.0` with symbol introduction chronology.
- **Dependencies:** Linker version-script support and Meson sym merge step.
- **Integration role:** Enforces symbol versioning/backward compatibility guarantees.
- **Risks:** Wrong version assignment breaks runtime compatibility checks; omission hides API despite implementation.
- **Study notes:** New public API must be added in newest block with correct inheritance chain.

### `sources/virtualization-containers/libvirt/src/admin/meson.build`
- **Purpose:** Build orchestration for admin protocol generation, dispatch stub generation, symbols, and library integration.
- **Important symbols/config:** `rpcgen` targets for `admin_protocol.[ch]`, `gendispatch` targets (`admin_client.h`, `admin_server_dispatch_stubs.h`), symbol merge target, `WITH_REMOTE`-guarded `virt_admin_driver` static lib.
- **Dependencies:** `rpc_dep`, `sasl_dep`, `src_dep`, `xdr_dep`, helper generator programs (`rpcgen_prog`, `gendispatch_prog`, `meson_gen_sym_prog`).
- **Integration role:** Connects protocol spec to compilable sources and ensures symbol/version scripts are applied at link time.
- **Risks:** Codegen tool drift or target ordering issues can break builds; conditional `WITH_REMOTE` changes component availability.
- **Study notes:** Protocol changes require regen through these custom targets; this is the authoritative wiring point.

