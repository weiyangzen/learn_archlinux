# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota_unsupported.go

Source group: `group-037549-337b92f4382d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/check.go`
- **Purpose:** Runtime kernel/filesystem capability probes for overlay features (`native diff` safety, `metacopy`, `volatile`, idmapped lower layers, data-only lower layers).
- **Important symbols/configuration:** `doesSupportNativeDiff`, `doesMetacopy`, `doesVolatile`, `supportsIdmappedLowerLayers`, `supportsDataOnlyLayers`; rootless path adds `userxattr`; probes rely on overlay xattrs like `opaque`, `redirect`, `metacopy`.
- **Dependencies:** `unix.Mount/Unmount`, `system.{Lsetxattr,Lgetxattr}`, `archive.GetOverlayXattrName`, `idmap`, `idtools`, `mount.ParseOptions`, `unshare`.
- **Integration role:** Feeds feature detection/caching in `overlay.go` to decide mount options and whether to fall back to naive diff behavior.
- **Risks:** Probe correctness depends on kernel semantics and xattr behavior; failures can disable optimizations globally; uses temp mounts and cleanup best-effort (warn on unmount/remove failures).
- **Study notes:** Native-diff check explicitly guards against old opaque-copy bug and `redirect_dir` behavior; metacopy probe treats `EINVAL/ENOTSUP` as “not supported” instead of hard failure.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/check_116.go`
- **Purpose:** Detect historical signs that storage was previously managed by a mount program (not pure kernel overlay).
- **Important symbols/configuration:** `scanForMountProgramIndicators(home)` scans for whiteout-prefix files and specific xattr prefixes (`user.fuseoverlayfs.*`, `user.containers.*`).
- **Dependencies:** `filepath.WalkDir`, `archive.WhiteoutPrefix`, `system.Llistxattr`.
- **Integration role:** Used by `SupportsNativeOverlay` to decide whether native overlay should be considered safe for an existing store.
- **Risks:** Full tree walk can be expensive on large stores; detection is heuristic and can produce conservative false positives.
- **Study notes:** Stops early once detected via `fs.SkipDir`, minimizing worst-case traversal after a hit.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/composefs.go`
- **Purpose:** Composefs/EROFS support: generate composefs blob from TOC+verity metadata and mount it via new mount APIs.
- **Important symbols/configuration:** `getComposeFsHelper`, `generateComposeFsBlob`, `hasACL`, `openBlobFile`, `openComposefsMount`, `mountComposefsBlob`; global `skipMountViaFile` caches kernel inability to mount EROFS directly from regular file (`ENOTBLK` fallback to loop device).
- **Dependencies:** external `mkcomposefs` binary, `dump.GenerateDump`, `fsverity.EnableVerity`, `loopback.AttachLoopDeviceRO`, `unix.Fsopen/Fsconfig/Fsmount/MoveMount`.
- **Integration role:** Called by driver diff/apply and lower-layer mount assembly when `use_composefs` is enabled.
- **Risks:** Hard dependency on helper binary and modern kernel mount APIs; loopback fallback adds device management complexity; partial failures can leave mount resources if cleanup paths regress.
- **Study notes:** ACL bit parsing is lightweight header inspection to decide `noacl` mount flag; fs-verity enable failure is non-fatal for unsupported kernels.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/jsoniter.go`
- **Purpose:** Package-level JSON codec alias.
- **Important symbols/configuration:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Used by reexec mount handshake (`mount.go`) without changing call sites to stdlib-like API.
- **Risks:** Subtle behavioral differences vs `encoding/json` are possible despite compatibility mode.
- **Study notes:** Minimal indirection file; useful grep anchor for JSON behavior choices in this package.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/mount.go`
- **Purpose:** Reexec-based mount helper to bypass page-size limits on overlay mount option strings.
- **Important symbols/configuration:** `mountOverlayFrom`, `mountOverlayFromMain`, `mountOptions`; registered command name `storage-mountfrom`.
- **Dependencies:** `reexec`, `unix.Mount`, `strings.SplitSeq`, `/proc/self/fd` descriptor-path shortening.
- **Integration role:** Invoked from `overlay.go` when computed `mountData` exceeds page size.
- **Risks:** Complex string reconstruction may mis-handle unusual option combinations; depends on fd lifetime and process-local cwd changes; any reexec failure surfaces as mount failure.
- **Study notes:** Handles data-only lower syntax (`::`) via empty-segment tracking; locks OS thread to keep mount namespace/thread-local assumptions stable.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/overlay.go`
- **Purpose:** Main overlay graphdriver implementation: init, capability checks/caching, layer lifecycle, mount/unmount, diff/apply, ID-mapping, composefs integration, additional layer stores, dedup.
- **Important symbols/configuration:** `Driver`, `overlayOptions`, `Init`, `parseOptions`, `SupportsNativeOverlay`, `supportsOverlay`, `get/Put`, `create/Remove`, `Diff/Changes/ApplyDiff`, `SupportsShifting`; constants like `linkDir`, `lowerFile`, `lowerLayersFile`, `maxDepth`, `idLength`.
- **Dependencies:** broad `go.podman.io/storage` stack (`graphdriver`, `idmap/idtools`, `archive`, `mount`, `quota`, `tempdir`, `staging_lockfile`, `dedup`, etc.), SELinux labeling, `unix` syscalls, optional external mount program (`fuse-overlayfs`).
- **Integration role:** Core storage backend registered as `overlay` and `overlay2`; orchestrates all per-layer filesystem operations for container/image layer management.
- **Risks:** Large surface area with many kernel/version-dependent branches; global cache vars (`useNaiveDiffOnly`, feature files) can hide runtime changes until cache reset; mount/unmount error handling is complex and race-sensitive; option parsing is strict and rejects unknown keys.
- **Study notes:** Strong backward-compat path (`lower-layers` preferred, `lower` retained); careful handling for additional image stores and composefs lower stacking; includes known locking caveat comment around `DiffSize`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota.go`
- **Purpose:** Quota-aware disk usage for writable layers when cgo/XFS quota support is built in.
- **Important symbols/configuration:** `ReadWriteDiskUsage` prefers `d.quotaCtl.GetDiskUsage`, falls back to scanning `diff`.
- **Dependencies:** `directory.DiskUsage`, quota controller in main driver.
- **Integration role:** Driver API reporting path for RW usage with better performance/accuracy on quota-enabled backends.
- **Risks:** Behavior differs by build/runtime quota availability; fallback may be slower on large trees.
- **Study notes:** Build-tag gated (`linux && cgo && !exclude_disk_quota`) so feature presence is compile-time variant-dependent.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/overlay_disk_quota_unsupported.go`
- **Purpose:** Non-cgo or quota-disabled implementation of RW disk usage.
- **Important symbols/configuration:** `ReadWriteDiskUsage` always computes via `directory.Usage(diff)`.
- **Dependencies:** `directory` package only.
- **Integration role:** Drop-in alternative for unsupported build targets.
- **Risks:** No quota fast path; potentially higher IO cost.
- **Study notes:** Keeps API stable across build variants with different internals.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/overlay_unsupported.go`
- **Purpose:** Non-Linux stub.
- **Important symbols/configuration:** `SupportsNativeOverlay` returns `(false, nil)`.
- **Dependencies:** none.
- **Integration role:** Cross-platform build compatibility; disables native overlay detection outside Linux.
- **Risks:** Silent “unsupported” by design; callers must distinguish unsupported vs error elsewhere.
- **Study notes:** Build-tag separation keeps Linux-only syscall code out of non-Linux builds.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/drivers/overlay/randomid.go`
- **Purpose:** Random short ID generation for layer link names (`l/<id>` indirection).
- **Important symbols/configuration:** `generateID(l int)`, retry logic (`maxretries=9`, incremental sleep), base32 encoding.
- **Dependencies:** `crypto/rand`, `io.ReadFull`, `unix` errno checks.
- **Integration role:** Used during layer creation to produce bounded-length link identifiers that help keep mount option strings under page-size constraints.
- **Risks:** Panics if RNG repeatedly fails beyond retry policy; retry heuristic treats `EPERM` as entropy-exhaustion signal.
- **Study notes:** ID length policy is coordinated with mount-data-size constraints defined in `overlay.go` (`idLength=26`).

