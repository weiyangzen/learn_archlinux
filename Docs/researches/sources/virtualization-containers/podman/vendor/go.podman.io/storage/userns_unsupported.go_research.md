# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/userns_unsupported.go

Source group: `group-035737-356f5bb85d19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/layers.go`

- **Purpose:** Core layer metadata/state manager on top of graph drivers; tracks layer records, mount state, digests, big-data files, and diff/apply workflows.
- **Important symbols/configuration:** `Layer` (canonical layer model), `layerStore` (in-memory indexes + lock state), `rwLayerStore/roLayerStore` interfaces, `multipleLockFile`, `incompleteFlag`, multi-location JSON (`stable`, `imageStore`, `volatile`), tar-split sidecar (`.tar-split.gz`), staged extraction (`maybeStagedLayerExtraction`).
- **Dependencies:** storage driver interfaces (`drivers.*`), lockfile package, tar-split (`vbatts/tar-split`), compression/archive helpers, SELinux label reservation, tempdir staging/cleanup, digest indexing.
- **Integration role:** Backend for `store.go` layer operations (`create`, `mount/unmount`, `diff`, `apply`, GC, dedup); persists metadata and mountpoints to JSON + lockfile write stamps for multi-process coherence.
- **Risks:** Explicit in-code `LOCKING BUG` paths around `Diff`/`Mount`/`unmount` for some drivers; mount fields are snapshot-only and can go stale quickly; partial failure cleanup is complex (incomplete-layer recovery, deferred tempdir cleanup); read-only store semantics can differ from RW cleanup behavior.
- **Study notes:** Focus on lock order and invariants (`lockfile` then `inProcessLock`, separate `mountsLockfile`), reload/modified detection (`LastWrite` + mtime checks), and the two diff apply paths (classic tar apply vs staged/differ path).

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/lockfile_compat.go`

- **Purpose:** Backward-compat shim exposing deprecated lockfile API names.
- **Important symbols/configuration:** `type Locker = lockfile.Locker`, wrappers `GetLockfile`, `GetROLockfile`.
- **Dependencies:** `go.podman.io/storage/pkg/lockfile`.
- **Integration role:** Keeps older callers compiling while steering new code to `lockfile.*LockFile`.
- **Risks:** Deprecation surface can hide migration urgency; alias points at deprecated type.
- **Study notes:** Treat as compatibility-only; no new logic should depend on this layer.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/storage.conf`

- **Purpose:** Default Linux-oriented `containers/storage` configuration template with extensive commented guidance.
- **Important symbols/configuration:** `[storage]` (`driver`, `runroot`, `graphroot`, `imagestore`, `transient_store`), `[storage.options.pull_options]` (`enable_partial_images`, `use_hard_links`, `convert_images`, `insecure_allow_unpredictable_image_contents`), overlay/vfs `sync`, overlay `mountopt = "nodev"`, `force_mask`, userns auto-size/user.
- **Dependencies:** Parsed by `types.DefaultStoreOptions`/storage config loader (outside this file).
- **Integration role:** Baseline operator-facing knobs influencing driver selection, persistence model, partial-pull behavior, and mount/sync semantics used by runtime code.
- **Risks:** Several booleans are string-bools, easy to misconfigure; enabling insecure partial-pull option has integrity implications; transient mode requires extra boot-time GC.
- **Study notes:** Map config keys to code paths in `store.go`/drivers (`transientStore`, `pullOptions`, sync modes) to understand operational effects.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/storage.conf-freebsd`

- **Purpose:** FreeBSD-specific storage config template variant.
- **Important symbols/configuration:** Defaults lean toward `zfs`; root paths differ (`/var/run`, `/var/db`); overlay section similar (`mountopt`, `force_mask`, etc.).
- **Dependencies:** Same config parsing stack as Linux template.
- **Integration role:** Platform-specific defaults for FreeBSD deployments while preserving mostly identical option vocabulary.
- **Risks:** Drift vs Linux template may confuse cross-platform operators; comments indicate same sensitive options (permissions/force_mask implications).
- **Study notes:** Compare with Linux template when debugging “works on Linux, fails on FreeBSD” storage behavior.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/store.go`

- **Purpose:** Top-level `Store` orchestration layer combining layer/image/container stores plus graph driver lifecycle, exposing the public storage API.
- **Important symbols/configuration:** Massive `Store` interface; concrete `store` struct; lock hierarchy comment (critical); helpers `readAllLayerStores`, `writeToLayerStore`, `writeToAllStores`; creation flows (`PutLayer`, `CreateImage`, `CreateContainer`); mount/diff/shutdown/GC/dedup APIs.
- **Dependencies:** graph drivers (`drivers.New`, `register` side effect), lockfiles, image/layer/container store implementations, tempdir cleanup, idtools/userns types, dedup internals, SELinux labels.
- **Integration role:** Entry point used by Podman/consumers (`GetStore`), coordinates RW primary + RO additional stores, normalizes name/ID lookups, and enforces cross-entity consistency checks during delete/create.
- **Risks:** Concurrency complexity is high (graph lock + per-store locks + cross-store ordering); some functions intentionally lock RW for operations conceptually read-only due to driver constraints; stale data races are documented around mount counts; error recovery frequently relies on deferred cleanup.
- **Study notes:** Learn helper patterns first (read/write wrappers), then follow lifecycle flows: `GetStore -> load -> getLayerStore/getROLayerStores -> CRUD/mount/diff`; lock-order compliance is the main correctness axis.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/userns.go`

- **Purpose:** Linux-only user-namespace allocation/mapping logic, especially for auto-userns container creation.
- **Important symbols/configuration:** `getAdditionalSubIDs`, `getAvailableIDs`, `getMaxSizeFromImage`, `getAutoUserNS`, `getAutoUserNSIDMappings`, `secureOpen`; constants `RootAutoUserNsUser`, `nobodyUser`.
- **Dependencies:** `idtools`, `unshare`, `/etc/subuid`/`/etc/subgid` via mapping APIs, secure path open helper (`pathrs-lite`), passwd/group parsers (`moby/sys/user`), unix reopen flags.
- **Integration role:** Invoked from container creation in `store.go` when `AutoUserNs` or explicit mapping is requested; computes safe available ranges and estimates required namespace size from image/user database content.
- **Risks:** Mapping cache (`additionalUIDs/GIDs`) lacks explicit locking per store comments; size heuristic can fail if layer metadata/mounted files are incomplete; temporary mount/delete steps introduce failure paths.
- **Study notes:** Track rootless vs root behavior separately; understand that auto-size combines metadata UID/GID scan plus `/etc/passwd`/`/etc/group` parsing from a temporary mounted layer.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/userns_unsupported.go`

- **Purpose:** Non-Linux stub for auto-userns API.
- **Important symbols/configuration:** `getAutoUserNS` returns fixed “not supported” error.
- **Dependencies:** minimal (`idtools`, `types` signatures only).
- **Integration role:** Build-tag fallback keeping API shape consistent across platforms.
- **Risks:** Callers must handle runtime error on unsupported OS; no graceful degraded mapping.
- **Study notes:** Useful when triaging platform-specific failures in cross-compiled tools.

## `sources/virtualization-containers/podman/vendor/go.podman.io/storage/utils.go`

- **Purpose:** Small utility facade and helpers for mapping/options/name operations.
- **Important symbols/configuration:** passthroughs `ParseIDMapping`, `DefaultStoreOptions`; `validateMountOptions` (currently forbids `rw` for image mounts); `applyNameOperation` for set/add/remove with dedupe.
- **Dependencies:** `types` package, shared `updateNameOperation` enum, `slices`.
- **Integration role:** Used by higher-level store methods to validate user input and implement name mutation semantics consistently.
- **Risks:** Validation set is narrow (`rw` only), so unsupported opts may leak elsewhere; name operation semantics prepend `addNames` params before old names then dedupe (order-sensitive).
- **Study notes:** `applyNameOperation` + `dedupeStrings` behavior affects visible name ordering and should be considered in CLI/API expectations.

