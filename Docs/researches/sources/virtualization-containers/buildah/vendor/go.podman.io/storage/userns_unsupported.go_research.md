# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/userns_unsupported.go

Source group: `group-028008-6c3e38d80424`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/layers.go`
- **Purpose:** Core layer metadata + lifecycle engine for `containers/storage` (create, mount/unmount, diff/apply, delete, GC, persistence).
- **Important symbols/config:**
  - `Layer` model (IDs, names, parent, digests/sizes, UID/GID sets, flags, maps, big-data names).
  - Store partitioning via `layerLocations`: `stable`, `imageStore`, `volatile`.
  - Consistency flags/constants: `incompleteFlag`, `tarSplitSuffix`, `maxLayerStoreCleanupIterations`.
  - Locking primitives: `multipleLockFile`, `inProcessLock`, `mountsLockfile`.
  - Staging/apply pipeline: `maybeStagedLayerExtraction`, `applyDiffResult`, `applyDiff`, `applyDiffFromStagingDirectory`.
- **Dependencies:** storage driver interfaces (`drivers.*`), tar-split (`asm`, `storage`), compression (`pgzip`), digest, SELinux labels, atomic file helpers, tempdir staging.
- **Integration role:** Backing implementation of `rwLayerStore`/`roLayerStore` consumed by `store.go`; mediates on-disk JSON state (`layers.json`, `volatile-layers.json`, optional image-store layers) and runtime mount state (`mountpoints.json`).
- **Risks/footguns:**
  - Explicit in-file **LOCKING BUG** comments around `Diff` path (`Mount`/`unmount` mutations while only read-locked in some paths).
  - Mount metadata is intentionally snapshot/stale-prone; callers must not treat `MountPoint`/`MountCount` as strongly current.
  - Cleanup contract is strict: returned tempdir cleanup funcs must run even on error.
  - Non-cooperating writers can still race file consistency despite in-process locks.
- **Study notes:** Focus on lock order + reload flow (`startReadingWithReload` / `reloadIfChanged`), incomplete-layer recovery during `load`, and diff reconstruction path (tar-split vs driver-native diff).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/lockfile_compat.go`
- **Purpose:** Backward-compat shim exposing deprecated lockfile APIs from `storage` package namespace.
- **Important symbols:** `type Locker = lockfile.Locker`, `GetLockfile`, `GetROLockfile`.
- **Dependencies:** `pkg/lockfile`.
- **Integration role:** Keeps older callers compiling while internally routing to `lockfile` package.
- **Risks:** Deprecated surface can preserve legacy usage patterns and delay migration.
- **Study notes:** Low complexity; mainly API-compat glue.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/storage.conf`
- **Purpose:** Default Linux-oriented sample config for containers/storage behavior.
- **Important config areas:**
  - `[storage]`: `driver`, `runroot`, `graphroot`, `imagestore`, `transient_store`.
  - `[storage.options.pull_options]`: partial pull / hard-link / conversion / integrity tradeoff switches (string booleans).
  - `[storage.options.overlay]` + `[storage.options.vfs]`: `mountopt`, `force_mask`, `sync`, etc.
- **Dependencies:** Parsed by `types.DefaultStoreOptions` path (outside this snippet), influences driver selection and store layout used in `store.go`/`layers.go`.
- **Integration role:** Operational policy input for runtime store + driver initialization.
- **Risks:** Misconfig can weaken integrity/perf guarantees; comments explicitly warn about `insecure_allow_unpredictable_image_contents`.
- **Study notes:** Pay attention to string-bool semantics and SELinux relabel guidance when changing `graphroot`.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/storage.conf-freebsd`
- **Purpose:** FreeBSD-specific sample config variant (defaults and comments adapted for platform paths/driver expectations).
- **Important config areas:** Same major sections as Linux file, but tailored defaults (e.g., `runroot` `/var/run/...`, `graphroot` `/var/db/...`, likely `zfs` driver comment).
- **Dependencies:** Same config parser path as Linux sample.
- **Integration role:** Platform-targeted baseline for store/driver initialization.
- **Risks:** Option parity differs by platform/driver support; applying Linux assumptions directly can fail.
- **Study notes:** Compare with Linux sample when diagnosing cross-platform behavior differences.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/store.go`
- **Purpose:** Top-level `Store` implementation orchestrating layer/image/container stores, graph driver lifecycle, and user-facing API.
- **Important symbols/config:**
  - Huge `Store` interface (create/delete/mount/diff/big-data/dedup/check/repair/etc.).
  - `store` struct lock hierarchy comment (critical for correctness): `graphLock` → layer stores → image stores → container store.
  - Store initialization: `GetStore`, singleton cache `stores`, defaulting via `types.DefaultStoreOptions`.
  - Access helpers: `readAllLayerStores`, `writeToLayerStore`, `writeToAllStores`, etc.
  - Layer/container creation paths: `PutLayer`, `CreateContainer`, mapped-layer handling for ID mappings.
- **Dependencies:** drivers, lockfile, idtools, tempdir, label/SELinux, archive, dedup internals, image/container/layer store implementations.
- **Integration role:** Central coordinator binding config+driver+metadata stores into one consistent API surface.
- **Risks/footguns:**
  - Very lock-sensitive code; correctness depends on strict order and start/stop lock wrappers.
  - Multiple “pull-up from read-only store” paths duplicate metadata into writable stores; easy to miss in debugging.
  - `DeleteLayer` contains a suspicious condition (`if l, err := rlstore.Get(id); err != nil { id = l.ID }`) that looks error-prone under inconsistent state.
  - Long-lived deferred unlocks inside loops can increase lock hold times.
- **Study notes:** Trace end-to-end flows (`PutLayer`, `CreateContainer`, `DeleteImage`, `Mount`/`Diff`) and map which store locks are held at each step.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/userns.go`
- **Purpose:** Linux-only automatic user-namespace allocation/mapping logic for containers.
- **Important symbols:**
  - `getAdditionalSubIDs`, `getAvailableIDs`, `getAutoUserNS`, `getAutoUserNSIDMappings`.
  - `getMaxSizeFromImage`: estimates needed namespace size from layer UID/GID metadata plus `/etc/passwd` and `/etc/group` in mounted temp layer.
  - `secureOpen` using `pathrs-lite` to avoid path traversal.
- **Dependencies:** `idtools`, `unshare`, `types`, `drivers`, `moby/sys/user` parsers, unix syscalls.
- **Integration role:** Called from container creation path (`CreateContainer`) when auto-userns or explicit mapping flows are active.
- **Risks:**
  - Commented FIXME in `store` indicates `additionalUIDs`/`additionalGIDs` caching lacks dedicated locking.
  - Heuristic sizing can fail for unusual images/user DB layouts.
  - Temporary layer create/mount/unmount/delete sequence must clean up correctly on errors.
- **Study notes:** Verify mapping math (`available - used + additional mappings`) and rootless remap behavior (`start at 1..N`).

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/userns_unsupported.go`
- **Purpose:** Non-Linux stub for userns auto-mapping API.
- **Important symbols:** `getAutoUserNS` returns unsupported error.
- **Dependencies:** `idtools`, `types`.
- **Integration role:** Keeps build portability with clear runtime behavior off Linux.
- **Risks:** Callers must gracefully handle unsupported error paths.
- **Study notes:** Minimal, deterministic fallback.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/utils.go`
- **Purpose:** Small utility wrappers/helpers for storage package.
- **Important symbols:**
  - Wrappers: `ParseIDMapping`, `DefaultStoreOptions`.
  - Validation: `validateMountOptions` (currently rejects `rw` for `MountImage` path).
  - Name operations: `applyNameOperation` with `set/add/remove` + dedupe.
- **Dependencies:** `types`, slices helpers, `updateNameOperation` enum from `store.go`.
- **Integration role:** Shared helper logic used by store-level APIs.
- **Risks:** `validateMountOptions` is allowlist-lite (few invalid options explicitly blocked), so enforcement scope is narrow by design.
- **Study notes:** `applyNameOperation` behavior order matters (`add` prepends new names, then dedupes).

