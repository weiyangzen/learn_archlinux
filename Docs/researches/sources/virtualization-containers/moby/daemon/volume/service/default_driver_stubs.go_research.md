# Research: sources/virtualization-containers/moby/daemon/volume/service/default_driver_stubs.go

Source group: `group-032670-b99333ccf87b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/volume/service/by.go`
- **Purpose:** Defines the filter DSL (`By`) used by `VolumeStore.Find` and higher-level list/prune paths.
- **Important symbols/config:** `ByDriver`, `ByReferenced`, `And`, `Or`, `CustomFilter`, `FromList`, internal `byLabelFilter`.
- **Dependencies:** `filters.Args` matching (`label`, `label!`), `volume.Volume` and `volume.DetailedVolume`.
- **Integration role:** `convert.filtersToBy` builds these `By` values from API filter args; `store.filter` interprets them.
- **Risks:** `FromList` returns `*fromList`, but downstream type-switches use `fromList` value type in some places; pointer/value mismatch is easy to break.
- **Study notes:** Track all `By` implementations across `store.go` when adding a new filter type.

## `sources/virtualization-containers/moby/daemon/volume/service/convert.go`
- **Purpose:** Converts internal volumes to API models and translates API filter args into store filters.
- **Important symbols/config:** `convertOpt` (`calcSize`, `useCachedPath`), `volumesToAPI`, `volumeToAPIType`, `filtersToBy`, `withPrune`.
- **Dependencies:** `directory.Size`, `filters.Args`, `errdefs`, `volume.DetailedVolume`, `pathCacher`.
- **Integration role:** Used by `VolumesService.List`, `LocalVolumesSize`, and prune flow.
- **Risks:** `volumesToAPI` returns `nil` on context cancel (drops partial progress); size failures use `-1`; `withPrune` mutates incoming filter args.
- **Study notes:** `withPrune` behavior is key: default prune implicitly adds `AnonymousLabel` unless `all=true`.

## `sources/virtualization-containers/moby/daemon/volume/service/convert_test.go`
- **Purpose:** Verifies `withPrune` semantics for default/explicit `all` and label interactions.
- **Important symbols/config:** `withPrune`, `AnonymousLabel`, boolean parsing edge cases.
- **Dependencies:** `filters.NewArgs`, `filters.Arg`, `gotest.tools/assert`.
- **Integration role:** Locks prune API contract for filter mutation and validation.
- **Risks:** Does not cover `filtersToBy` composition behavior directly.
- **Study notes:** Good reference for expected handling of multiple `label` entries plus `all`.

## `sources/virtualization-containers/moby/daemon/volume/service/db.go`
- **Purpose:** Persists and retrieves volume metadata (`driver`, `labels`, `options`) from BoltDB.
- **Important symbols/config:** `volumeBucketName`, `volumeMetadata`, `setMeta/getMeta/removeMeta/listMeta`.
- **Dependencies:** `go.etcd.io/bbolt`, JSON marshal/unmarshal, `errdefs.NotFound`, `containerd/log`.
- **Integration role:** Backing metadata store for `VolumeStore` cache restore and lookup.
- **Risks:** `removeMeta`/`listMeta` assume bucket exists (`tx.Bucket(...)` nil handling is weak); corruption is logged-and-skipped in `listMeta`.
- **Study notes:** `getMeta` returns zero-value metadata if key missing; callers must interpret that correctly.

## `sources/virtualization-containers/moby/daemon/volume/service/db_test.go`
- **Purpose:** Tests metadata round-trip and missing-key behavior.
- **Important symbols/config:** `TestSetGetMeta`, explicit bucket creation path.
- **Dependencies:** temp BoltDB, `VolumeStore{db: db}` direct construction.
- **Integration role:** Ensures metadata persistence contract used by `store.getVolume/restore`.
- **Risks:** Mostly happy-path; does not test malformed JSON or missing bucket for delete/list.
- **Study notes:** Confirms `getMeta("missing")` after bucket creation returns empty struct, nil error.

## `sources/virtualization-containers/moby/daemon/volume/service/default_driver.go`
- **Purpose:** Linux/Windows setup for built-in local volume driver registration.
- **Important symbols/config:** `setupDefaultDriver`, `volume.DefaultDriverName`.
- **Dependencies:** `local.New`, `drivers.Store.Register`, `idtools.Identity`.
- **Integration role:** Called from `NewVolumeService` so default local driver exists.
- **Risks:** Startup fails hard if local driver init/register fails.
- **Study notes:** Build-tagged; platform behavior differs from stub.

## `sources/virtualization-containers/moby/daemon/volume/service/default_driver_stubs.go`
- **Purpose:** Non-linux/non-windows stub for default driver setup.
- **Important symbols/config:** no-op `setupDefaultDriver`.
- **Dependencies:** minimal (`idtools`, `drivers` types only).
- **Integration role:** Lets service initialize on unsupported platforms without local driver bootstrap.
- **Risks:** Empty driver-name operations may fail later if caller expects default driver availability.
- **Study notes:** Check platform-specific tests for expectations on Darwin/FreeBSD split vs this stub tag.

## `sources/virtualization-containers/moby/daemon/volume/service/errors.go`
- **Purpose:** Defines typed store/service errors and wrappers (`OpErr`) with classification helpers.
- **Important symbols/config:** `errVolumeInUse`, `errNoSuchVolume`, `errNameConflict`, `IsInUse/IsNotExist/IsNameConflict`, `OpErr`.
- **Dependencies:** stdlib `errors`, string formatting.
- **Integration role:** Central error contract between store internals and API-facing service; enables `errdefs` translation.
- **Risks:** Legacy `Cause()` recursion fallback may mask unusual wrapper chains; stringly op/name formatting can drift.
- **Study notes:** `errors.Is` works via typed sentinel values implementing marker interfaces (`Conflict`, `NotFound`).

## `sources/virtualization-containers/moby/daemon/volume/service/restore.go`
- **Purpose:** Rebuilds in-memory cache and driver refcounts from persisted metadata on store startup.
- **Important symbols/config:** `VolumeStore.restore`, goroutine-per-volume restore, stale entry cleanup channel.
- **Dependencies:** BoltDB metadata read, `lookupVolume`, `getVolume`, driver store, logging.
- **Integration role:** Critical startup path after `NewStore`; maintains consistency between DB and drivers.
- **Risks:** Unbounded goroutine fan-out for large metadata sets; silent skip on some errors; relies on DB presence.
- **Study notes:** If metadata lacks `Driver`, restore probes and backfills driver into DB.

## `sources/virtualization-containers/moby/daemon/volume/service/restore_test.go`
- **Purpose:** Validates restart restore preserves labels/options and resolves volumes.
- **Important symbols/config:** create volumes, shutdown/reopen store, compare `DetailedVolume` maps.
- **Dependencies:** fake driver store, `opts.WithCreateOptions/WithCreateLabels`.
- **Integration role:** Guards restore correctness for metadata hydration.
- **Risks:** No test for stale metadata deletion path or driver lookup failure path.
- **Study notes:** Confirms nil maps remain nil for unlabeled/unoptioned volumes.

## `sources/virtualization-containers/moby/daemon/volume/service/service.go`
- **Purpose:** API-facing orchestration layer over `VolumeStore` for create/get/list/mount/prune/remove.
- **Important symbols/config:** `VolumesService`, `AnonymousLabel`, `acceptedPruneFilters`, `acceptedListFilters`, `pruneRunning` CAS guard.
- **Dependencies:** `VolumeStore`, drivers store, `filters`, `directory.Size`, `errdefs`, event logging.
- **Integration role:** Main daemon entrypoint used by higher-level Docker services/API.
- **Risks:** `Prune` calls `s.eventLogger.LogVolumeEvent` without nil check; prune/list depend on filter translation correctness; cancellation handling differs by method.
- **Study notes:** Prune intentionally restricts to local driver + no mount options, then applies filter stack.

## `sources/virtualization-containers/moby/daemon/volume/service/service_linux_test.go`
- **Purpose:** Linux-only validation for `LocalVolumesSize`.
- **Important symbols/config:** checks per-volume `UsageData.Size` and `RefCount`.
- **Dependencies:** real local driver + fake driver, filesystem writes.
- **Integration role:** Verifies local-size calculation filters out non-local-driver volumes.
- **Risks:** Does not cover mount-options exclusion logic explicitly.
- **Study notes:** Good example of reference counting impact on `RefCount`.

## `sources/virtualization-containers/moby/daemon/volume/service/service_test.go`
- **Purpose:** End-to-end service behavior tests for create/list/get/remove/prune flows.
- **Important symbols/config:** label include/exclude prune filters, dangling behavior, purge-on-error, conflict mapping.
- **Dependencies:** fake driver store, filter args, opts helpers, containerd errdefs checks.
- **Integration role:** Primary regression net for public service semantics.
- **Risks:** Limited concurrency/race testing (e.g., parallel prune guard not explicitly tested); event logging side effects minimally covered.
- **Study notes:** `newTestService` bypasses `NewVolumeService`, so default-driver setup path is not exercised here.

## `sources/virtualization-containers/moby/daemon/volume/service/store.go`
- **Purpose:** Core volume state machine: caching, refs, metadata, driver interactions, filtering, CRUD.
- **Important symbols/config:** `VolumeStore`, `volumeWrapper`, `Find/filter/list`, `Create/getVolume/remove/release`, `lookupVolume`, `normalizeVolumeName` use.
- **Dependencies:** drivers store, BoltDB, locker, mount parser validation, event emitter.
- **Integration role:** Authoritative internal engine behind `VolumesService`.
- **Risks:** `Find` type switch handles `fromList` value, but `FromList` returns pointer; potential unsupported-filter path. Lock/unlock in `Find` uses normalized lock key but unlocks raw name (case-sensitivity risk on Windows). `Shutdown` assumes non-nil DB.
- **Study notes:** Name-conflict handling is cache-first (not full cross-driver probe) by design for plugin latency reasons.

## `sources/virtualization-containers/moby/daemon/volume/service/store_test.go`
- **Purpose:** Broad unit coverage for store internals: create/remove/find/get/ref behavior and filter helper.
- **Important symbols/config:** `setupTest`, `cmpVolume`, conflict and plugin-ref tests, `filter` table tests.
- **Dependencies:** fake drivers/plugins, network listener for plugin simulation, opts.
- **Integration role:** Regression suite for low-level correctness and edge cases.
- **Risks:** Some assertions are string-based for errors; limited restore/db corruption scenarios.
- **Study notes:** `TestDefererencePluginOnCreateError` is key for plugin ref leak prevention.

## `sources/virtualization-containers/moby/daemon/volume/service/store_unix.go`
- **Purpose:** Unix normalization policy for volume names (no-op).
- **Important symbols/config:** `normalizeVolumeName` returns input as-is.
- **Dependencies:** none.
- **Integration role:** Used by create/get/find/count paths for lock key and name identity.
- **Risks:** Case-sensitive behavior differs from Windows; cross-platform assumptions can break tests/UX.
- **Study notes:** Keep in sync conceptually with Windows variant when changing name semantics.

## `sources/virtualization-containers/moby/daemon/volume/service/store_windows.go`
- **Purpose:** Windows normalization policy for volume names (lowercase).
- **Important symbols/config:** `normalizeVolumeName` via `strings.ToLower`.
- **Dependencies:** `strings`.
- **Integration role:** Prevents case-collision volumes on NTFS semantics.
- **Risks:** Any path that locks/looks up with non-normalized names can deadlock/miss (important with `Find` lock/unlock key mismatch).
- **Study notes:** Audit all lock keys and map keys for consistent normalization on Windows.

