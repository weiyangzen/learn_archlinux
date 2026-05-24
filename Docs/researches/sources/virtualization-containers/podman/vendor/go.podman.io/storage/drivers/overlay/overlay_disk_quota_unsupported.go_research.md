# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota_unsupported.go

Source group: `group-035741-83ac533d5b81`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `check.go`
**Purpose**
- Runtime capability probes for Linux overlayfs behavior before enabling fast paths.
- Detects kernel/filesystem quirks that affect correctness/performance (`native diff`, `metacopy`, `volatile`, idmapped lower layers, data-only layers).

**Important symbols/config**
- `doesSupportNativeDiff(d, mountOpts) error`: rejects native diff when opaque-copy-up bug or `redirect_dir` behavior is detected.
- `doesMetacopy(d, mountOpts) (bool, error)`: test-mounts and checks `overlay.metacopy` xattr.
- `doesVolatile(d) (bool, error)`: probes `volatile` mount option.
- `supportsIdmappedLowerLayers(home) (bool, error)`: uses userns + idmapped mount, then overlay mount.
- `supportsDataOnlyLayers(home) (bool, error)`: probes `lowerdir=a::b` with `metacopy=on`.
- Rootless path adds `userxattr`.

**Dependencies**
- `golang.org/x/sys/unix` mount/unmount/fs syscalls.
- Storage helpers: `archive` (overlay xattr names), `system` xattr ops, `idmap`, `idtools`, `mount.ParseOptions`, `unshare`.

**Integration role**
- Called by driver init/capability-cache paths in `overlay.go` to decide mount options and fallback strategies.

**Risks**
- Probe logic is highly kernel-version and mount-option sensitive.
- Assumes specific xattr semantics (`opaque`, `redirect`, `metacopy`) and error typing (`*os.LinkError` cast).
- Probe mounts/unmounts can leave residue on abnormal failures.

**Study notes**
- Understand why `EXDEV` on rename is interpreted as “no redirect_dir”.
- Track interaction between global `mountOpts` and probe defaults.

---

## `check_116.go`
**Purpose**
- Detects whether existing storage content indicates prior use of a mount program (not native overlay semantics).

**Important symbols/config**
- `scanForMountProgramIndicators(home) (detected bool, err error)`:
  - looks for whiteout filename prefix (`archive.WhiteoutPrefix`);
  - scans dir xattrs for `user.fuseoverlayfs.*` and `user.containers.*`.

**Dependencies**
- `filepath.WalkDir`, `system.Llistxattr`, `archive.WhiteoutPrefix`.

**Integration role**
- Used by `SupportsNativeOverlay` to persist `.has-mount-program` and avoid switching semantics unexpectedly.

**Risks**
- Full tree walk cost on large stores.
- False negatives if indicators are absent or inaccessible.
- Error behavior depends on xattr support (`ENOTSUP` tolerated).

**Study notes**
- This is migration-safety logic, not feature probing.

---

## `composefs.go`
**Purpose**
- Composefs/EROFS blob generation and mounting support for overlay lower layers.

**Important symbols/config**
- Global state:
  - `composeFsHelperOnce`, `composeFsHelperPath` cache `mkcomposefs`.
  - `skipMountViaFile` caches kernel inability to mount EROFS directly from file (`ENOTBLK` fallback).
- `generateComposeFsBlob(...)`:
  - creates `composefs.blob` using `dump.GenerateDump` + `mkcomposefs`.
  - attempts `fsverity.EnableVerity`.
- `hasACL(path)` reads EROFS header flags (`LCFS_EROFS_FLAGS_HAS_ACL`).
- `openBlobFile(...)` mounts via fsopen/fsconfig/fsmount API.
- `openComposefsMount`, `mountComposefsBlob` perform fallback and attach mount to target.

**Dependencies**
- External binary `mkcomposefs`.
- `loopback`, `fsverity`, `chunked/dump`, Linux mount API (`Fsopen`, `Fsconfig*`, `Fsmount`, `MoveMount`).

**Integration role**
- Used by overlay driver when `use_composefs` is enabled and when reading composefs-backed diffs.

**Risks**
- Tight coupling to modern kernel APIs and helper binary availability.
- Subtle ACL/noacl behavior from header parsing.
- Fallback path complexity (direct file vs loop device) and error-path fd handling.

**Study notes**
- Key design is content-addressed blob + verity + read-only EROFS mount injection.

---

## `jsoniter.go`
**Purpose**
- Centralizes JSON codec choice for this package.

**Important symbols/config**
- `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.

**Dependencies**
- `github.com/json-iterator/go`.

**Integration role**
- Used by `mount.go` reexec IPC encode/decode.

**Risks**
- Behavioral differences from stdlib are minimized by compatibility config, but still a compatibility surface.

**Study notes**
- Small indirection makes swapping codec package-wide trivial.

---

## `mount.go`
**Purpose**
- Reexec helper to perform overlay mounts from a specific working directory and handle oversized mount data.

**Important symbols/config**
- `reexec.Register("storage-mountfrom", mountOverlayFromMain)`.
- `mountOverlayFrom(...)`: parent process sends `mountOptions` JSON over stdin to child.
- `mountOverlayFromMain()`:
  - locks OS thread;
  - `chdir` to provided home;
  - mounts directly if label/options fit page size;
  - if too long, rewrites `lowerdir` entries using opened FDs and `/proc/self/fd` to shrink argument length.

**Dependencies**
- `reexec`, `json` var from `jsoniter.go`, `unix.Mount`, fd ops.

**Integration role**
- Called by `overlay.go` when `mountData` exceeds page size for native overlay mount.

**Risks**
- Complex option-string reconstruction; malformed combinations possible.
- Reliance on kernel page-size constraint and fd-based relative path semantics.
- Any decode/pipe failure aborts mount path.

**Study notes**
- Critical for deep layer stacks where `lowerdir=` length explodes.

---

## `overlay.go`
**Purpose**
- Core Podman storage `overlay` graphdriver implementation (init, feature detection/cache, layer lifecycle, mount/unmount, diff/apply, additional stores, composefs, idmapped support).

**Important symbols/config**
- Registration: `graphdriver.MustRegister("overlay"/"overlay2", Init)`.
- Core types:
  - `overlayOptions` (`mount_program`, `mountopt`, quotas, `use_composefs`, `force_mask`, `sync`, etc.).
  - `Driver` state (homes, refcounter, feature flags, quotas, staging lock map).
- Feature cache helpers:
  - `cachedFeatureCheck/Record`, keys like `overlay`, `metacopy(...)`, `native-diff(...)`, `volatile`, `idmapped-lower-dir`, `dataonly-layers`.
- Capability gates:
  - `SupportsNativeOverlay`, `supportsOverlay`, `useNaiveDiff`, `SupportsShifting`.
- Layer metadata/files:
  - `lower`, `lower-layers`, `link`, `diff`, `merged`, `work`, `l/` symlink shortener.
- Mount path:
  - `Get/get` builds lowerdir set, handles composefs lowers, rootless `userxattr`, volatile, idmapped mounts, mount-program fallback, oversized mount-data via `mountOverlayFrom`.
- Data operations:
  - `Create/CreateReadWrite`, `Remove/DeferredRemove`, `Diff/Changes/DiffSize`, `ApplyDiff*`, staging/commit.
- Additional layer store:
  - lookup by TOC/ref/ID, notify use/release via `use` file / `rmdir`.
- Composefs integration:
  - blob generation in apply path, composefs mount in lower resolution and diff getter.

**Dependencies**
- Broadly across storage internals: `graphdriver`, `quota`, `idtools/idmap`, `archive/chrootarchive`, `tempdir`, `staging_lockfile`, `mount`, `unshare`, SELinux labeling, dedup, composefs helpers, unix syscalls.

**Integration role**
- Central integration point between container layer semantics and Linux overlay/fuse-overlayfs/composefs kernel/userspace capabilities.

**Risks**
- Very high complexity: many conditional behaviors (rootless/rootful, mount program vs native, composefs, idmapped).
- Global mutable state (`useNaiveDiffOnly`, cached feature files) can affect cross-driver-instance behavior.
- Locking caveat explicitly noted (`DiffSize` exclusive-lock TODO).
- Option-string assembly and page-size constraints are fragile areas.
- Additional store path/symlink assumptions require careful absolute-path handling.

**Study notes**
- Follow `Init -> feature probes/cache -> Get/Put -> Diff/ApplyDiff` as primary control flow.
- `lower-layers` is the modern canonical ancestry representation; `lower` retained for compatibility.

---

## `overlay_disk_quota.go`
**Purpose**
- Disk usage for writable layers with XFS quota acceleration when available.

**Important symbols/config**
- Build tag requires `linux && cgo && !exclude_disk_quota`.
- `ReadWriteDiskUsage(id)`:
  - uses `d.quotaCtl.GetDiskUsage(d.dir(id), usage)` if quota controller exists;
  - fallback to `directory.Usage(<diff>)`.

**Dependencies**
- `directory` package and `quotaCtl` from driver state.

**Integration role**
- Runtime accounting path for writable layer disk usage.

**Risks**
- Quota controller availability/config determines accuracy/perf profile.

**Study notes**
- This is the “enhanced” variant selected by build tags.

---

## `overlay_disk_quota_unsupported.go`
**Purpose**
- Fallback disk usage implementation when cgo/disk quota support is unavailable.

**Important symbols/config**
- Build tag `linux && (!cgo || exclude_disk_quota)`.
- `ReadWriteDiskUsage(id)` always scans `diff` directory.

**Dependencies**
- `directory.Usage`.

**Integration role**
- Keeps API consistent across build environments.

**Risks**
- Potentially slower and less precise than quota-backed usage for large trees.

**Study notes**
- Behavior parity at interface level, not performance parity.

---

## `overlay_unsupported.go`
**Purpose**
- Non-Linux stub.

**Important symbols/config**
- Build tag `!linux`.
- `SupportsNativeOverlay(...)` returns `(false, nil)`.

**Dependencies**
- None.

**Integration role**
- Prevents overlay capability enablement on unsupported OSes.

**Risks**
- None significant; explicit disable path.

**Study notes**
- Minimal portability shim.

---

## `randomid.go`
**Purpose**
- Generates random short IDs (used for layer link names under `l/`).

**Important symbols/config**
- `generateID(l int) string`:
  - reads cryptographic randomness, base32-encodes, truncates to requested length.
  - retry/backoff on transient entropy errors (`EPERM`) up to bounded retries.
- `retryOnError(err)` unwraps `*os.PathError` and checks `syscall.Errno`.

**Dependencies**
- `crypto/rand`, `base32`, `unix` errno checks, `logrus`.

**Integration role**
- Supplies compact random identifiers to keep overlay mount lowerdir strings shorter.

**Risks**
- Panics if RNG repeatedly fails beyond retry policy.
- Assumes `EPERM` as retryable entropy condition.

**Study notes**
- ID length is tuned elsewhere (`idLength=26`) against mount-data/page-size constraints.

