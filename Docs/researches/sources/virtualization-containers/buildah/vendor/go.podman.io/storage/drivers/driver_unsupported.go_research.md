# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_unsupported.go

Source group: `group-028009-9e9f496eec18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chown.go`
- Purpose: Implements ID-remap ownership shifting by walking a layer tree and `lchown`-ing entries via host/container mapping transforms.
- Important symbols/config: `chownByMapsCmd` reexec entry, `chownByMapsMain()`, `ChownPathByMaps()`, `naiveLayerIDMapUpdater`, `UpdateLayerIDMap()`, `SupportsShifting() -> false`.
- Dependencies: `reexec`, `idtools.IDMappings`, `pwalkdir.Walk`, package-level `json` (from `jsoniter.go`), platform hooks `newLChowner()` and `chrootOrChdir()`.
- Integration role: Provides default (naive) `LayerIDMapUpdater` for drivers that cannot do native shiftfs/idmapped mounts; invoked after layer population and before normal mount lifecycle.
- Risks/study notes: Reexec/chroot path is security-sensitive; error surface includes marshaling and subprocess output parsing; correctness depends on platform `LChown` behavior and map quality.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chown_darwin.go`
- Purpose: Darwin-specific `LChown` implementation for remapping ownership while avoiding duplicate work on hardlinks.
- Important symbols/config: `platformChowner{mutex,inodes map[inode]bool}`, `inode{Dev,Ino}`, `LChown()`.
- Dependencies: `syscall.Stat_t`, `idtools` mapping APIs, `system.Lgetxattr/Lchown/Chmod/Lsetxattr`.
- Integration role: Plugged by `newLChowner()` into generic walker in `chown.go`.
- Risks/study notes: No hardlink recreation optimization (only skip repeated inode); capability xattr restoration is best-effort around platform support; mapping failures for non-root IDs are hard errors.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chown_unix.go`
- Purpose: Non-Darwin Unix `LChown` with hardlink-preservation logic and race mitigation.
- Important symbols/config: `platformChowner` tracks `inode -> first path`; lock held longer when `Nlink > 1`; relinks repeated inodes (`os.Remove` + `os.Link`) instead of rechown.
- Dependencies: `syscall.Stat_t`, `idtools`, `system` xattr/chown/chmod helpers.
- Integration role: Core ownership-shift engine on Linux/FreeBSD/Solaris-like builds used by `ChownPathByMaps`.
- Risks/study notes: Relink behavior can fail on unusual FS semantics/permissions; lock strategy avoids copy-up races but may increase contention; xattr read tolerates `ENOTSUP`/`EOVERFLOW`.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chown_windows.go`
- Purpose: Windows stub for `LChown`.
- Important symbols/config: `platformChowner` empty type; `LChown` returns `syscall.EWINDOWS`.
- Dependencies: `os.PathError`, `syscall`.
- Integration role: Satisfies interface on Windows where Unix ownership shifting is unsupported.
- Risks/study notes: Any caller expecting successful ID shift on Windows will fail by design.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chroot_unix.go`
- Purpose: Unix helper to isolate reexec process to target root via `chroot` + `chdir("/")`.
- Important symbols/config: `chrootOrChdir(path string)`.
- Dependencies: `syscall.Chroot`, `syscall.Chdir`.
- Integration role: Used by `chownByMapsMain()` before path walk to ensure relative traversal inside target tree.
- Risks/study notes: Requires privileges/capabilities; failure aborts remap.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/chroot_windows.go`
- Purpose: Windows fallback helper using only `chdir`.
- Important symbols/config: `chrootOrChdir(path string)` calls `syscall.Chdir`.
- Dependencies: `syscall`.
- Integration role: Keeps shared call sites buildable on Windows.
- Risks/study notes: No containment boundary equivalent to `chroot`; semantics differ significantly from Unix path isolation.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/counter.go`
- Purpose: Thread-safe mount reference counter for `Get/Put` tracking.
- Important symbols/config: `RefCounter`, `minfo{check,count}`, `Increment`, `Decrement`, internal `incdec`.
- Dependencies: `Checker` interface (`IsMounted`).
- Integration role: Detects external mount/unmount drift (e.g., cleanup outside process) and re-syncs counts.
- Risks/study notes: Correctness depends on checker accuracy/timeliness; negative/zero count triggers map entry deletion.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver.go`
- Purpose: Central driver abstraction, registration, selection, and common types/options for storage backends.
- Important symbols/config: `ProtoDriver`, `DiffDriver`, `LayerIDMapUpdater`, `Driver`; `Options`, `MountOpts`, `ApplyDiffOpts`; error sentinels (`ErrNotSupported`, etc.); `Priority`-based `New()`.
- Dependencies: archive/diff-related internal packages, `idtools`, `logrus`, tempdir/dedup utilities.
- Integration role: Backbone of driver lifecycle: register init funcs, discover prior state, choose backend, and normalize capability contracts.
- Risks/study notes: Driver auto-selection has state-sensitive behavior (multiple prior drivers -> hard error); API surface includes many experimental interfaces that may change.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_darwin.go`
- Purpose: Darwin platform defaults for driver priority and FS magic probing.
- Important symbols/config: `Priority = ["vfs"]`, `GetFSMagic()` returns `FsMagicUnsupported`.
- Dependencies: none beyond package types.
- Integration role: Forces conservative backend choice on macOS.
- Risks/study notes: No filesystem-type discrimination; capability-dependent drivers are effectively excluded.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_freebsd.go`
- Purpose: FreeBSD-specific FS constants, default driver order, and mount checking.
- Important symbols/config: `FsMagicZfs`, `Priority = ["zfs","vfs"]`, `FsNames`, `Mounted()`, `NewDefaultChecker()`.
- Dependencies: `golang.org/x/sys/unix`, `pkg/mount`.
- Integration role: Enables FS-aware checks and backend preference tuned for FreeBSD.
- Risks/study notes: Comment says “No-op” checker but implementation still calls `mount.Mounted`; verify intent vs comment drift.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_linux.go`
- Purpose: Linux FS magic catalog, default driver priority, and mountpoint/type checking.
- Important symbols/config: many `FsMagic*` constants, `Priority = ["overlay","btrfs","zfs","vfs"]`, `FsNames`, `GetFSMagic`, `Mounted`, `isMountPoint`, checker implementations.
- Dependencies: `unix.Statfs/Stat`, `pkg/mount`, `logrus`.
- Integration role: Supplies Linux backend selection heuristics and mount validation used by counters and drivers.
- Risks/study notes: Unknown fs magic only logs debug; mount checks rely on stat device comparison and may vary with bind mounts/special setups.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_solaris.go`
- Purpose: Solaris (cgo) FS/mount support, mainly for ZFS.
- Important symbols/config: `Priority=["zfs"]`, `FsMagicZfs`, `Mounted()` via C `statvfs` and `f_basetype` byte checks.
- Dependencies: cgo, `mount.Mounted`, `logrus`, C memory alloc/free.
- Integration role: Platform-specific mount/type detection feeding checker and driver viability.
- Risks/study notes: `GetFSMagic()` currently stubbed (`0,nil`); C interop and manual memory handling increase maintenance/safety burden.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/driver_unsupported.go`
- Purpose: Fallback for unsupported OS targets.
- Important symbols/config: `Priority=["unsupported"]`, `GetFSMagic()->FsMagicUnsupported`.
- Dependencies: none.
- Integration role: Ensures package compiles on non-covered platforms with explicit unsupported signaling.
- Risks/study notes: Runtime functionality depends on whether an “unsupported” driver is actually registered elsewhere.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/fsdiff.go`
- Purpose: Naive diff/apply implementation layered on top of minimal `ProtoDriver`.
- Important symbols/config: `NaiveDiffDriver`, `ApplyUncompressedLayer` variable hook, methods `Diff/Changes/ApplyDiff/DiffSize`.
- Dependencies: `archive`, `chrootarchive`, `idtools`, `unshare`, `ioutils`, `logrus`, `runtime`.
- Integration role: Supplies generic diff behavior to drivers lacking optimized native differ; bridges mount/get/put with tar-based filesystem operations.
- Risks/study notes: Includes 1-second timestamp synchronization hack after diff export; `ApplyDiff` behavior varies on Darwin (`ForceMask`), so mode semantics differ by OS.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/jsoniter.go`
- Purpose: Sets package-wide JSON codec alias.
- Important symbols/config: `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- Dependencies: `github.com/json-iterator/go`.
- Integration role: Used by `chown.go` (marshal/unmarshal config) and potentially other files in package without importing `encoding/json` directly.
- Risks/study notes: Compatibility mode aims for stdlib behavior, but still introduces third-party serialization dependency for critical control-plane data.

