# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_unsupported.go

Source group: `group-037546-dec331d951ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chown.go`

- **Purpose:** Provides map-based ownership rewriting for layer filesystems by walking a tree and applying UID/GID remaps via a reexec helper process.
- **Important symbols/config:**
  - `chownByMapsCmd` + `init()` registration with `reexec`.
  - `chownByMapsMain()` reads JSON `[4][]idtools.IDMap` from stdin, enters target root (`chrootOrChdir`), then `pwalkdir.Walk(".")` and `LChown`.
  - `ChownPathByMaps(path, toContainer, toHost)` marshals mapping state and runs reexec command.
  - `naiveLayerIDMapUpdater` implements `LayerIDMapUpdater` via mount/get/put + `ChownPathByMaps`.
- **Dependencies:** `idtools` for ID mapping; `reexec` for subprocess execution; `pwalkdir` for filesystem traversal; platform-specific `newLChowner` and `chrootOrChdir`.
- **Integration role:** Default/fallback ID-shifting implementation used by drivers that don’t provide native shifting (`SupportsShifting` hardcoded `false`).
- **Risks:** Reexec/chroot behavior is privilege-sensitive; errors are surfaced via combined stderr/stdout text; full tree walk can be expensive on large layers.
- **Study notes:** Mapping pipeline is host -> container (`toContainer`) -> host (`toHost`), allowing transition between host mapping schemes.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chown_darwin.go`

- **Purpose:** Darwin-specific `LChown` implementation with inode de-duplication to avoid repeated chown on hard-linked files.
- **Important symbols/config:**
  - `platformChowner.inodes map[inode]bool` tracks seen `(dev, ino)`.
  - `LChown` performs remap, preserves `security.capability` xattr, reapplies setuid/setgid bits after chown.
- **Dependencies:** `syscall.Stat_t`, `idtools` mapping methods, `system` package wrappers (`Lgetxattr`, `Lchown`, `Chmod`, `Lsetxattr`).
- **Integration role:** Called from `chown.go` traversal through `newLChowner()` abstraction.
- **Risks:** Capability/xattr handling may vary by filesystem/platform support; partial failures can leave metadata changed but xattrs unset.
- **Study notes:** Handles UID/GID `0` specially when first mapping step fails, to tolerate imperfect parent-layer mapping history.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chown_unix.go`

- **Purpose:** Non-Windows/non-Darwin `LChown` implementation with hardlink-preserving behavior under copy-up filesystems.
- **Important symbols/config:**
  - `platformChowner.inodes map[inode]string` stores first path per inode.
  - If inode already seen: remove current path and hardlink to original (`os.Link`) instead of re-chowning.
  - Lock is held across chown for multi-link files (`st.Nlink > 1`) to reduce copy-up races.
- **Dependencies:** `syscall.Stat_t`, `idtools`, `system` xattr/chown/chmod APIs.
- **Integration role:** Linux/Unix path for map-based ownership rewrite in `ChownPathByMaps`.
- **Risks:** `os.Remove` + `os.Link` assumes link recreation is valid for that path; race/copy-up semantics remain FS-dependent; xattr errors other than allowed set abort operation.
- **Study notes:** This file encodes a correctness workaround for overlay-like inode instability (`index=off`) to preserve hardlink semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chown_windows.go`

- **Purpose:** Windows stub for `LChown`.
- **Important symbols/config:** `LChown` always returns `PathError{Err: syscall.EWINDOWS}`.
- **Dependencies:** `os`, `syscall`, `idtools` type presence only.
- **Integration role:** Satisfies platform interface; indicates ownership shifting unsupported on Windows path.
- **Risks:** Any caller expecting functional chown must handle this hard failure.
- **Study notes:** Behavior is explicit and fail-fast rather than no-op.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chroot_unix.go`

- **Purpose:** Unix helper for entering layer root before relative-path traversal.
- **Important symbols/config:** `chrootOrChdir(path)` does `syscall.Chroot(path)` then `syscall.Chdir("/")`.
- **Dependencies:** `syscall`, `os`.
- **Integration role:** Used by reexec chown helper to contain traversal scope.
- **Risks:** Requires privilege/capability for `chroot`; failure aborts entire reexec operation.
- **Study notes:** Despite comment suggesting chdir fallback, current implementation is strict chroot on non-Windows.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/chroot_windows.go`

- **Purpose:** Windows equivalent of path-rooting helper.
- **Important symbols/config:** `chrootOrChdir(path)` only runs `syscall.Chdir(path)`.
- **Dependencies:** `syscall`.
- **Integration role:** Allows shared calling code to compile; provides directory scoping without chroot support.
- **Risks:** No root jail semantics; path isolation weaker than Unix version.
- **Study notes:** Interface parity layer, not security-equivalent behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/counter.go`

- **Purpose:** Thread-safe reference counting for driver `Get`/`Put` mount lifecycle.
- **Important symbols/config:**
  - `RefCounter{counts, mu, checker}`.
  - `Increment`/`Decrement` call shared `incdec`.
  - First touch checks `checker.IsMounted(path)` and seeds count if already mounted externally.
  - Subsequent mismatch (`!IsMounted`) resets count to `0` for external unmount reconciliation.
- **Dependencies:** `Checker` interface from `driver.go`; `sync.Mutex`.
- **Integration role:** Defensive accounting against out-of-process mount/unmount events (e.g., cleanup tools).
- **Risks:** Correctness relies on checker fidelity and mount visibility timing.
- **Study notes:** Counter entries are deleted when count <= 0 to avoid stale state buildup.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver.go`

- **Purpose:** Core graphdriver API definitions, registration/lookup, driver selection, and shared helper utilities.
- **Important symbols/config:**
  - Enums/types: `FsMagic`, `SyncMode`, `Differ*` types, `Options`, `MountOpts`, `ApplyDiffOpts`.
  - Interfaces: `ProtoDriver`, `DiffDriver`, `LayerIDMapUpdater`, `Driver`, plus experimental extension interfaces.
  - Registry functions: `Register`, `MustRegister`, `GetDriver`, `New`, `ScanPriorDrivers`.
  - Error sentinels: `ErrNotSupported`, `ErrPrerequisites`, `ErrIncompatibleFS`, `ErrLayerUnknown`.
  - `driverPut` deferred unmount error combiner.
- **Dependencies:** logging (`logrus`), filesystem/path utilities, id mapping, tempdir/dedup/archive abstractions, tar-split storage.
- **Integration role:** Central contract layer for all storage backends and selection logic across platforms.
- **Risks:** Driver auto-selection can fail hard with mixed prior-state directories; plugin/builtin assumptions tied to registry correctness.
- **Study notes:** `New` prioritizes existing on-disk driver state before preference order, preventing silent “image disappearance” on driver mismatch.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_darwin.go`

- **Purpose:** Darwin platform defaults for driver priority and filesystem magic probing.
- **Important symbols/config:** `Priority = []{"vfs"}`; `GetFSMagic` returns `FsMagicUnsupported`.
- **Dependencies:** none beyond package scope.
- **Integration role:** Forces conservative backend choice on Darwin.
- **Risks:** No FS-type differentiation; advanced backend auto-selection unavailable.
- **Study notes:** Darwin path intentionally minimal compared to Linux/FreeBSD.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_freebsd.go`

- **Purpose:** FreeBSD FS magic constants, priority ordering, and mount-check helpers.
- **Important symbols/config:**
  - `FsMagicZfs`, `Priority = {"zfs","vfs"}`, `FsNames` map.
  - `NewDefaultChecker`/`defaultChecker` using `mount.Mounted`.
  - `Mounted(fsType, mountPath)` compares `unix.Statfs().Type`.
- **Dependencies:** `golang.org/x/sys/unix`, `go.podman.io/storage/pkg/mount`.
- **Integration role:** Platform-specific mount-state and filesystem compatibility plumbing for driver logic/refcount checker.
- **Risks:** Comment says “No-op on FreeBSD” but implementation does perform mount checks; potential doc drift/confusion.
- **Study notes:** FreeBSD keeps logic simpler than Linux (no explicit mountpoint parent-device check).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_linux.go`

- **Purpose:** Linux FS magic catalog, preferred driver order, filesystem detection, and mount check utilities.
- **Important symbols/config:**
  - Large `FsMagic*` constant set and `FsNames` mapping.
  - `Priority = {"overlay","btrfs","zfs","vfs"}`.
  - `GetFSMagic` via `unix.Statfs(filepath.Dir(rootpath))`.
  - `NewFsChecker`/`NewDefaultChecker`; `Mounted` verifies fs type then mountpoint (`isMountPoint` dev comparison).
- **Dependencies:** `unix`, `mount`, `logrus`, `filepath`.
- **Integration role:** Primary backend-selection and mount-observation support on Linux.
- **Risks:** Unknown FS magic only logged at debug level; mount detection depends on stat consistency and may be edge-case sensitive with bind mounts/namespace views.
- **Study notes:** `Mounted` is stronger than type check alone by requiring actual mountpoint semantics.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_solaris.go`

- **Purpose:** Solaris+cgo-specific driver defaults and ZFS mount detection.
- **Important symbols/config:**
  - cgo `statvfs` bridge (`getstatfs`), `Priority = {"zfs"}`, `FsMagicZfs`.
  - `Mounted` checks `f_basetype` byte sequence for `"zfs\0"`.
  - `GetFSMagic` currently returns `0, nil` (placeholder/non-implemented behavior).
- **Dependencies:** cgo/C stdlib, `mount` package, `logrus`.
- **Integration role:** Solaris support path constrained to ZFS assumptions.
- **Risks:** Manual C allocation and unchecked `statvfs` error path in helper; `GetFSMagic` stub can limit feature correctness.
- **Study notes:** Strongly platform-specialized and comparatively less complete than Linux module.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/driver_unsupported.go`

- **Purpose:** Fallback build target for unsupported OSes.
- **Important symbols/config:** `Priority = {"unsupported"}`, `GetFSMagic -> FsMagicUnsupported`.
- **Dependencies:** none.
- **Integration role:** Ensures compile-time completeness on non-target platforms.
- **Risks:** Runtime behavior depends on presence of an “unsupported” driver registration path elsewhere; likely yields not-supported errors.
- **Study notes:** Pure compatibility shim.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/fsdiff.go`

- **Purpose:** Implements generic diff/apply behavior (`DiffDriver`) atop any `ProtoDriver` via `NaiveDiffDriver`.
- **Important symbols/config:**
  - `ApplyUncompressedLayer` var points to `chrootarchive.ApplyUncompressedLayer` (overridable for tests/hooks).
  - `NewNaiveDiffDriver(driver, updater)` composes `ProtoDriver` + `LayerIDMapUpdater`.
  - `Diff`, `Changes`, `ApplyDiff`, `DiffSize` mount layers and delegate to `archive` package operations.
  - `Diff` includes 1-second timing hack to avoid mtime precision race in repeated operations.
  - Darwin-specific `ForceMask` default (`0700`) in apply path.
- **Dependencies:** archive/chrootarchive/idtools/unshare/ioutils/logrus/runtime/time.
- **Integration role:** Common fallback implementation when backend lacks native diff optimizations.
- **Risks:** Potential performance cost from full directory comparisons/tar operations; timing sleep can add latency; correct mount cleanup depends on deferred `driverPut`.
- **Study notes:** Critical adapter pattern: enables minimum-driver implementations to satisfy full `Driver` interface.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/jsoniter.go`

- **Purpose:** Centralizes JSON backend choice for this package.
- **Important symbols/config:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Used by files like `chown.go` for marshal/unmarshal without importing `encoding/json` directly.
- **Risks:** Behavior aims for stdlib compatibility but may still differ in edge cases/perf characteristics.
- **Study notes:** Package-level alias simplifies swapping JSON implementation across driver code.

