# Research: sources/virtualization-containers/podman/libpod/runtime_migrate_freebsd.go

Source group: `group-034644-8ea257bc1698`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/libpod/runtime.go`
- **Purpose:** Core `Runtime` bootstrap/lifecycle for libpod: config loading, storage/state/event/network/runtime wiring, refresh-after-reboot, shutdown, and high-level maintenance (`SystemCheck`, lock conflict scan, build-container prune).
- **Important symbols/config:** `Runtime`, `RuntimeOption`, `storageSet`, `SetXdgDirs`, `NewRuntime`, `makeRuntime`, `getLockManager`, `getDBState`, `mergeDBConfig`, `refresh`, `Shutdown`; flags `doReset`, `doRenumber`, `noBoltError`; Bolt-to-SQLite guard `errBoltExists`.
- **Dependencies:** `config`, `storage`, `libimage`, `libnetwork`, `events`, lock backends (`shm`/file), rootless/systemd utilities, secrets/artifact store, shutdown handler package.
- **Integration role:** Central orchestrator other runtime_* modules rely on; exposes accessors for config/store/network/runtime paths, starts worker queue, sets event forwarding for image/artifact events.
- **Risks/study notes:** Initialization order is fragile (explicit temporal coupling around eventer/listeners). Rootless/userns + alive-file/boot-id logic is concurrency-sensitive. DB backend transition behavior (legacy Bolt detection/removal paths) and lock-manager mismatch handling are high-risk areas.

### `sources/virtualization-containers/podman/libpod/runtime_cstorage.go`
- **Purpose:** Manage containers known to `containers/storage` but not necessarily libpod DB.
- **Important symbols/config:** `StorageContainer`, `ListStorageContainers`, `StorageContainer`, `RemoveStorageContainer`.
- **Dependencies:** `r.store` operations (`Lookup`, `Container`, `Mounted`, `Unmount`, `DeleteContainer`) and libpod state checks (`HasContainer`, `AllVolumes`).
- **Integration role:** Safety wrapper for low-level storage cleanup/inspection, used by eviction and admin flows.
- **Risks/study notes:** Prevents deleting libpod-owned or image-volume-backed storage; race-tolerant handling for “already removed” states. Force/unmount behavior can disrupt active mounts if misused.

### `sources/virtualization-containers/podman/libpod/runtime_ctr.go`
- **Purpose:** Container runtime API: create/restore/rename/list/get/prune/remove/evict, plus storage-container mount helpers.
- **Important symbols/config:** `CtrCreateOption`, `ContainerFilter`, `NewContainer`, `setupContainer`, `removeContainer`, `ctrRmOpts`, `EvictContainer`, `PruneContainers`.
- **Dependencies:** OCI runtime selection, state DB, lock manager, pod integration, cgroup manager config, network normalization, volume creation, secret extraction, storage setup/teardown.
- **Integration role:** Main container control plane bridging API intent to state/OCI/storage/network operations.
- **Risks/study notes:** Removal path is complex (recursive deps, pods/service containers, lock ordering, stop/unlock races). Rename is non-atomic across DB and storage naming. `removeContainer` error aggregation may leave partial cleanup.

### `sources/virtualization-containers/podman/libpod/runtime_ctr_freebsd.go`
- **Purpose:** FreeBSD container runtime platform toggle.
- **Important symbols/config:** `useDevShm = false`.
- **Dependencies:** Build tag `!remote`.
- **Integration role:** Disables Linux-style `/dev/shm` handling in shared container setup code.
- **Risks/study notes:** Any shm-dependent behavior in common logic must account for this false path.

### `sources/virtualization-containers/podman/libpod/runtime_ctr_linux.go`
- **Purpose:** Linux container runtime platform toggle.
- **Important symbols/config:** `useDevShm = true`.
- **Dependencies:** Build tag `!remote`.
- **Integration role:** Enables shm mount directory provisioning in common container setup.
- **Risks/study notes:** Linux-only shm path assumptions should not leak into FreeBSD code paths.

### `sources/virtualization-containers/podman/libpod/runtime_freebsd.go`
- **Purpose:** FreeBSD stubs for Linux-specific runtime checks.
- **Important symbols/config:** `checkCgroups2UnifiedMode` no-op; `checkBootID` returns nil.
- **Dependencies:** Build tag `!remote`.
- **Integration role:** Keeps shared runtime init flow compiling while skipping Linux cgroup/boot-id semantics.
- **Risks/study notes:** FreeBSD lacks reboot-detection guard used on Linux, so behavior diverges after restart.

### `sources/virtualization-containers/podman/libpod/runtime_img.go`
- **Purpose:** Image-related runtime integration, especially container/volume cleanup callbacks for image removal and image build integration.
- **Important symbols/config:** `RemoveContainersForImageCallback`, `IsExternalContainerCallback`, `Build`, `newImageBuildCompleteEvent`.
- **Dependencies:** `libimage`, buildah/imagebuildah, pod/container/volume removal internals, eventer.
- **Integration role:** Adapts libimage/buildah workflows to libpod semantics and events.
- **Risks/study notes:** Force image removal can cascade to pod/container/volume deletion. External-container detection intentionally tolerant but race-prone.

### `sources/virtualization-containers/podman/libpod/runtime_linux.go`
- **Purpose:** Linux-specific runtime startup checks: rootless runroot writability warning and boot-id consistency validation.
- **Important symbols/config:** `checkCgroups2UnifiedMode`, `checkBootID`.
- **Dependencies:** `unix.Access`, `/proc/sys/kernel/random/boot_id`, runtime alive file, rootless/systemd validation.
- **Integration role:** Guards startup correctness after reboot and for rootless session edge cases.
- **Risks/study notes:** Boot-ID mismatch is fatal and requires manual directory cleanup; can surface in unclean reboot scenarios.

### `sources/virtualization-containers/podman/libpod/runtime_migrate.go`
- **Purpose:** `podman system migrate` logic: stop containers, rewrite selected container config fields, optional BoltDB→SQLite migration.
- **Important symbols/config:** `Migrate`, `checkCanMigrate`, `migrateDB`, `getBoltDBPath`, `errCannotMigrateNoBolt`.
- **Dependencies:** runtime alive lock, OCI runtime map, namespace/netmode config, Bolt and SQLite state APIs, container graph migration helpers.
- **Integration role:** Transitional maintenance path for backend/runtime/network mode evolution.
- **Risks/study notes:** Requires no concurrent podman processes for safe DB migration; partial migrations can leave mixed state if interrupted.

### `sources/virtualization-containers/podman/libpod/runtime_migrate_freebsd.go`
- **Purpose:** FreeBSD stub for pause-process shutdown during migration.
- **Important symbols/config:** `stopPauseProcess` returns nil.
- **Dependencies:** Build tag `!remote`.
- **Integration role:** Satisfies migration interface without Linux rootless pause process handling.
- **Risks/study notes:** No-op behavior differs from Linux cleanup expectations.

### `sources/virtualization-containers/podman/libpod/runtime_migrate_linux.go`
- **Purpose:** Linux implementation to stop rootless pause process and clean namespace-handle/pid artifacts.
- **Important symbols/config:** `stopPauseProcess`.
- **Dependencies:** rootless state dir helpers, pid file parsing, `syscall.Kill(SIGKILL)`.
- **Integration role:** Final migration cleanup step for rootless environment reset.
- **Risks/study notes:** PID reuse/window risk exists if stale pid file points to unrelated process; code assumes pid file fidelity.

### `sources/virtualization-containers/podman/libpod/runtime_pod.go`
- **Purpose:** Pod runtime public API: get/lookup/list/latest/running/prune/remove.
- **Important symbols/config:** `PodCreateOption`, `PodFilter`, `RemovePod`, `Pods`, `GetRunningPods`, `PrunePods`.
- **Dependencies:** runtime validity checks, pod locks/state, container queries.
- **Integration role:** Entry points for pod lifecycle and filtering around lower-level `removePod`.
- **Risks/study notes:** Running pod detection depends on running containers and may skip pods removed concurrently.

### `sources/virtualization-containers/podman/libpod/runtime_pod_common.go`
- **Purpose:** Pod creation and removal internals shared across Linux/FreeBSD.
- **Important symbols/config:** `NewPod`, `AddInfra`, `SavePod`, `removePod`, `removeMalformedPod`.
- **Dependencies:** lock manager, platform pod cgroup creation hook, container graph build/removal, volume cleanup, service-container hooks.
- **Integration role:** Coordinates pod DB state, infra container association, and graph-based container teardown.
- **Risks/study notes:** Fallback malformed-pod removal path is best-effort; graph build failures under force can still leave partial errors.

### `sources/virtualization-containers/podman/libpod/runtime_pod_freebsd.go`
- **Purpose:** FreeBSD pod-platform no-op implementations.
- **Important symbols/config:** `platformMakePod` returns empty parent cgroup; `removePodCgroup` no-op.
- **Dependencies:** Build tag `!remote`.
- **Integration role:** Disables Linux cgroup pod management while preserving API flow.
- **Risks/study notes:** Resource-limit/cgroup semantics differ significantly from Linux.

### `sources/virtualization-containers/podman/libpod/runtime_pod_linux.go`
- **Purpose:** Linux pod cgroup setup/removal implementation.
- **Important symbols/config:** `platformMakePod`, `removePodCgroup`.
- **Dependencies:** cgroup manager mode (`cgroupfs`/`systemd`), rootless checks, cgroups package, systemd slice helpers.
- **Integration role:** Applies pod-level cgroup parenting and cleanup for pod lifecycle.
- **Risks/study notes:** Misconfigured `CgroupParent` validation is strict; cleanup includes ancestor-cgroup move logic to avoid self-deletion issues.

### `sources/virtualization-containers/podman/libpod/runtime_pre_go1.20.go`
- **Purpose:** Pre-Go1.20 RNG seeding for generated names.
- **Important symbols/config:** `init()` with `rand.Seed(time.Now().UnixNano())`.
- **Dependencies:** build tag `!go1.20`.
- **Integration role:** Supports `generateName` randomness on old toolchains.
- **Risks/study notes:** None major; compatibility shim only.

### `sources/virtualization-containers/podman/libpod/runtime_renumber.go`
- **Purpose:** Reassign lock IDs for all containers/pods/volumes.
- **Important symbols/config:** `RenumberLocks`.
- **Dependencies:** alive lock, `lockManager.FreeAllLocks/AllocateLock`, state rewrite methods, system event emission.
- **Integration role:** Recovery/maintenance operation for lock conflicts/corruption.
- **Risks/study notes:** Should run in isolation; forcibly rewrites lock IDs and then shuts down runtime.

### `sources/virtualization-containers/podman/libpod/runtime_test.go`
- **Purpose:** Basic test for non-repeating generated names.
- **Important symbols/config:** `Test_generateName`.
- **Dependencies:** test sqlite state helper, `generateName`.
- **Integration role:** Minimal regression guard for RNG-backed name generation.
- **Risks/study notes:** Very narrow coverage; does not test collision handling under populated state.

### `sources/virtualization-containers/podman/libpod/runtime_volume.go`
- **Purpose:** Public runtime API for volume get/list/remove/prune.
- **Important symbols/config:** `VolumeCreateOption`, `VolumeFilter`, `RemoveVolume`, `Volumes`, `PruneVolumes`.
- **Dependencies:** state volume APIs, remove internals, event emission.
- **Integration role:** Frontdoor for volume lifecycle with runtime validity checks.
- **Risks/study notes:** Prune behavior filters dangling volumes and suppresses some “in use/already removed” errors; caller must interpret reports.

### `sources/virtualization-containers/podman/libpod/runtime_volume_common.go`
- **Purpose:** Volume create/update/remove internals including local, plugin, and image-backed drivers.
- **Important symbols/config:** `newVolume`, `UpdateVolumePlugins`, `removeVolume`, `makeVolumeInPluginIfNotExist`, `volumeSuffix`.
- **Dependencies:** plugin API, SELinux labeling, quota control, storage service, lock manager, state dependency checks, container removal path.
- **Integration role:** Core persistence/mountpoint/plugin synchronization for volumes.
- **Risks/study notes:** Known race conditions in plugin sync; lock ordering intentionally delayed to avoid ABBA deadlocks; force removal can cascade container deletion.

### `sources/virtualization-containers/podman/libpod/runtime_worker.go`
- **Purpose:** Simple async worker queue for deferred runtime tasks.
- **Important symbols/config:** `setupWorkerQueue`, `startWorker`, `queueWork`.
- **Dependencies:** `workerChannel`, `workerGroup`.
- **Integration role:** Used by service-container checks/removals to avoid lock-order deadlocks.
- **Risks/study notes:** Bounded queue (`chan func(), 10`) with goroutine per enqueue; no backpressure policy beyond channel block.

### `sources/virtualization-containers/podman/libpod/service.go`
- **Purpose:** Service container model for multi-pod lifecycle (play kube): start/stop/remove service containers based on pod status and exit policy.
- **Important symbols/config:** `Service`, pod helpers (`hasServiceContainer`, `serviceContainer`, `maybeStart/Stop/RemoveServiceContainer`), container checks (`canStopServiceContainer`, `canRemoveServiceContainer`), `KubeExitCodePropagation` handling.
- **Dependencies:** pod/container state APIs, runtime worker queue, signal handling (`SIGINT`/`SIGKILL`), events/logging.
- **Integration role:** Bridges pod lifecycle transitions with a controlling service container.
- **Risks/study notes:** Lock-hierarchy deadlock avoidance depends on worker queue discipline; async operations may lag behind immediate pod state changes.

### `sources/virtualization-containers/podman/libpod/sqlite_state.go`
- **Purpose:** Primary SQLite-backed `State` implementation for containers/pods/volumes/exec sessions/exit codes and DB config validation/refresh.
- **Important symbols/config:** `SQLiteState`, `NewSqliteState`, `Refresh`, `ValidateDBConfig`, CRUD methods (`Add/Remove/Update/Save` for container/pod/volume), `GetNetworks`, `NetworkConnect/Modify/Disconnect`.
- **Dependencies:** `database/sql` + `go-sqlite3`, runtime config/store defaults, JSON marshaling of configs/states, define errors.
- **Integration role:** Persistent source of truth used by runtime APIs and migration/refresh flows.
- **Risks/study notes:** Heavy transaction/error-path logic; DBConfig mismatch handling is strict and startup-blocking. Busy-timeout env var exists for testing/tuning lock contention scenarios.

### `sources/virtualization-containers/podman/libpod/sqlite_state_internal.go`
- **Purpose:** Internal SQLite helpers: DB path selection, schema init/migration skeleton, object finalization, lower-level tx utilities.
- **Important symbols/config:** `sqliteStatePath`, `initSQLiteDB`, `migrateSchemaIfNecessary`, `createSQLiteTables`, `finalizeCtrSqlite`, `finalizeVolumeSqlite`, `addContainer/removeContainer`, `networkModify`, `convertLegacyNetworks`.
- **Dependencies:** runtime lock manager, OCI runtime map/fallback missing runtime, SQL schema definitions, file path/symlink helpers.
- **Integration role:** Shared infrastructure supporting `sqlite_state.go` public state methods.
- **Risks/study notes:** Schema migration path is mostly placeholder beyond version checks; container finalization mutates runtime OCI runtime map (comment notes potential concurrent map modification risk).

