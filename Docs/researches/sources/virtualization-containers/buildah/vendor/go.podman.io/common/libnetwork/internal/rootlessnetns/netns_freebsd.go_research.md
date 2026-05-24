# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_freebsd.go

Source group: `group-027897-8bd0402fedb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_freebsd.go`

**Purpose**
- FreeBSD stub implementation of `rootlessnetns`; explicitly disables feature support outside Linux.

**Important symbols/config**
- `ErrNotSupported`: canonical package error (`"rootless netns only supported on linux"`).
- `type Netns struct{}`: placeholder type to keep API shape consistent.
- `New`, `Setup`, `Teardown`, `Run`: all return `ErrNotSupported`.
- `Info()`: returns empty `*types.RootlessNetnsInfo` instead of error.

**Dependencies**
- `types.RootlessNetnsInfo` for return compatibility.
- `config.Config` and `lockfile.LockFile` in signatures only (not used functionally).

**Integration role**
- Platform-specific compilation unit (`*_freebsd.go`) that preserves call-site compatibility while making unsupported behavior explicit.

**Risks**
- Callers that only inspect `Info()` may silently treat unsupported mode as “empty config” rather than failure.
- Requires callers to check setup/run errors consistently on non-Linux hosts.

**Study notes**
- Compare with Linux file for full contract: this file defines the same public method surface but no operational behavior.

---

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/libnetwork/internal/rootlessnetns/netns_linux.go`

**Purpose**
- Full Linux implementation for managing a shared rootless network namespace lifecycle, including:
- namespace creation/reuse,
- slirp4netns/pasta process management,
- mount namespace shaping (`/run`, `resolv.conf`, `XDG_RUNTIME_DIR`),
- ref-counted setup/teardown and long-running `Run()` usage.

**Important symbols/config**
- Constants: `rootlessNetnsDir`, `refCountFile`, `infoCacheFile`, `rootlessNetNsConnPidFile`, `resolvConfName`.
- `Netns` fields:
- `dir`: runtime storage path for netns artifacts.
- `config`: `containers.conf` source, especially `Network.DefaultRootlessNetworkCmd`.
- `info`: cached `types.RootlessNetnsInfo` used by callers for DNS/IP wiring.
- Lifecycle entry points:
- `New()`, `Setup()`, `Teardown()`, `Run()`, `Info()`.
- Core internals:
- `getOrCreateNetns()` chooses slirp4netns vs pasta and validates existing helper PID.
- `setupSlirp4netns()` / `setupPasta()` create networking backend + `resolv.conf` + info cache.
- `setupMounts()` creates isolated mount namespace and bind-mount layout needed by network plugins.
- `cleanup()` and `cleanupRootlessNetns()` unmount namespace, kill helper process, remove runtime dir.
- `refCount()` persists shared user count in `ref-count`.
- Error model: `rootlessNetnsError` + `wrapError()` for prefixed context.

**Dependencies**
- Podman/common networking stack: `pasta`, `slirp4netns`, `resolvconf`, `types`.
- Namespace/system integration: `netns`, `systemd`, `unix`, SELinux `label`.
- Runtime helpers: `homedir`, `fileutils`, `lockfile`, `logrus`, `multierror`.

**Integration role**
- Acts as rootless-network substrate for higher-level container operations.
- Exposes runtime IP/DNS info consumed to configure container `resolv.conf` and host alias mappings.
- Designed for repeated setup/teardown across commands without leaking namespaces/processes.

**Risks**
- `serializeInfo()` creates file but never closes it; possible FD leak / incomplete flush risk.
- `refCount()` has no internal file locking; correctness depends on higher-level locking discipline.
- Mount/symlink logic in `setupMounts()` is complex and distro-sensitive; regressions can break DNS or `/run` behavior.
- Backend liveness check uses PID file + `kill(pid,0)`; PID reuse edge cases can mis-detect helper health.
- Minor error-message quality issue: one `wrapError("create resolv.conf file: %w", err)` uses `%w` in plain string.

**Study notes**
- Trace order-sensitive flow: `runInner()` -> `getOrCreateNetns()` -> backend setup -> `setupMounts()` -> callback.
- Review referenced Podman issues in comments; they encode historical failure modes and explain non-obvious mount behavior.
- For concurrency analysis, focus on how caller-provided lock interacts with `Run()` unlock/relock window and `refCount()` updates.

