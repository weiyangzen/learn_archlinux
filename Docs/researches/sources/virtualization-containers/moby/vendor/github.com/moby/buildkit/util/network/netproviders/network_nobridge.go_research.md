# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network_nobridge.go

Source group: `group-033675-c9ea00c1ef01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network.go`

**Purpose**
- Central selector for BuildKit network providers, mapping user/configured mode to concrete `network.Provider` instances keyed by `pb.NetMode`.

**Important symbols / configuration**
- `type Opt`: wraps `cniprovider.Opt` plus high-level `Mode`.
- `Providers(opt Opt)`: main factory returning:
  - `providers map[pb.NetMode]network.Provider`
  - `resolvedMode string` (effective default mode)
  - `err`
- Mode handling:
  - `"cni"`: `cniprovider.New(opt.CNI)`
  - `"host"`: `getHostProvider()` (platform-dependent)
  - `"bridge"`: `getBridgeProvider(opt.CNI)` (platform-dependent, Linux-only support)
  - `"auto"` / `""`:
    1. If `BUILDKIT_NETWORK_BRIDGE_AUTO` parses to `true` -> bridge
    2. Else if `opt.CNI.ConfigPath` exists -> CNI
    3. Else -> `getFallback()` (platform-dependent)
- Always sets:
  - `pb.NetMode_UNSET` => selected default provider
  - `pb.NetMode_NONE` => `network.NewNoneProvider()`
  - `pb.NetMode_HOST` only if host provider available.

**Dependencies**
- Internal: `solver/pb` (enum), `util/network`, `util/network/cniprovider`.
- Stdlib: `os`, `strconv`.
- Errors: `github.com/pkg/errors`.

**Integration role**
- Acts as the boundary between CLI/config/env choices and solver runtime networking behavior.
- Provides a consistent provider map while deferring platform specifics via helper functions in OS-specific files.

**Risks / gotchas**
- `BUILDKIT_NETWORK_BRIDGE_AUTO` only activates on valid bool parse; malformed value silently falls through.
- `"bridge"` resolves as `"cni"` in `resolvedMode`, which may surprise callers expecting `"bridge"`.
- Fallback behavior differs sharply by OS (host on Unix vs none on Windows), affecting connectivity/security defaults.

**Study notes**
- Track where `resolvedMode` is surfaced (logs/UI/config introspection).
- Verify how `opt.CNI.ConfigPath` is initialized upstream; missing path shifts default logic.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network_linux.go`

**Purpose**
- Linux-specific implementation of bridge provider creation.

**Important symbols / configuration**
- Build tag: `//go:build linux`.
- `getBridgeProvider(opt cniprovider.Opt)` -> `cniprovider.NewBridge(opt)`.

**Dependencies**
- `util/network`, `util/network/cniprovider`.

**Integration role**
- Enables `"bridge"` and bridge-auto path from `Providers()` on Linux.

**Risks / gotchas**
- Bridge behavior and requirements are delegated entirely to `cniprovider.NewBridge`; failures bubble up directly.

**Study notes**
- Review `cniprovider.NewBridge` for namespace/iptables/cni plugin prerequisites.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network_nobridge.go`

**Purpose**
- Non-Linux fallback for bridge provider requests.

**Important symbols / configuration**
- Build tag: `//go:build !linux`.
- `getBridgeProvider(...)` always returns error:
  - `"bridge network is not supported on <GOOS> yet"`.

**Dependencies**
- `runtime` for `GOOS`.
- `pkg/errors`.

**Integration role**
- Guarantees explicit failure when `"bridge"` mode (or bridge-auto true path) is requested off Linux.

**Risks / gotchas**
- If `BUILDKIT_NETWORK_BRIDGE_AUTO=true` on non-Linux, auto mode will error instead of falling back.

**Study notes**
- This is a policy choice: explicit fail vs silent downgrade; confirm expected UX.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network_unix.go`

**Purpose**
- Non-Windows defaults for host/fallback provider behavior.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `getHostProvider()` -> `(network.NewHostProvider(), true)`.
- `getFallback()` logs warning and returns host provider with resolved mode `"host"`.

**Dependencies**
- `util/network`, `util/bklog`.

**Integration role**
- Makes host networking always available and default fallback on Unix-like platforms.

**Risks / gotchas**
- Fallback to host is permissive and may broaden network access compared with isolated CNI/none setups.

**Study notes**
- Important for threat modeling: default connectivity may differ from user expectation in auto mode.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/network/netproviders/network_windows.go`

**Purpose**
- Windows-specific host/fallback behavior.

**Important symbols / configuration**
- Build tag: `//go:build windows`.
- `getHostProvider()` -> `(nil, false)` (host mode unsupported here).
- `getFallback()` logs warning and returns `network.NewNoneProvider()` with empty resolved mode `""`.

**Dependencies**
- `util/network`, `util/bklog`.

**Integration role**
- Prevents host mode exposure on Windows and drives auto fallback to no-network mode.

**Risks / gotchas**
- `resolvedMode` from fallback is `""`, not `"none"`; consumers must not assume non-empty mode labels.
- Operationally, Windows auto mode may produce no network access unexpectedly if no CNI config.

**Study notes**
- Check downstream handling of empty `resolvedMode` and user-facing diagnostics on Windows.

