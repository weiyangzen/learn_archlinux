# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults_unix_nolinux.go

Source group: `group-033645-0456fb4ee9c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults.go`

**Purpose**
- Defines global networking defaults for BuildKit’s bridge-based setup.

**Important symbols / configuration**
- `BridgeName = "buildkit0"`: default bridge interface name.
- `BridgeSubnet = "10.10.0.0/16"`: default subnet assigned to that bridge.

**Dependencies**
- None (pure constants).

**Integration role**
- Shared baseline values consumed by networking/CNI setup paths across platforms.

**Risks**
- Hardcoded subnet may conflict with existing host/VPC ranges.
- Renaming bridge without coordinated changes can break assumptions in downstream config.

**Study notes**
- Treat these as vendor defaults; override mechanisms likely exist elsewhere in BuildKit/Moby config layers.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults_linux.go`

**Purpose**
- Linux-specific daemon endpoint and tracing socket defaults.

**Important symbols / configuration**
- `Address = "unix:///run/buildkit/buildkitd.sock"`: default daemon socket on Linux.
- `traceSocketPath = "/run/buildkit/otel-grpc.sock"`: default OTEL gRPC socket path.

**Dependencies**
- None (constants only), selected by Go OS-specific file naming.

**Integration role**
- Supplies Linux runtime defaults referenced by Unix helper functions (`UserAddress`, `TraceSocketPath`).

**Risks**
- Requires writable/available `/run/buildkit`; service manager/container environment differences can break socket creation.
- `traceSocketPath` is private; external code must use exported accessor patterns.

**Study notes**
- Compare with non-Linux Unix variant to understand path divergence (`/run` vs `/var/run`).

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults_unix.go`

**Purpose**
- Shared non-Windows logic for filesystem paths, user-scoped socket/root/config resolution, and runtime dir preparation.

**Important symbols / configuration**
- Constants:
  - `Root = "/var/lib/buildkit"`
  - `ConfigDir = "/etc/buildkit"`
  - `DefaultCNIBinDir = "/opt/cni/bin"`
  - `DefaultCNIConfigPath = "/etc/buildkit/cni.json"`
- Vars:
  - `UserCNIConfigPath = filepath.Join(UserConfigDir(), "cni.json")`
  - `CDISpecDirs = []string{"/etc/cdi", "/var/run/cdi", "/etc/buildkit/cdi"}`
- Functions:
  - `UserAddress()`: prefers `XDG_RUNTIME_DIR` (first path component if `:`-separated), else falls back to `Address`.
  - `EnsureUserAddressDir()`: creates `.../buildkit` and sets mode `0700|sticky`.
  - `UserRoot()`: `XDG_DATA_HOME/buildkit`, else `$HOME/.local/share/buildkit`, else `Root`.
  - `UserConfigDir()`: `XDG_CONFIG_HOME/buildkit`, else `$HOME/.config/buildkit`, else `ConfigDir`.
  - `TraceSocketPath(inUserNS bool)`: in user namespace + `XDG_RUNTIME_DIR` => user runtime socket; else `traceSocketPath`.

**Dependencies**
- Standard library: `os`, `path/filepath`, `strings`.
- Depends on `Address` and `traceSocketPath` provided by OS-specific companion files.

**Integration role**
- Centralizes user/rootless-aware path selection, used by daemon/client startup and CNI/CDI discovery on Unix platforms.

**Risks**
- Uses colon splitting for XDG env vars and picks first entry; unusual or malformed env values may yield unexpected paths.
- `UserCNIConfigPath` is computed at package init; runtime env changes after init won’t update it.
- Sticky bit behavior may vary by filesystem/security policy; chmod failures can block rootless socket dir prep.

**Study notes**
- Key rootless behavior lives here; trace socket and daemon socket fallback chain is important for debugging connection issues.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults_unix_nolinux.go`

**Purpose**
- Non-Linux Unix overrides for daemon/tracing socket defaults.

**Important symbols / configuration**
- `Address = "unix:///var/run/buildkit/buildkitd.sock"`
- `traceSocketPath = "/var/run/buildkit/otel-grpc.sock"`

**Dependencies**
- None (constants), gated by `//go:build unix && !linux`.

**Integration role**
- Supplies `Address`/`traceSocketPath` consumed by shared Unix helpers for BSD/macOS-like targets.

**Risks**
- `/var/run` availability/permissions differ by platform and launch method; may require service-level adjustments.

**Study notes**
- Confirms OS-specific split is limited to base socket locations; higher-level user path logic remains in `appdefaults_unix.go`.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/appdefaults/appdefaults_windows.go`

**Purpose**
- Windows-specific defaults for BuildKit endpoints, state/config directories, and CNI/CDI paths.

**Important symbols / configuration**
- `Address = "npipe:////./pipe/buildkitd"` (named pipe endpoint).
- `Root = %ProgramData%\buildkitd\.buildstate`
- `ConfigDir = %ProgramData%\buildkitd`
- `DefaultCNIBinDir = %ProgramFiles%\containerd\cni\bin`
- `DefaultCNIConfigPath = %ProgramFiles%\containerd\cni\conf\0-containerd-nat.conf`
- `UserCNIConfigPath = DefaultCNIConfigPath`
- `CDISpecDirs = [%ProgramData%\buildkitd\cdi]`
- Functions are mostly no-op/simple returns (`UserAddress`, `EnsureUserAddressDir`, `UserRoot`, `UserConfigDir`, `TraceSocketPath`).

**Dependencies**
- Standard library: `os`, `path/filepath`.
- Relies on `ProgramData` / `ProgramFiles` environment variables.

**Integration role**
- Provides Windows parity for same API surface exposed on Unix, enabling cross-platform callers to use common function names.

**Risks**
- If `ProgramData`/`ProgramFiles` env vars are missing or altered, derived paths can be invalid.
- No directory creation in `EnsureUserAddressDir()` on Windows; callers must ensure filesystem readiness where needed.
- Pipe-based trace endpoint differs from Unix socket semantics; tooling compatibility may vary.

**Study notes**
- API symmetry is intentional: same function names, platform-specific behavior behind build selection.

