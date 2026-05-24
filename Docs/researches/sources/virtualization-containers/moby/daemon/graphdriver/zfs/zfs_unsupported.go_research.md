# Research: sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs_unsupported.go

Source group: `group-032430-1380b6c3062a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/MAINTAINERS`
- **Purpose**: Declares current maintainers for the ZFS graphdriver area.
- **Important symbols/config**: Two maintainer identities with emails and GitHub handles.
- **Dependencies**: None (metadata-only file).
- **Integration role**: Ownership/routing signal for reviews, triage, and subsystem responsibility.
- **Risks**: If stale, patches/issues may be routed slowly or to inactive maintainers.
- **Study notes**: Use this file as the first pointer for subsystem-specific questions and patch review expectations.

---

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs.go`
- **Purpose**: Core ZFS graphdriver implementation for Linux/FreeBSD (init, create/clone, mount/unmount, remove, status, metadata, cache bookkeeping).
- **Important symbols/config**:
  - `Init(...)`: validates prerequisites (`zfs` binary, `/dev/zfs`), resolves dataset (`zfs.fsname` or autodetect), builds `Driver`.
  - `Driver` fields: `dataset`, `options`, `filesystemsCache`, `idMap`, `ctr` (mount refcount), `locker` (per-id lock).
  - Option parsing: supports only `zfs.fsname` at driver init and only `size` in per-layer `storageOpt`.
  - Mount path logic: `mountPath(id) => <base>/graph/<getMountpoint(id)>`.
  - Quota path: `parseStorageOpt` + `setQuota` (`quota` ZFS property).
- **Dependencies**:
  - ZFS bindings/CLI: `github.com/mistifyio/go-zfs/v4`, external `zfs` command, `/dev/zfs`.
  - Moby graphdriver internals: `graphdriver`, `mountref`, `locker`.
  - OS/sys: `mount`, `mountinfo`, `unix`, SELinux label formatting.
- **Integration role**:
  - Registers as `"zfs"` driver via `graphdriver.Register`.
  - Wrapped by `graphdriver.NewNaiveDiffDriver`, so filesystem-layer lifecycle is provided here while diff behavior comes from naive diff wrapper.
  - Cooperates with daemon userns remap via `idMap` chown/chmod logic.
- **Risks**:
  - Snapshot name uses `time.Now().Nanosecond()` only; potential collision under high concurrency.
  - `filesystemsCache` is in-memory and only populated from initial scan + create paths; stale cache risk after out-of-band ZFS changes.
  - Error matching relies on ZFS stderr suffix text (string-fragile).
  - Mount/unmount cleanup paths are best-effort; failures can leave mountpoint artifacts.
- **Study notes**:
  - Read lifecycle in order: `Init` -> `Create/create` -> `Get/Put` -> `Remove`.
  - Pay attention to lock/refcount interplay (`locker` + `ctr`) for mount safety.
  - Dataset autodiscovery path: `checkRootdirFs` + `lookupZfsDataset` is platform-sensitive and split into OS files.

---

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs_freebsd.go`
- **Purpose**: FreeBSD-specific filesystem prerequisite check and mountpoint naming behavior.
- **Important symbols/config**:
  - `checkRootdirFs(rootdir)`: `unix.Statfs` and raw byte check for `"zfs\0"` in `Fstypename`.
  - `maxlen = 12`; `getMountpoint(id)` truncates pre-`-` portion to 12 chars, preserves suffix.
- **Dependencies**: `unix.Statfs`, `graphdriver.ErrPrerequisites`, containerd logger.
- **Integration role**:
  - Used by shared `Init`/mount path logic through OS-specific symbol resolution.
  - Truncation strategy likely addresses FreeBSD/ZFS naming constraints while keeping suffix semantics.
- **Risks**:
  - Hardcoded ASCII byte checks are low-level and brittle if struct semantics ever vary.
  - `id[:maxlen]` can panic if `id` is shorter than 12; safety depends on caller guaranteeing long-enough IDs.
  - Uses `log.G(ctx)` with `ctx` not shown in provided files; may rely on package-level symbol elsewhere.
- **Study notes**:
  - Compare with Linux variant to understand cross-platform behavioral divergence.
  - Verify actual ID format guarantees before relying on safe slicing.

---

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs_linux.go`
- **Purpose**: Linux-specific prerequisite check and mountpoint naming.
- **Important symbols/config**:
  - `checkRootdirFs(rootDir)`: obtains fs magic (`fstype.GetFSMagic`), requires `fstype.FsMagicZfs`.
  - Logs backing FS name via `fstype.FsNames` when not ZFS.
  - `getMountpoint(id)` is identity function (no truncation).
- **Dependencies**: `daemon/internal/fstype`, `graphdriver.ErrPrerequisites`, containerd log.
- **Integration role**:
  - Guards driver initialization on Linux to ensure Docker root sits on ZFS-backed filesystem when fsname is not explicit.
- **Risks**:
  - Strict prerequisite may block startup in mixed setups unless `zfs.fsname` path compensates via shared init flow.
- **Study notes**:
  - This is the Linux counterpart to `zfs_freebsd.go`; key difference is `fstype` magic check vs FreeBSD `Statfs` byte check.

---

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs_test.go`
- **Purpose**: Linux-only graphdriver conformance tests for ZFS via shared graphtest suite.
- **Important symbols/config**:
  - Uses `graphtest.GetDriver/PutDriver` setup-teardown pattern.
  - Covers create-empty, create-base, snapshot create, quota behavior.
- **Dependencies**: `daemon/graphdriver/graphtest`, build tag `linux`.
- **Integration role**:
  - Validates ZFS driver against common graphdriver behavior contract.
  - Reuses one driver instance across tests for speed/stability.
- **Risks**:
  - Coverage is mostly integration-level happy path; limited visibility into edge/error paths (e.g., cache staleness, mount cleanup failures, string-matched ZFS errors).
  - Linux-only; FreeBSD-specific logic is not exercised here.
- **Study notes**:
  - Good entry point for expected behavior; follow corresponding graphtest helpers to see assertion details.

---

### `sources/virtualization-containers/moby/daemon/graphdriver/zfs/zfs_unsupported.go`
- **Purpose**: Fallback stubs for non-Linux/non-FreeBSD builds.
- **Important symbols/config**:
  - `checkRootdirFs` returns `nil`.
  - `getMountpoint(id)` returns `id`.
- **Dependencies**: None significant.
- **Integration role**:
  - Satisfies symbol requirements under unsupported OS build tags; actual driver file (`zfs.go`) is excluded there, so this is compile-time scaffolding.
- **Risks**:
  - Minimal risk in practice because core ZFS driver is not built on these targets; but stubs could mislead readers if viewed without build-tag context.
- **Study notes**:
  - Interpret only alongside build tags; behavior is not runtime-relevant where ZFS driver is unavailable.

