# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_unsupported.go

Source group: `group-035738-92d4714e7878`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chown.go`
- **Purpose:** Implements ID-mapping-based ownership rewriting for a layer/tree by reexecing into `storage-chown-by-maps`, then walking files and calling platform-specific `LChown`.
- **Important symbols/config:** `chownByMapsCmd`, `chownByMapsMain()`, `ChownPathByMaps()`, `naiveLayerIDMapUpdater`, JSON payload shape `[4][]idtools.IDMap` (`toContainer` UIDs/GIDs + `toHost` UIDs/GIDs).
- **Dependencies:** `reexec` for self-exec isolation, `pwalkdir` for traversal, `idtools` for UID/GID conversions, `chrootOrChdir()` for relative-path safety.
- **Integration role:** Provides a generic `LayerIDMapUpdater` used by drivers via `NewNaiveLayerIDMapUpdater`; bridges high-level layer remap requests to per-file platform logic.
- **Risks:** Reexec/chroot failure blocks remapping; large trees can be expensive; output/error handling relies on subprocess stderr/stdout contract.
- **Study notes:** Track where `UpdateLayerIDMap` is invoked in layer lifecycle, and confirm assumptions about being called before diff/mount-sensitive operations.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chown_darwin.go`
- **Purpose:** Darwin-specific `LChown` implementation with inode dedupe to avoid processing hard links repeatedly.
- **Important symbols/config:** `platformChowner{inodes map[inode]bool}`, mapping pipeline `toContainer -> toHost`, capability xattr preservation (`security.capability`), SUID/SGID restore.
- **Dependencies:** `idtools`, `system` wrappers (`Lgetxattr`, `Lchown`, `Chmod`, `Lsetxattr`), `syscall.Stat_t`.
- **Integration role:** Used by generic chown walker from `chown.go` through `newLChowner()`.
- **Risks:** Inode dedupe skips repeated link paths (intentional) but behavior differs from Linux link-recreate strategy; xattr operations may be unsupported and are partially tolerated.
- **Study notes:** Compare Darwin behavior vs Linux for hard-link correctness under copy-up semantics.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chown_unix.go`
- **Purpose:** Non-Windows/non-Darwin ownership remap logic with hard-link handling designed for overlay/copy-up edge cases.
- **Important symbols/config:** `platformChowner{inodes map[inode]string}`, lock strategy around `st.Nlink > 1`, repeated inode path replaced via `os.Remove` + `os.Link`.
- **Dependencies:** `idtools` mapping calls, `system` xattr/chown/chmod wrappers, `syscall.Stat_t`.
- **Integration role:** Primary Unix implementation backing `ChownPathByMaps`.
- **Risks:** Link replacement path is sensitive to concurrent FS changes; xattr read tolerates `ENOTSUP`/`EOVERFLOW` but other errors abort.
- **Study notes:** Validate how this interacts with overlay `index=off` and confirm lock coverage is sufficient for multi-link files during copy-up.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chown_windows.go`
- **Purpose:** Windows stub: `LChown` unsupported.
- **Important symbols/config:** `LChown` returns `os.PathError{Err: syscall.EWINDOWS}`.
- **Dependencies:** `idtools` only for signature compatibility.
- **Integration role:** Keeps cross-platform interface complete while explicitly refusing unsupported op.
- **Risks:** Any caller expecting remap on Windows will fail hard.
- **Study notes:** Confirm higher layers gate ID-shift features on Windows to avoid runtime surprises.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chroot_unix.go`
- **Purpose:** Unix helper that enforces `chroot(path)` then `chdir("/")`.
- **Important symbols/config:** `chrootOrChdir(path)`; despite comment, implementation always attempts `Chroot`.
- **Dependencies:** `syscall.Chroot`, `syscall.Chdir`.
- **Integration role:** Used by reexec child in `chown.go` to constrain traversal context.
- **Risks:** Requires privileges/capabilities; mismatch between comment and behavior can mislead maintainers.
- **Study notes:** Check call sites for fallback expectations implied by comment text.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/chroot_windows.go`
- **Purpose:** Windows fallback helper uses only `Chdir(path)`.
- **Important symbols/config:** `chrootOrChdir(path)` implementation without chroot semantics.
- **Dependencies:** `syscall.Chdir`.
- **Integration role:** Provides path scoping best-effort for Windows builds.
- **Risks:** No isolation boundary equivalent to chroot.
- **Study notes:** Verify this is only used in contexts where Windows already lacks chown remap support.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/counter.go`
- **Purpose:** Thread-safe mount reference counter with reconciliation against real mount state.
- **Important symbols/config:** `RefCounter`, `Increment/Decrement`, `incdec`, `Checker.IsMounted`.
- **Dependencies:** `sync.Mutex`, pluggable `Checker`.
- **Integration role:** Supports driver `Get/Put` tracking; heals drift when unmount happens externally.
- **Risks:** Counts can transiently diverge under external actors; logic intentionally resets to 0 when mount no longer present.
- **Study notes:** Inspect where `RefCounter` is instantiated per driver and whether checker granularity matches mount model.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver.go`
- **Purpose:** Core driver framework: interfaces, registration, driver selection, option structs, and shared helpers.
- **Important symbols/config:** `Driver/ProtoDriver/DiffDriver/LayerIDMapUpdater`, `Options`, `MountOpts`, `ApplyDiffOpts`, `New()`, `Register()`, `GetDriver()`, `Priority` usage, sentinel errors (`ErrNotSupported`, etc.).
- **Dependencies:** logging (`logrus`), archive/dedup/tempdir/idtools/directory/fileutils internals.
- **Integration role:** Central contract and dispatch for all graph drivers; governs initialization flow and fallback strategy.
- **Risks:** Driver auto-selection can fail when multiple prior states exist; plugin/registration collisions panic via `MustRegister`; broad interfaces include experimental APIs that may shift.
- **Study notes:** Map actual driver registrations in this vendor tree and follow `New()` path for explicit vs implicit driver choice.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_darwin.go`
- **Purpose:** Darwin platform defaults.
- **Important symbols/config:** `Priority = ["vfs"]`, `GetFSMagic` returns `FsMagicUnsupported`.
- **Dependencies:** none beyond package-level types.
- **Integration role:** Narrows supported backend preference and avoids FS-type probing complexity.
- **Risks:** Limited backend choice (`vfs`) affects performance/features.
- **Study notes:** Confirm whether higher layers treat Darwin as intentionally limited rather than probe failure.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_freebsd.go`
- **Purpose:** FreeBSD FS constants/checkers and driver priority.
- **Important symbols/config:** `FsMagicZfs`, `Priority = ["zfs","vfs"]`, `Mounted()` via `unix.Statfs`, `NewDefaultChecker()` using `mount.Mounted`.
- **Dependencies:** `golang.org/x/sys/unix`, `pkg/mount`.
- **Integration role:** Supplies OS-specific mount/FS detection used by selection and mount checks.
- **Risks:** `defaultChecker` comment says no-op but implementation does real check via `mount.Mounted`; comment drift risk.
- **Study notes:** Validate behavior of `mount.Mounted` on FreeBSD and reconcile with comment.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_linux.go`
- **Purpose:** Linux FS magic catalog, driver priority, mount/type detection helpers.
- **Important symbols/config:** extensive `FsMagic*` constants, `Priority = ["overlay","btrfs","zfs","vfs"]`, `FsNames`, `GetFSMagic`, `Mounted`, `isMountPoint`, `NewFsChecker`, `NewDefaultChecker`.
- **Dependencies:** `unix.Statfs/Stat`, `pkg/mount`, `logrus`.
- **Integration role:** Critical for backend selection/prereq validation and mount-state checks.
- **Risks:** FS magic map may lag new filesystems; `isMountPoint` heuristic relies on device change and can misclassify edge mounts.
- **Study notes:** Compare this table with kernel-supported fs list and check where unsupported magic impacts driver init decisions.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_solaris.go`
- **Purpose:** Solaris-specific priority/checking with cgo-based `statvfs` probe (currently ZFS-focused).
- **Important symbols/config:** cgo `getstatfs`, `Priority = ["zfs"]`, `Mounted()` checks `f_basetype` bytes for `"zfs"`, `GetFSMagic` currently returns `0,nil`.
- **Dependencies:** cgo, `pkg/mount`, `logrus`.
- **Integration role:** Provides minimal Solaris compatibility hooks for graphdriver framework.
- **Risks:** `GetFSMagic` stub may limit FS-type-driven logic; C allocation/interop adds portability and safety surface.
- **Study notes:** Investigate whether `GetFSMagic` is intentionally unused on Solaris or technical debt.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/driver_unsupported.go`
- **Purpose:** Fallback build for unsupported OSes.
- **Important symbols/config:** `Priority = ["unsupported"]`, `GetFSMagic => FsMagicUnsupported`.
- **Dependencies:** none.
- **Integration role:** Keeps package buildable where no real backend support exists.
- **Risks:** Any runtime usage will fail to find a practical driver.
- **Study notes:** Confirm caller UX/error quality when this build target is used.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/fsdiff.go`
- **Purpose:** Naive diff/apply implementation layered on top of `ProtoDriver`, enabling full `Driver` behavior when backend lacks native diffing.
- **Important symbols/config:** `NaiveDiffDriver`, `NewNaiveDiffDriver`, `Diff`, `Changes`, `ApplyDiff`, `DiffSize`, overridable `ApplyUncompressedLayer`.
- **Dependencies:** `archive`, `chrootarchive`, `ioutils`, `idtools`, `unshare`, `logrus`, runtime OS check for Darwin `ForceMask`.
- **Integration role:** Core compatibility adapter used by many drivers to satisfy diff APIs.
- **Risks:** Timestamp precision hack (`sleep until next second`) can affect latency; naive directory comparison may be slower on large layers; relies on correct `Get/Put` lifecycle.
- **Study notes:** Trace which concrete drivers wrap with `NaiveDiffDriver` vs providing optimized differ paths.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/jsoniter.go`
- **Purpose:** Centralizes JSON implementation alias for this package.
- **Important symbols/config:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Lets package call `json.Marshal/Unmarshal` with jsoniter backend while preserving stdlib-compatible behavior.
- **Risks:** Subtle behavior/perf differences from stdlib can still surface in edge cases.
- **Study notes:** Useful to remember when auditing serialization behavior in `chown.go` and other files using package-level `json`.

