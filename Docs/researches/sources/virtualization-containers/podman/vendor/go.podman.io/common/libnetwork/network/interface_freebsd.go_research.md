# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/network/interface_freebsd.go

Source group: `group-035606-fcb61362b207`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/network/interface.go`

**Purpose**
- Defines backend selection and initialization entrypoints for libnetwork on `linux || freebsd`.
- Enforces that only `netavark` is accepted as network backend.

**Important symbols / configuration**
- `NetworkBackend(store, conf, syslog)`:
  - Reads `conf.Network.NetworkBackend`.
  - Accepts empty (default) or `types.Netavark`; rejects anything else with explicit error.
  - Returns `(types.Netavark, types.ContainerNetwork, error)`.
- `netavarkBackendFromConf(...)`:
  - Locates helper binaries via `conf.FindHelperBinary`:
    - Required: `netavark`
    - Optional: `aardvark-dns` (error ignored)
  - Resolves `NetworkConfigDir` from config or fallback.
  - Chooses run dir:
    - rootful: constant `netavarkRunDir`
    - rootless: `filepath.Join(store.RunRoot(), "networks")`
  - Constructs backend via `netavark.NewNetworkInterface(&netavark.InitConfig{...})`.
- `getDefaultNetavarkConfigDir(store)`:
  - rootful: constant `netavarkConfigDir`
  - rootless: `filepath.Join(store.GraphRoot(), "networks")`

**Dependencies**
- Internal packages: `netavark`, `types`, `config`.
- Storage/runtime context: `storage.Store`, `unshare.IsRootless()`.
- Stdlib: `fmt`, `filepath`.

**Integration role**
- This is the adapter layer between Podman/common config/storage state and the concrete netavark implementation.
- Centralizes backend policy (single-backend support) and rootful/rootless path decisions.

**Risks / edge cases**
- Misconfigured `NetworkBackend` causes hard failure (only netavark allowed).
- Missing `netavark` binary is fatal; missing `aardvark-dns` is tolerated (DNS-related behavior likely degraded elsewhere).
- Rootful/rootless path split is critical; incorrect root mode detection could cause shared-state/IPAM conflicts.
- Default path derivation depends on `RunRoot`/`GraphRoot` correctness.

**Study notes**
- Key design intent: shared network namespace in rootful mode requires shared run/config locations; rootless mode isolates per-instance state.
- Follow-up reading target: `netavark.InitConfig` consumer to confirm behavior when `AardvarkBinary` is empty.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/network/interface_freebsd.go`

**Purpose**
- FreeBSD-specific constants for rootful netavark config/run directories.

**Important symbols / configuration**
- `netavarkConfigDir = "/usr/local/etc/containers/networks"`
- `netavarkRunDir = "/var/run/containers/networks"`

**Dependencies**
- No imports; consumed by `interface.go` through same package-level constants.

**Integration role**
- Supplies OS-specific defaults selected at compile time for FreeBSD builds.

**Risks / edge cases**
- Path assumptions are distro/layout-specific; nonstandard FreeBSD packaging may require explicit config override.

**Study notes**
- Confirms platform divergence only in default paths, not backend logic.

---

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/network/interface_linux.go`

**Purpose**
- Linux-specific constants for rootful netavark config/run directories.

**Important symbols / configuration**
- `netavarkConfigDir = "/etc/containers/networks"`
- `netavarkRunDir = "/run/containers/networks"`

**Dependencies**
- No imports; constants are used by shared logic in `interface.go`.

**Integration role**
- Compile-time Linux path provider for backend initialization defaults.

**Risks / edge cases**
- Systems with altered runtime dir conventions may need config override to avoid mismatched state locations.

**Study notes**
- Matches common Linux container filesystem conventions; pairs with rootless overrides in shared logic.

