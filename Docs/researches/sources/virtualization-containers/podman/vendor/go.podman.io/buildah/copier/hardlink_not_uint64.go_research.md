# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/hardlink_not_uint64.go

Source group: `group-035562-2432268bcb01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/copier.go`
- **Purpose:** Core file-copy/archive engine for Buildah/Podman with a request/response RPC layer supporting `Eval`, `Stat`, `Get`, `Put`, `Mkdir`, `Remove`, `Ensure`, and `ConditionalRemove`.
- **Important symbols/configuration:**  
  `requestType` enum and `request`/`response` structs; `copier()` dispatcher; `copierWithSubprocess()` + `copierMain()` reexec/chroot path; `resolvePath()` symlink-safe-ish path resolution within root; `extendedGlob()` (`**` expansion); tar/xattr constants (`cISUID`, `xattrPAXRecordNamespace`); option structs (`GetOptions`, `PutOptions`, etc.).
- **Dependencies:** `archive/tar`, `os/io/fs/path/filepath`, `go.podman.io/storage/pkg/{archive,fileutils,idtools,reexec}`, `go.podman.io/image/v5/pkg/compression`, `logrus`.
- **Integration role:** This is the high-level boundary used by callers to copy files into/out of container rootfs trees, optionally in chrooted subprocesses, while translating UID/GID maps and preserving metadata.
- **Risks:**  
  Non-atomic path handling (explicitly notes no TOCTOU safety); complex symlink/exclude behavior can be subtle; platform branches and tar type handling are extensive and regression-prone; `checkLinks()` can spin if `Readlink` keeps failing on a symlink; some error paths call `os.Exit(1)` from shared logic, making library-style reuse brittle.
- **Study notes:** Focus on three flows first: `Get` tar creation, `Put` tar extraction, and subprocess/chroot setup (`copierWithSubprocess` + `copierMain`). Then review `resolvePath` + exclusion matching semantics, since they govern correctness and containment.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/hardlink_not_uint64.go`
- **Purpose:** Architecture-specific adapter for building hardlink identity keys when `Stat_t.Dev/Ino` are not already `uint64`.
- **Important symbols/configuration:** `makeHardlinkDeviceAndInode(*syscall.Stat_t)` with explicit casts.
- **Dependencies:** `syscall`.
- **Integration role:** Feeds `hardlinkChecker` keying so `Get` can emit tar hardlinks instead of duplicating file payloads.
- **Risks:** Wrong build-tag coverage would break dedup correctness on affected targets.
- **Study notes:** Read alongside `hardlink_uint64.go` and `hardlink_unix.go`; this file is purely type-compat glue.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/hardlink_uint64.go`
- **Purpose:** Same adapter as above for platforms where `Stat_t.Dev/Ino` are already `uint64`.
- **Important symbols/configuration:** `makeHardlinkDeviceAndInode` direct field assignment.
- **Dependencies:** `syscall`.
- **Integration role:** Enables efficient hardlink handling in tar output without conversions.
- **Risks:** Build-tag mismatch could cause compile/type issues or key mismatch.
- **Study notes:** Functionally identical intent to `hardlink_not_uint64.go`; only typing differs.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/hardlink_unix.go`
- **Purpose:** Unix hardlink dedup tracker keyed by `(device,inode)` for regular files with `nlink>1`.
- **Important symbols/configuration:** `hardlinkChecker` (`sync.Map`), `Check(fi)` and `Add(fi,name)`, `hardlinkDeviceAndInode`.
- **Dependencies:** `os`, `syscall`, `sync`.
- **Integration role:** Used by `copierHandlerGetOne` to emit `tar.TypeLink` entries and avoid duplicate data blocks.
- **Risks:** Depends on `fi.Sys().(*syscall.Stat_t)` availability; if unavailable, dedup silently degrades.
- **Study notes:** Verify behavior with renamed paths and archive expansion, since link targets use emitted tar names.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/hardlink_windows.go`
- **Purpose:** No-op hardlink checker for non-Linux/non-Darwin builds.
- **Important symbols/configuration:** Stub `hardlinkChecker` with empty `Check`/`Add`.
- **Dependencies:** `os` (type only).
- **Integration role:** Keeps cross-platform build compatibility where Unix inode semantics are unavailable or unsupported here.
- **Risks:** Tar output on these targets duplicates content for hardlinked files.
- **Study notes:** Intentional functional downgrade, not a bug.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/mknod_int.go`
- **Purpose:** Wrapper for `unix.Mknod` using `int` device argument on non-Windows, non-FreeBSD.
- **Important symbols/configuration:** `mknod(path, mode, dev int)`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Used during `Put` for block/char device entries.
- **Risks:** Device-node creation requires privilege/capabilities; failures can be frequent in rootless contexts.
- **Study notes:** Compare with FreeBSD variant for signature differences.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/mknod_uint64.go`
- **Purpose:** FreeBSD-specific `mknod` wrapper converting `int` to `uint64`.
- **Important symbols/configuration:** `unix.Mknod(path, mode, uint64(dev))`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Same as above, platform ABI adaptation.
- **Risks:** Conversion assumptions rely on upstream dev encoding (`mkdev`) compatibility.
- **Study notes:** Small but critical for FreeBSD compile/runtime correctness.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/syscall_unix.go`
- **Purpose:** Unix syscall/metadata helpers for chroot, ownership, timestamps, mode/device helpers.
- **Important symbols/configuration:** `canChroot = os.Getuid()==0`; `chroot`; `chrMode/blkMode/mkdev/mkfifo`; `chmod/chown/lchown/lutimes`; `owner`; `sameDevice`.
- **Dependencies:** `os`, `syscall`, `time`, `golang.org/x/sys/unix`.
- **Integration role:** Backend used by `copier.go` for platform-specific filesystem operations.
- **Risks:** `canChroot` determined at process start; privilege changes later are not reflected. `sameDevice` is permissive-by-default when uncertain.
- **Study notes:** `lutimes` zero-time behavior defaults to `time.Now()`, which affects reproducibility unless caller sets timestamps.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/syscall_windows.go`
- **Purpose:** Windows compatibility layer with graceful fallbacks for unsupported Unix-like operations.
- **Important symbols/configuration:** `canChroot=false`; `chroot` no-op; `mkfifo/mknod` return `ENOSYS`; `chmod/chown/lchown` ignore `EWINDOWS`; `lutimes` skips symlinks.
- **Dependencies:** `os`, `syscall`, `time`, `golang.org/x/sys/windows`.
- **Integration role:** Allows shared copier logic to compile/run on Windows with reduced feature set.
- **Risks:** Metadata fidelity is reduced (owner unresolved, symlink time updates skipped, device nodes unsupported).
- **Study notes:** Behavior is intentionally best-effort rather than parity with Unix semantics.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/xattrs.go`
- **Purpose:** Extended-attribute read/write support on Unix-like systems with filtering policy.
- **Important symbols/configuration:**  
  `xattrsSupported=true`; include patterns `security.capability`, `security.ima`, `user.*`; exclude `user.overlay.*`; `Lgetxattrs`/`Lsetxattrs`; size-growth loops up to 64 MiB; rootless special-case warning for `security.ima`.
- **Dependencies:** `golang.org/x/sys/unix`, `go.podman.io/storage/pkg/unshare`, `logrus`, stdlib path/string/syscall.
- **Integration role:** `Get` serializes selected xattrs into tar PAX headers; `Put` restores them.
- **Risks:** Xattr value treated as string (binary-safe in Go strings, but easy to misuse conceptually); large-xattr limits may fail on unusual files; unsupported xattrs can fail `Put` unless ignored.
- **Study notes:** The relevance filter is a security/portability boundary; changes here alter what metadata crosses image/layer boundaries.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/copier/xattrs_unsupported.go`
- **Purpose:** Stub xattr implementation for unsupported OSes.
- **Important symbols/configuration:** `xattrsSupported=false`; `Lgetxattrs` returns nil,nil; `Lsetxattrs` no-op.
- **Dependencies:** none beyond package.
- **Integration role:** Keeps feature-gated behavior consistent and compile-safe across platforms.
- **Risks:** Silent metadata loss for xattrs on these platforms.
- **Study notes:** Callers relying on capabilities/IMA labels should account for this platform gap.

