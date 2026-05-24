# Research: sources/virtualization-containers/moby/daemon/snapshotter/mount_windows.go

Source group: `group-032662-3736bb41f6ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/snapshotter/mount.go`

**Purpose**
- Implements snapshotter-backed rootfs mount lifecycle for containers.
- Provides a `Mounter` abstraction plus a refcounted implementation (`refCountMounter`) to avoid premature unmounts when multiple users share the same mount target.

**Important symbols / configuration**
- `Mounter` interface: `Mount`, `Unmount`, `Mounted`.
- `NewMounter(home, snapshotter, idMap)` returns `*refCountMounter` with:
  - `mountref.Counter` initialized with `isMounted` probe.
  - per-target mutex via `locker.Locker`.
- `refCountMounter.Mount`:
  - Computes target path via `base.target(containerID)`.
  - Increments refcount before locking; if count > 1, returns early (already mounted/in-use).
  - On mount failure, decrements and performs cleanup (`unmount`, `os.Remove`) when count drops to zero.
- `refCountMounter.Unmount`:
  - Decrements refcount; only actual unmount/remove when count reaches zero.
- `refCountMounter.Mounted`:
  - Verifies real mount via base mounter, then validates refcount state by increment/decrement check.
- `mounter.Mount`:
  - Creates directories with ownership using `idMap.RootPair()` and `user.MkdirAllAndChown`.
  - Mounts all snapshotter mounts with `mount.All`.
- Target layout: `filepath.Join(home, "rootfs", snapshotter, containerID)`.

**Dependencies**
- Container runtime/mount stack: `containerd/core/mount`, `moby/sys/mountinfo`, `moby/sys/user`.
- Concurrency/state: `moby/locker`, internal `mountref.Counter`.
- Logging: `containerd/log`.

**Integration role**
- Sits between daemon container lifecycle and low-level snapshotter mount objects.
- Encapsulates platform-agnostic mount orchestration while delegating unmount/probe details to OS-specific files.

**Risks / edge cases**
- Refcount increment happens before lock in `Mount`; correctness depends on `mountref.Counter` thread safety and later lock-protected mount path.
- Cleanup path logs and suppresses unmount/remove errors; can leave stale dirs/mounts.
- `Mounted` returning empty if refcount is zero despite actual mount may hide externally-created/stale mount state.
- Directory ownership/chown behavior depends on identity mapping correctness.

**Study notes**
- Track how `mountref.Counter` determines initial state and handles races.
- Verify call sites guarantee balanced `Mount`/`Unmount` per target.
- Check whether silent unmount failures are acceptable for daemon recovery semantics.

---

### FILE: `sources/virtualization-containers/moby/daemon/snapshotter/mount_unix.go`

**Purpose**
- Unix-specific mount probe and unmount behavior used by `mount.go`.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `isMounted(path string) bool`: reads `/proc/mountinfo` via `mountinfo.Mounted`, ignores error and returns bool.
- `unmount(target string) error`: `mount.Unmount(target, unix.MNT_DETACH)` (lazy detach).

**Dependencies**
- `moby/sys/mountinfo` for mount-state detection.
- `containerd/core/mount` plus `golang.org/x/sys/unix` flags.

**Integration role**
- Provides platform hooks for `NewMounter` refcount initialization and actual detach logic in both base/refcounted unmount flows.

**Risks / edge cases**
- `isMounted` suppresses errors; transient read errors become false negatives.
- `MNT_DETACH` can defer cleanup, so resources may linger until no longer busy.

**Study notes**
- Confirm why lazy unmount is preferred (likely robustness during busy mounts).
- Compare with daemon expectations for immediate resource release.

---

### FILE: `sources/virtualization-containers/moby/daemon/snapshotter/mount_windows.go`

**Purpose**
- Windows-specific fallback implementations for mount probe/unmount helpers.

**Important symbols / configuration**
- `isMounted(string) bool { return false }`: mount detection effectively disabled.
- `unmount(target string) error`: calls `mount.Unmount(target, 0)` without Unix detach flags.

**Dependencies**
- `containerd/core/mount`.

**Integration role**
- Satisfies shared API used by `mount.go` on Windows builds.

**Risks / edge cases**
- Always-false `isMounted` may reduce correctness of refcount bootstrap/reconciliation on Windows.
- Behavior relies entirely on containerd mount package for Windows semantics; no explicit mountinfo validation path.

**Study notes**
- Investigate whether Windows runtime path bypasses or compensates for missing `isMounted` fidelity.
- Check historical rationale: placeholder vs intentional no-op due to platform limitations.

