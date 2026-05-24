# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/network/interface_freebsd.go

Source group: `group-027900-8af3aa7f57a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/network/interface.go`

**Purpose**
- Entry point for selecting and constructing the container networking backend on Linux/FreeBSD.
- Enforces a single supported backend (`netavark`) and wires runtime/config paths plus helper binaries into a `ContainerNetwork` implementation.

**Important symbols / configuration**
- `NetworkBackend(store, conf, syslog)`:
  - Reads `conf.Network.NetworkBackend`.
  - Accepts empty or `types.Netavark`; rejects anything else with explicit error.
  - Returns `(types.Netavark, netInterface, nil)` on success.
- `netavarkBackendFromConf(...)`:
  - Resolves helper binaries via `conf.FindHelperBinary`:
    - Required: `netavark` (`netavarkBinary`)
    - Optional: `aardvark-dns` (`aardvarkBinary`, error ignored)
  - Resolves network config dir:
    - Uses `conf.Network.NetworkConfigDir` if set.
    - Else uses `getDefaultNetavarkConfigDir(store)`.
  - Resolves run dir:
    - Rootful: constant `netavarkRunDir`
    - Rootless: `filepath.Join(store.RunRoot(), "networks")`
  - Builds backend via `netavark.NewNetworkInterface(&netavark.InitConfig{...})`.
- `getDefaultNetavarkConfigDir(store)`:
  - Rootful: `netavarkConfigDir` constant (OS-specific file)
  - Rootless: `filepath.Join(store.GraphRoot(), "networks")`

**Dependencies**
- Internal packages: `netavark`, `types`, `config`.
- Storage/runtime context: `go.podman.io/storage` (`Store`), `unshare.IsRootless()`.
- Stdlib: `fmt`, `filepath`.

**Integration role**
- Acts as the backend factory layer between Podman/common config + storage context and the concrete netavark implementation.
- Centralizes rootful/rootless path decisions that affect shared network namespace/IPAM behavior.

**Risks / edge cases**
- Hard-fails if `netavark` binary is missing; expected operational dependency.
- `aardvark-dns` lookup ignores error, so DNS features may degrade silently depending on netavark behavior.
- Rootful vs rootless path split is critical; misclassification could cause IPAM DB sharing/isolation bugs.
- Any non-netavark backend value in config is immediate error (strict compatibility boundary).

**Study notes**
- The comments explain why rootful avoids per-store runroot/graphroot for shared namespace consistency.
- This file is effectively policy + wiring; backend mechanics live in `libnetwork/netavark`.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/network/interface_freebsd.go`

**Purpose**
- FreeBSD-specific constants for rootful netavark config and runtime directories.

**Important symbols / configuration**
- `netavarkConfigDir = "/usr/local/etc/containers/networks"`
- `netavarkRunDir = "/var/run/containers/networks"`

**Dependencies**
- No imports; consumed by `interface.go` through same package.

**Integration role**
- Supplies OS-specific defaults used when rootful and no explicit network config dir is set.

**Risks / edge cases**
- Incorrect paths would break discovery of network definitions/IPAM runtime state on FreeBSD.
- Path differences from Linux are intentional; cross-OS assumptions elsewhere can cause portability bugs.

**Study notes**
- Build-target split keeps policy in shared file and filesystem defaults per-OS.

---

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/network/interface_linux.go`

**Purpose**
- Linux-specific constants for rootful netavark config and runtime directories.

**Important symbols / configuration**
- `netavarkConfigDir = "/etc/containers/networks"`
- `netavarkRunDir = "/run/containers/networks"`

**Dependencies**
- No imports; referenced by shared backend factory logic in `interface.go`.

**Integration role**
- Provides Linux default locations used for rootful network config and temporary network state (e.g., IPAM DB).

**Risks / edge cases**
- If distro/runtime environment diverges from these paths without explicit config override, networking init can fail.
- Shared rootful run dir implies multi-instance coordination requirements (as documented in shared logic).

**Study notes**
- Mirrors FreeBSD pattern with Linux-standard filesystem layout; rootless overrides still come from `store` paths in shared code.

