# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerid.go

Source group: `group-033558-ca86be48acec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/containerid.go`

**Purpose**
- Defines `ValidContainerID(id string) error` to enforce a strict container ID format before IDs are used by executor operations (notably `Run`/`Exec` pairing by ID).

**Important symbols / configuration**
- `ValidContainerID` rules:
  - Rejects empty string.
  - Allows only ASCII `[a-zA-Z0-9]`.
  - Rejects separators like `-`, `_`, `.`, `/`, and any non-ASCII chars.
- Uses `github.com/pkg/errors` for formatted errors.

**Dependencies**
- External package: `github.com/pkg/errors`.

**Integration role**
- Acts as an input guard for any code path that accepts user/system-provided container IDs.
- Helps keep ID lookup semantics simple and deterministic across backends.

**Risks / edge cases**
- Very restrictive policy may reject otherwise common IDs (`abc-123`).
- `for i := range len(id)` requires modern Go semantics (range over integer); portability risk if compiled with older Go toolchains.
- Error message includes full invalid ID; if IDs ever carry sensitive info, logs may expose it.

**Study notes**
- Compare callers to confirm validation is always invoked before `Executor.Run`/`Executor.Exec`.
- Check whether any upstream ID generators produce non-alnum characters.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/executor.go`

**Purpose**
- Defines core executor contracts and process/mount metadata types for BuildKit execution backends.

**Important symbols / configuration**
- `Meta`: execution settings (argv/env, user/cwd/hostname, tty, readonly rootfs, extra hosts, ulimits, CDI devices, cgroup parent, network/security modes, valid exit codes, mount-stub cleanup behavior).
- `Mountable` / `MountableRef`: abstraction for mount provisioning and identity mapping.
- `Mount`: source + selector + destination + readonly flag.
- `ProcessInfo`: process I/O, TTY resize stream, signal stream, and `Meta`.
- `Executor` interface:
  - `Run(...) (resourcestypes.Recorder, error)` starts containerized process.
  - `Exec(...) error` starts additional process in an existing container by ID.
- `HostIP`: host mapping entry (`Host`, `net.IP`).

**Dependencies**
- `context`, `io`, `net`, `syscall`.
- `containerd` mount API.
- BuildKit protobuf types (`pb.Ulimit`, `pb.CDIDevice`, `pb.NetMode`, `pb.SecurityMode`).
- BuildKit resource recorder types.
- `github.com/moby/sys/user` identity mapping.

**Integration role**
- Central boundary between BuildKit solver/execution orchestration and concrete runtime backends.
- Establishes backend-agnostic data model for container lifecycle and process execution.

**Risks / edge cases**
- Interface is broad; backend implementations must consistently honor semantics (e.g., `started` channel timing, `Exec` failure guarantees).
- `ValidExitCodes` can alter failure handling; misuse may mask real failures.
- Signal/resize channels require careful lifecycle handling to avoid goroutine leaks or blocked writers.

**Study notes**
- Inspect concrete executor implementations to see:
  - how `Meta` fields map to OCI/container runtime config,
  - whether `id` validation is enforced uniformly,
  - how `resourcestypes.Recorder` is consumed downstream.

---

### `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/executor/stubs.go`

**Purpose**
- Provides `MountStubsCleaner(...) func()` that returns a deferred cleanup closure to remove mount stub files/dirs created during container setup, while preserving parent directory timestamps for reproducibility.

**Important symbols / configuration**
- Seeds cleanup candidates with `"/etc/resolv.conf"` and `"/etc/hosts"` plus every mount destination (`m.Dest`).
- Uses `fs.RootPath(dir, p)` to resolve paths safely within rootfs.
- If path missing (`os.ErrNotExist`/`ENOTDIR`), records it as potential stub; optionally walks parent chain when `recursive=true`.
- Cleanup closure removes only:
  - empty directories, or
  - zero-size non-directories.
- Backs up and restores parent `atime`/`mtime` around deletion (`os.Chtimes`) to stabilize build reproducibility (referenced issue #3148).
- Logs warnings through `bklog` on non-fatal failures.

**Dependencies**
- Stdlib: `context`, `errors`, `os`, `path/filepath`, `strings`, `syscall`.
- `github.com/containerd/continuity/fs` (`RootPath`, `Atime`).
- `github.com/moby/buildkit/util/bklog`.

**Integration role**
- Intended to run around mount lifecycle in executor implementations:
  - call `cleanup := MountStubsCleaner(...)` before/around setup,
  - invoke `cleanup()` after execution/teardown.
- Supports deterministic filesystem metadata in build outputs.

**Risks / edge cases**
- Time-of-check/time-of-use window: paths can change between capture and cleanup.
- Cleanup is conservative but still deletes zero-byte files/empty dirs; if legitimate artifacts match criteria, they may be removed.
- Recursive mode can collect parent dirs; relies on emptiness checks to avoid over-deletion.
- Failures are logged and skipped, so stale stubs may remain silently except warnings.

**Study notes**
- Verify call sites to confirm cleanup closure is always invoked (including error paths).
- Check whether `recursive` is enabled only where parent-dir stub cleanup is required.
- Review interaction with snapshotters/filesystems where `atime` behavior is unusual or disabled.

