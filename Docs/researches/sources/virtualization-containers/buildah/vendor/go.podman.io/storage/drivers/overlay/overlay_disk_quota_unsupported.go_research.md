# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota_unsupported.go

Source group: `group-028012-2d74b03e7418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/check.go`
- **Purpose:** Runtime capability probes for Linux overlayfs behavior before enabling optimized paths.
- **Important symbols/configuration:** `doesSupportNativeDiff`, `doesMetacopy`, `doesVolatile`, `supportsIdmappedLowerLayers`, `supportsDataOnlyLayers`; rootless adds `userxattr`; feature tests rely on temp test mounts and overlay xattrs (`opaque`, `redirect`, `metacopy`).
- **Dependencies:** `golang.org/x/sys/unix` mount syscalls, Podman storage helpers (`archive`, `idmap`, `idtools`, `mount`, `system`, `unshare`), `logrus`.
- **Integration role:** Called from driver init/capability caching in `overlay.go` to decide native diff vs naive diff, metacopy usage, volatile option use, idmapped mount shifting, data-only lower syntax.
- **Risks:** Heavy reliance on kernel/filesystem semantics; errors from mount/xattr probe can disable optimizations. A few type assertions on error types are brittle (e.g., rename path handling assumes `*os.LinkError`).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/check_116.go`
- **Purpose:** Detect existing on-disk indicators that storage was previously managed via mount program (e.g., fuse-overlayfs style metadata).
- **Important symbols/configuration:** `scanForMountProgramIndicators`; checks whiteout name prefix and xattrs with `user.fuseoverlayfs.` / `user.containers.` prefixes.
- **Dependencies:** `filepath.WalkDir`, `archive.WhiteoutPrefix`, `system.Llistxattr`.
- **Integration role:** Used by `SupportsNativeOverlay` to decide whether to force mount-program mode compatibility.
- **Risks:** Walk aborts on filesystem errors; large stores may make this expensive on first run.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/composefs.go`
- **Purpose:** Composefs/EROFS blob lifecycle: generate blob from TOC+verity data and mount it.
- **Important symbols/configuration:** `getComposeFsHelper` (`mkcomposefs` lookup), `generateComposeFsBlob`, `hasACL`, `openBlobFile`, `openComposefsMount`, `mountComposefsBlob`; `skipMountViaFile` caches kernel inability to mount EROFS directly from regular file (fallback to loop device).
- **Dependencies:** external `mkcomposefs`; `fsverity`, `loopback`, Linux fsopen/fsconfig/fsmount/movemount syscalls.
- **Integration role:** Used by overlay driver when `use_composefs` is enabled; composefs layers are mounted and combined into lowerdir logic.
- **Risks:** External binary dependency and kernel feature dependency; subtle fd/mount lifetime handling; ACL flag parsing assumes expected blob header layout.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/jsoniter.go`
- **Purpose:** Package-level JSON encoder/decoder shim.
- **Important symbols/configuration:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Used by reexec IPC (`mount.go`) for structured option passing while keeping stdlib-compatible behavior.
- **Risks:** Behavior should mostly mirror stdlib, but still an alternate JSON implementation.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/mount.go`
- **Purpose:** Reexec-based overlay mount helper for oversized mount option strings.
- **Important symbols/configuration:** `mountOverlayFrom`, `mountOverlayFromMain`, reexec command name `storage-mountfrom`; page-size check; compaction of `lowerdir` by opening lower paths and using `/proc/self/fd/<n>`.
- **Dependencies:** `reexec`, `unix.Mount`, `strings.SplitSeq`.
- **Integration role:** Used by `overlay.go` when mount data exceeds kernel page-size limit and normal mount syscall would fail.
- **Risks:** Complex option parsing/reassembly; if mount data still too large, hard failure; fd-based lowerdir rewrite is Linux-specific and easy to regress.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/overlay.go`
- **Purpose:** Core overlay graphdriver implementation (registration, capability checks, layer lifecycle, mount/unmount, diff/apply, additional stores, composefs integration, idmapped shifting).
- **Important symbols/configuration:** `Driver`, `overlayOptions`, constants like `linkDir`, `lowerFile`, `lowerLayersFile`, `maxDepth`, `mountProgramFlagFile`; key flows: `Init`, `parseOptions`, `SupportsNativeOverlay`, `supportsOverlay`, `Get`/`Put`, `Create`/`Remove`, `Diff`/`Changes`/`ApplyDiff`, additional layer APIs, feature cache files under `runhome`.
- **Dependencies:** Podman storage graphdriver framework and many helper packages (`archive`, `idmap/idtools`, `mount`, `quota`, `dedup`, `tempdir`, SELinux label helpers, etc.), plus Linux syscalls.
- **Integration role:** This is the primary storage backend for overlay/overlay2; all other files support this file’s capability probes and specialized mount paths.
- **Risks:** Very high complexity and many kernel-dependent branches. Notable risk points: global `useNaiveDiffOnly` decided once per process, long/fragile mount option assembly, lock-sensitivity (explicit TODO around `DiffSize` locking), and additional-store indirection (symlink/path correctness critical).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota.go`
- **Purpose:** cgo-enabled disk-usage path with XFS quota preference.
- **Important symbols/configuration:** `ReadWriteDiskUsage`; if `quotaCtl` exists use `GetDiskUsage`, else fallback to scanning `diff`.
- **Dependencies:** `directory.DiskUsage`, quota control from driver state.
- **Integration role:** Runtime RW layer usage reporting optimized for XFS project quotas.
- **Risks:** Depends on quota controller availability and correctness; fallback may be slower.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota_unsupported.go`
- **Purpose:** Non-cgo / disk-quota-excluded fallback implementation.
- **Important symbols/configuration:** same `ReadWriteDiskUsage` signature; always uses `directory.Usage(diff)`.
- **Dependencies:** `directory` package only.
- **Integration role:** Build-tag alternative preserving API on platforms/builds without quota support.
- **Risks:** No quota-optimized path; potentially expensive for large layers.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/overlay_unsupported.go`
- **Purpose:** Non-Linux stub.
- **Important symbols/configuration:** `SupportsNativeOverlay` returns `(false, nil)`.
- **Dependencies:** none beyond package.
- **Integration role:** Keeps cross-platform compile behavior deterministic.
- **Risks:** None beyond expected “unsupported” behavior.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/drivers/overlay/randomid.go`
- **Purpose:** Random short ID generation for layer link names.
- **Important symbols/configuration:** `generateID(l int)` uses cryptographic RNG + base32; retry/backoff policy via `retryOnError`; `idLength` consumed from `overlay.go`.
- **Dependencies:** `crypto/rand`, `logrus`, `unix` errno constants.
- **Integration role:** Creates compact per-layer link IDs under `l/` to keep mount option strings within syscall limits.
- **Risks:** On persistent RNG failure it panics (process-fatal); retry condition only handles specific errno patterns.

