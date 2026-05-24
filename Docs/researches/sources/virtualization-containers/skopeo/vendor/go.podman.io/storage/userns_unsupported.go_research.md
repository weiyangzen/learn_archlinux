# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/userns_unsupported.go

Source group: `group-037545-69842b149be3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/layers.go`
- **Purpose:** Core layer metadata/state manager over graph drivers: create/delete/mount/unmount layers, apply/extract diffs, track digests/sizes/bigdata, and persist layer+mount metadata.
- **Important symbols/configuration:** `Layer`; `layerStore`; `roLayerStore`/`rwLayerStore`; `layerLocations` (`stable`, `imageStore`, `volatile`); `incompleteFlag`; `maxLayerStoreCleanupIterations`; tar-split suffix `.tar-split.gz`; staged extraction types (`maybeStagedLayerExtraction`, `applyDiffResult`).
- **Dependencies:** Graph driver interfaces (`drivers.Driver`, `DriverWithDiffer`, `ApplyDiffStaging`, `AdditionalLayerStoreDriver`), lockfile primitives, SELinux label reservation/release, tar-split (`asm`, `storage`), compression (`pgzip`), digesting (`go-digest`), tempdir staged deletion/addition.
- **Integration role:** Backend implementation used by `store.go` for all layer operations; mediates between persistent JSON metadata files and actual driver-managed filesystem layers.
- **Risks/hotspots:** Explicit `LOCKING BUG` notes in `Diff`/`newFileGetter` paths where mount state can be mutated while only read-locked; mount data is snapshot/stale by design; multi-file metadata consistency across stable/image/volatile stores; incomplete-layer cleanup behavior can fail and retry; digest maps can drift if recovery paths break.
- **Study notes:** Focus on lock ordering (`lockfile` -> `inProcessLock` -> `mountsLockfile`), reload flow (`modified`/`reloadIfChanged`/`load`), crash-safety (`incompleteFlag`, deferred delete), and diff pipelines (`applyDiff`, tar-split generation/reconstruction).

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/lockfile_compat.go`
- **Purpose:** Backward-compatibility shims for older lockfile API names.
- **Important symbols/configuration:** `type Locker = lockfile.Locker`; `GetLockfile`; `GetROLockfile`; all marked deprecated.
- **Dependencies:** `go.podman.io/storage/pkg/lockfile`.
- **Integration role:** Keeps older callers compiling while steering new code to `lockfile.*LockFile`.
- **Risks/hotspots:** API debt only; potential confusion because deprecated symbols remain public.
- **Study notes:** Low-priority file; mostly migration breadcrumb.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/storage.conf`
- **Purpose:** Default Linux-oriented `containers/storage` configuration template and documentation.
- **Important symbols/configuration:** `[storage]` (`driver`, `runroot`, `graphroot`, `imagestore`, `transient_store`), `[storage.options.pull_options]` (partial image pull flags, hard-link, convert images, insecure consistency override), overlay/vfs driver options (`mountopt`, `ignore_chown_errors`, `force_mask`, `sync`).
- **Dependencies:** Consumed by `types.DefaultStoreOptions()` / storage initialization logic; interacts with driver capabilities and SELinux labeling guidance.
- **Integration role:** Operator-facing source of runtime behavior for driver selection, durability/performance, rootless paths, and partial-pull behavior.
- **Risks/hotspots:** Misconfiguring `insecure_allow_unpredictable_image_contents` weakens integrity guarantees; `transient_store` trades persistence for speed; `force_mask/shared` can broaden file readability.
- **Study notes:** Pay attention to string-boolean semantics in pull options and sync mode implications for crash consistency.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/storage.conf-freebsd`
- **Purpose:** FreeBSD-specific storage config template (similar shape, different defaults/comments).
- **Important symbols/configuration:** Typical default driver comment `zfs`; runroot/graphroot paths under `/var`; overlay block with `mountopt = "nodev"` and optional knobs.
- **Dependencies:** Same config loading path as Linux template, but platform-specific deployment defaults.
- **Integration role:** Baseline config guidance for FreeBSD installs.
- **Risks/hotspots:** Fewer Linux-specific safeguards/docs here; admin may assume parity with Linux-only options.
- **Study notes:** Compare with Linux template when diagnosing cross-platform behavior differences.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/store.go`
- **Purpose:** High-level storage orchestrator implementing `Store` interface across layers/images/containers and graph driver lifecycle.
- **Important symbols/configuration:** `Store` interface; `store` struct; lock hierarchy (`graphLock` then layer/image/container locks); helper wrappers (`readAllLayerStores`, `writeToLayerStore`, `writeToAllStores`); creation/deletion/mount/diff APIs; digest lookup APIs; staged-layer APIs.
- **Dependencies:** `layers.go` layer store, image/container stores, drivers registry, lockfile, SELinux labels, dedup package, tempdir cleanup, `types.StoreOptions`.
- **Integration role:** Main facade consumed by callers (Podman/Skopeo ecosystem): coordinates object identity, cross-store lookup, locking, lifecycle recovery, and graph driver reload after shutdown.
- **Risks/hotspots:** Complex lock choreography with known FIXME notes (some fields lack explicit locking guarantees); long critical sections with nested store locks; deprecated `SetNames` race warning; many recovery paths rely on deferred cleanup correctness.
- **Study notes:** Trace end-to-end flows for `PutLayer`, `CreateContainer`, `Diff`, `DeleteImage`, `Shutdown`; verify lock expectations at each callsite and interactions with read-only additional stores.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/userns.go`
- **Purpose:** Linux-only user-namespace mapping logic, including automatic UID/GID range allocation and image-based sizing heuristics.
- **Important symbols/configuration:** `getAdditionalSubIDs`; `getAvailableIDs`; `getAutoUserNS`; `getAutoUserNSIDMappings`; `getMaxSizeFromImage`; `parseMountedFiles`; `secureOpen`.
- **Dependencies:** `idtools`, rootless detection (`unshare`), `/etc/subuid`/`subgid` resolution, container passwd/group parsing (`moby/sys/user`), secure path operations (`pathrs-lite`), Unix reopen flags.
- **Integration role:** Used during container creation when `AutoUserNs` or explicit mappings are requested; computes non-overlapping map ranges across existing containers.
- **Risks/hotspots:** Best-effort sizing heuristic may under/over-estimate; temporary layer mount/unmount for size inspection is expensive and failure-prone; cached additional ID sets are reused and rely on external correctness of mapping files.
- **Study notes:** Understand distinction between root vs rootless behavior and how additional mappings are excluded from auto-allocated ranges.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/userns_unsupported.go`
- **Purpose:** Non-Linux stub for user namespace auto-mapping.
- **Important symbols/configuration:** `getAutoUserNS` returning “not supported on this platform”.
- **Dependencies:** `idtools`, `types` for signature compatibility.
- **Integration role:** Build-tag fallback to keep API consistent cross-platform.
- **Risks/hotspots:** Feature unavailable by design; callers must handle runtime error.
- **Study notes:** Platform gate is compile-time (`!linux`), not dynamic capability detection.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/utils.go`
- **Purpose:** Small utility surface: config/idmap passthroughs, mount option validation, name-update helper logic.
- **Important symbols/configuration:** `ParseIDMapping`, `DefaultStoreOptions`, `validateMountOptions` (currently rejects `"rw"` for image mounts), `applyNameOperation`.
- **Dependencies:** `types` package for parsing/defaults; `slices` for list transforms.
- **Integration role:** Shared helpers used by higher-level store methods (`MountImage`, name updates).
- **Risks/hotspots:** Minimal validation scope in `validateMountOptions`; name update semantics depend on dedupe order (`addNames` prepends new names).
- **Study notes:** Useful for understanding external API behavior without diving into larger files.

