# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_freebsd.go

Source group: `group-035603-fcd6db2a4f84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_freebsd.go`

**Purpose**
- FreeBSD compatibility stub for `rootlessnetns`.
- Explicitly disables rootless network namespace support outside Linux.

**Important symbols / configuration**
- `ErrNotSupported`: canonical error (`"rootless netns only supported on linux"`).
- `type Netns struct{}`: placeholder type matching Linux API surface.
- `New`, `Setup`, `Teardown`, `Run`: all return `ErrNotSupported`.
- `Info()`: returns empty `*types.RootlessNetnsInfo` to preserve caller contract.

**Dependencies**
- `types.RootlessNetnsInfo` for API compatibility.
- `config.Config`, `lockfile.LockFile` in signatures only (unused in behavior).

**Integration role**
- Keeps cross-platform builds/API stable while signaling unsupported behavior at runtime.
- Lets higher-level Podman code compile without per-OS branching at every callsite.

**Risks**
- Callers must correctly handle `ErrNotSupported`; otherwise rootless networking features may fail late.
- Returning empty info object could be misread as “configured but blank” if error paths are ignored.

**Study notes**
- This file is intentionally minimal; behavioral logic lives in Linux implementation.
- Useful to inspect when tracing portability and feature gating patterns.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_linux.go`

**Purpose**
- Full Linux implementation for managing a shared rootless network namespace lifecycle.
- Orchestrates namespace creation/reuse, user-mode networking backend (`slirp4netns` or `pasta`), mount namespace setup, DNS wiring, reference counting, and cleanup.

**Important symbols / configuration**
- Constants:
  - `rootlessNetnsDir`, `refCountFile`, `infoCacheFile`, `rootlessNetNsConnPidFile`, `pestoSocketFile`, `resolvConfName`.
- Core type:
  - `Netns{dir, config, info}`.
- Error wrapping:
  - `rootlessNetnsError`, `wrapError()` for consistent `"rootless netns: ..."` context.
- Backend selection:
  - `getOrCreateNetns()` switches on `config.Network.DefaultRootlessNetworkCmd`:
    - default/empty or `slirp4netns.BinaryName` -> `setupSlirp4netns`
    - `pasta.BinaryName` -> `setupPasta`
- Lifecycle entrypoints:
  - `Setup(nets, toRun)`, `Teardown(nets, toRun)`, `Run(lock, toRun)`, `Info()`.
- State handling:
  - `refCount(dir, inc)` persistent counter in `ref-count`.
  - `serializeInfo()/deserializeInfo()` cache `types.RootlessNetnsInfo` in `info.json`.

**Dependencies**
- Namespace/mount/process primitives: `go.podman.io/common/pkg/netns`, `golang.org/x/sys/unix`, `os`, `fs`.
- Network backends: `libnetwork/slirp4netns`, `libnetwork/pasta`.
- DNS config: `libnetwork/resolvconf`.
- Runtime/system integration: `pkg/systemd`, `selinux/label`, `storage/pkg/homedir`, `storage/pkg/fileutils`, `storage/pkg/lockfile`.
- Error/logging: `go-multierror`, `logrus`.

**Integration role**
- Bridge between Podman rootless container networking and host environment quirks.
- Provides a reusable “rootless netns service” with process liveness checks, mount isolation, and DNS consistency.
- Supports long-running `podman unshare --rootless-nets` pattern via `Run()` lock/unlock choreography.

**Risks**
- Concurrency/state drift:
  - Refcount file can desync (code clamps negative to 0 and logs error).
  - `Run()` relies on careful lock discipline; misuse could race setup/teardown.
- Process liveness assumptions:
  - PID file stale/corrupt handling is best-effort; restarts path may still fail.
- Mount complexity:
  - Heavy reliance on bind mounts/symlink resolution under `/run`; distro-specific resolv.conf layouts are fragile.
- Cleanup robustness:
  - Partial failures aggregated, but leaked netns/processes remain possible in edge crashes.
- Minor code-quality concern visible in snippet:
  - `wrapError("create resolv.conf file: %w", err)` appears to include `%w` in message text though `wrapError` does not format it.

**Study notes**
- `setupMounts()` is the most nuanced part; comments encode historical bug fixes and required mount order.
- `getOrCreateNetns()` contains recovery logic for invalid existing netns path (`NSPathNotNSErr`) and backend restart.
- `Run()` differs from `Setup/Teardown`: it increments refcount, unlocks during long callback, then decrements/cleans up afterward.
- Cached `info.json` enables fast reuse without recomputing backend network details when process is still alive.

