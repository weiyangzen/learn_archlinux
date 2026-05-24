# Research: sources/virtualization-containers/containerd/plugins/services/introspection/pidns_others.go

Source group: `group-028593-69892c23c8d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/services/introspection/local.go`

- **Purpose**
  - Implements the local introspection service (`Local`) for containerd: plugin listing/filtering, server identity/status, warnings/deprecations, and per-plugin extra info.
  - Registers itself as a `ServicePlugin` (`services.IntrospectionService`) and depends on `WarningPlugin`.

- **Important symbols / configuration**
  - `init()` plugin registration: wires `Local` with plugin set, root dir (`plugins.PropertyRootDir`), warning service (`plugins.DeprecationsPlugin`).
  - `Local` fields:
    - `root`: filesystem location for persisted daemon UUID (`<root>/uuid`).
    - `plugins`: runtime plugin registry (`*plugin.Set`).
    - `pluginCache`: cached protobuf plugin list.
    - `warningClient`: source of deprecation warnings.
    - `mu`: mutex guarding root/cache/uuid reads-writes.
  - `Plugins(...)`: parses filter expressions (`filters.ParseAll`), filters via `adaptPlugin`.
  - `Server(...)`: returns UUID, PID, Linux PID namespace inode (`statPIDNS`), and deprecation warnings.
  - `PluginInfo(...)`: fetches plugin, optionally calls plugin instance `PluginInfo(ctx, options)` if supported, marshals `Extra` via `typeurl`.
  - Conversion helpers: `pluginToPB`, `pluginsToPB`, `warningsPB`.

- **Dependencies**
  - Containerd internals: plugin registry/set APIs, `introspection.Service`, warning service, filters, protobuf helpers.
  - gRPC/proto status mapping: `errgrpc`, `status`, `rpc.Status`.
  - UUID persistence: `github.com/google/uuid`, `os`, `filepath`.
  - Type-any marshalling: `github.com/containerd/typeurl/v2`.

- **Integration role**
  - Core in-process introspection backend used by gRPC layer (`service.go`).
  - Bridges runtime plugin metadata/errors into API protobuf structures.
  - Exposes optional plugin-specific extension data without hard-coding plugin types.

- **Risks / caveats**
  - `pluginCache` invalidation only checks plugin count; metadata changes without count change can leave stale cache.
  - UUID file write uses mode `0666` (subject to umask); may be broader than expected.
  - `adaptPlugin` does not support filtering for `platforms`/`capabilities` (explicit TODOs).
  - `PluginInfo` option handling depends on plugin-specific typeurl compatibility; runtime errors returned if mismatch.

- **Study notes**
  - Error semantics are intentionally normalized with `errdefs` + `errgrpc`.
  - This file is the main reference for how containerd translates plugin runtime state into public introspection API.

---

### `sources/virtualization-containers/containerd/plugins/services/introspection/pidns_linux.go`

- **Purpose**
  - Linux-only helper to derive PID namespace identity by reading inode of `/proc/<pid>/ns/pid`.

- **Important symbols / configuration**
  - `statPIDNS(pid int) (uint64, error)`:
    - `os.Stat` on proc namespace path.
    - Casts `FileInfo.Sys()` to `*syscall.Stat_t`.
    - Returns `Ino` as namespace identifier.

- **Dependencies**
  - Linux procfs layout and syscall stat struct.

- **Integration role**
  - Used by `Local.Server()` to populate `ServerResponse.Pidns` on Linux.

- **Risks / caveats**
  - Fails if `/proc` unavailable/restricted or stat type assertion fails.
  - Inode is a practical namespace key but Linux-specific implementation detail.

- **Study notes**
  - Build-separated with `pidns_others.go` to keep cross-platform compile behavior clean.

---

### `sources/virtualization-containers/containerd/plugins/services/introspection/pidns_others.go`

- **Purpose**
  - Non-Linux stub for `statPIDNS` (build tag `!linux`).

- **Important symbols / configuration**
  - `statPIDNS(pid int) (uint64, error)` returns `(0, nil)`.

- **Dependencies**
  - None beyond build constraints.

- **Integration role**
  - Provides API-compatible fallback so `Local.Server()` can call `statPIDNS` cross-platform without conditionals in callers.

- **Risks / caveats**
  - `Pidns` is always zero off Linux; consumers must not assume non-zero namespace ID portability.

- **Study notes**
  - Intentional no-op behavior simplifies platform abstraction and avoids fake namespace semantics.

---

### `sources/virtualization-containers/containerd/plugins/services/introspection/service.go`

- **Purpose**
  - gRPC transport adapter for introspection: registers `api.IntrospectionServer` and forwards calls to local service.

- **Important symbols / configuration**
  - `init()` registers `GRPCPlugin` `"introspection"` requiring `ServicePlugin`.
  - During init, retrieves `services.IntrospectionService`, asserts `*Local`, and updates root dir via `UpdateLocal(...)`.
  - `server` struct: wraps `local introspection.Service` and embeds `UnimplementedIntrospectionServer`.
  - RPC handlers:
    - `Plugins`: forwards filters.
    - `Server`: forwards empty request.
    - `PluginInfo`: unmarshals `req.Options` via `typeurl.UnmarshalAny`, forwards to local service.
  - All handler errors converted with `errgrpc.ToGRPC`.

- **Dependencies**
  - Containerd plugin framework and introspection service interface.
  - Generated introspection API protobuf/gRPC types.
  - Typeurl for dynamic options payload.

- **Integration role**
  - Public RPC boundary for introspection, decoupling transport from local logic.
  - Ensures consistent error mapping and option decoding before entering core service.

- **Risks / caveats**
  - Hard type assertion to `*Local` couples gRPC plugin init to this concrete implementation.
  - Invalid `PluginInfoRequest.Options` payload fails early with unmarshal error.

- **Study notes**
  - Clear layering: `service.go` is transport glue; `local.go` owns business logic and state.

