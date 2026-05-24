# Research: sources/virtualization-containers/containerd/pkg/netns/netns_windows.go

Source group: `group-028529-f923118a23e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/pkg/netns/netns_linux.go`

**Purpose**
- Linux implementation of persistent network namespace lifecycle for container sandboxes.
- Supports creating a fresh netns or persisting an existing process netns (`pid != 0`), loading, checking closed state, removing, and executing code inside the namespace (`Do`).

**Important symbols / behavior**
- `newNS(baseDir, pid)`:
- Generates random mount filename (`cni-...`), creates mountpoint file, and bind-mounts netns to persist it.
- `pid != 0`: bind-mounts `/proc/<pid>/ns/net`.
- `pid == 0`: unshares `CLONE_NEWNET` on a locked OS thread, bind-mounts thread netns path.
- `unmountNS(path)`:
- Idempotent cleanup: stat, symlink-safe resolution (`FollowSymlinkInScope`), `MNT_DETACH` unmount, remove path.
- `NetNS` methods:
- `Remove()` idempotent deletion.
- `Closed()` distinguishes missing path vs not-a-namespace via CNI ns error types.
- `Do(f)` runs callback inside target netns.
- Helpers: `getCurrentThreadNetNSPath()`, `getNetNSPathFromPID(pid)`.

**Dependencies**
- `golang.org/x/sys/unix`: `Mount`, `Unshare`, `Gettid`, flags.
- `github.com/containernetworking/plugins/pkg/ns` (`cnins`): open/enter netns abstractions.
- `github.com/containerd/containerd/v2/core/mount`: unmount helper.
- `github.com/moby/sys/symlink`: constrained symlink resolution.

**Integration role**
- Core cross-component utility for sandbox networking setup/teardown in containerd on Linux.
- Exposes a small platform API (`NewNetNS`, `LoadNetNS`, `Remove`, `Closed`, `GetPath`, `Do`) that higher layers can call without handling raw namespace syscalls.

**Risks / edge cases**
- Requires privileges/capabilities for namespace and mount operations; failures surface at runtime.
- `baseDir` must be suitable for namespace bind mounts (comment mentions shared mountpoint; function does not enforce mount propagation config).
- Cleanup relies on deferred `RemoveAll` only on error paths; callers must invoke `Remove()` on success lifecycle end.
- Linux-only `Do` means code using it must be build/platform-aware.

**Study notes**
- Key pattern: lock OS thread before `Unshare(CLONE_NEWNET)` to avoid goroutine/thread mismatch.
- Persistence mechanism is bind-mounting `/proc/.../ns/net` onto a filesystem path.
- `Closed()` handling of `NSPathNotNSErr` auto-removes stale files, which is a subtle self-healing path.

---

### `sources/virtualization-containers/containerd/pkg/netns/netns_other.go`

**Purpose**
- Stub implementation for non-Linux, non-Windows Unix-like targets (`//go:build !windows && !linux`).

**Important symbols / behavior**
- `errNotImplementedOnUnix` returned by mutating/active operations:
- `NewNetNS`, `NewNetNSFromPID`, `Remove`, `Closed`.
- `LoadNetNS(path)` and `GetPath()` still provide passive path holder behavior.
- No `Do` method here (explicitly unsupported).

**Dependencies**
- Standard library only (`errors`).

**Integration role**
- Preserves package API surface enough for compilation on unsupported Unix targets while explicitly signaling unimplemented netns semantics.

**Risks / edge cases**
- Platform-dependent method set: absence of `Do` can break shared code if not guarded by build tags/interfaces.
- Runtime behavior is mostly “not implemented”; callers must handle these errors cleanly.

**Study notes**
- This file is a compatibility shim, not functional networking support.
- Build tags are critical for understanding why Linux behavior is unavailable.

---

### `sources/virtualization-containers/containerd/pkg/netns/netns_windows.go`

**Purpose**
- Windows implementation using HCN (Host Compute Network namespaces) for sandbox network namespace lifecycle.

**Important symbols / behavior**
- `NewNetNS(baseDir)`:
- Creates HCN namespace (`hcn.HostComputeNamespace{}.Create()`), stores namespace ID in `NetNS.path`.
- `NewNetNSFromPID` unsupported on Windows (`errNotImplementedOnWindows`).
- `Remove()`:
- Idempotent delete via `hcn.GetNamespaceByID` + `Delete`, treating not-found as success.
- `Closed()`:
- Returns true when namespace lookup is not-found.
- `GetPath()` returns HCN namespace ID string.
- `Do` unsupported.

**Dependencies**
- `github.com/Microsoft/hcsshim/hcn` for namespace CRUD and error classification (`IsNotFoundError`).
- Standard `errors`.

**Integration role**
- Provides Windows-native backing for the same high-level `NetNS` lifecycle abstraction used by containerd sandbox code.

**Risks / edge cases**
- Semantic mismatch vs Linux: `path` is an HCN ID, not a filesystem netns path.
- No `FromPID` or `Do` support; cross-platform callers must branch behavior.
- Reliance on HCN service availability and permissions at runtime.

**Study notes**
- This implementation aligns API names with Linux while mapping to Windows HCN primitives.
- Idempotency handling is explicit and consistent (`not found` => already removed/closed).

