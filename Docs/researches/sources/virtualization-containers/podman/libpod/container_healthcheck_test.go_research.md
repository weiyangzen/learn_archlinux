# Research: sources/virtualization-containers/podman/libpod/container_healthcheck_test.go

Source group: `group-034640-229a9501b060`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/libpod/boltdb_state.go`
- **Purpose:** Public BoltDB-backed state access layer for containers, pods, and volumes (read/update/list), including network metadata migration paths.
- **Important symbols/config:**
  - `BoltState{valid, dbPath, dbLock, runtime}` lifecycle/locking holder.
  - `NewBoltState()`, `Close()`.
  - Entity sync/list methods: `UpdateContainer`, `AllContainers`, `GetContainerConfig`, `UpdateVolume`, `AllVolumes`, `UpdatePod`, `AllPods`.
  - `GetNetworks()` performs on-read migration from legacy network/alias formats to `types.PerNetworkOptions`.
- **Dependencies:** bbolt, `define` errors, runtime config defaults, container/pod/volume structs, network types JSON, `fileutils.Exists`.
- **Integration role:** Core persistence boundary used by runtime operations to refresh in-memory objects and enumerate state.
- **Risks:**
  - DB consistency assumptions (`all*` buckets must match entity buckets); inconsistencies return internal errors.
  - In `GetNetworks`, migration depends on legacy fields (`NetworksDeprecated`, aliases, interface descriptions); malformed legacy values can fail migration.
  - Validity toggles (`ctr.valid = false`, etc.) propagate object invalidation on missing DB records.
- **Study notes:** Read with `boltdb_state_internal.go` to understand lock discipline (`getDBCon/deferredCloseDBCon`) and bucket contracts.

## `sources/virtualization-containers/podman/libpod/boltdb_state_internal.go`
- **Purpose:** Internal BoltDB primitives: connection lock/close discipline, bucket lookup helpers, entity decode/load logic, and legacy network port conversion.
- **Important symbols/config:**
  - Bucket/key constants (`ctrBkt`, `podBkt`, `volBkt`, `configKey`, `stateKey`, etc.).
  - `getDBCon()` + `closeDBCon()` use process-local mutex around Bolt open/close.
  - `getContainerConfigFromDB`, `getContainerStateDB`, `getContainerFromDB`, `getPodFromDB`, `getVolumeFromDB`.
  - Port migration helpers: `ocicniPortsToNetTypesPorts`, `compareOCICNIPorts`.
- **Dependencies:** runtime lock manager, OCI runtime registry (`runtime.ociRuntimes`), plugin lookup for volume drivers, `define.ErrDBBadConfig`.
- **Integration role:** Shared decoding/migration core used by higher-level state methods and runtime object rehydration.
- **Risks:**
  - Runtime map mutation (`runtime.ociRuntimes`) during legacy OCI runtime path recovery needs external synchronization assumptions.
  - Backward-compat paths can silently set fallback/missing runtime, affecting later exec/start behavior.
  - Lock retrieval failures (`RetrieveLock`) make object unusable.
- **Study notes:** This file is the canonical place for DB schema key names and backward-compat conversion behavior.

## `sources/virtualization-containers/podman/libpod/common_test.go`
- **Purpose:** Test fixtures/helpers to build representative container/pod objects and compare equality robustly after JSON round-trips.
- **Important symbols/config:**
  - Constructors: `getTestContainer`, `getTestPod`, `getTestCtr1/2`, `getTestPod1/2`.
  - Equality helpers: `testContainersEqual`, `testPodsEqual` with `allowedEmpty` state option.
- **Dependencies:** in-memory lock manager, OCI spec generator, testify, network types, config structs.
- **Integration role:** Shared support for many libpod tests, especially DB persistence and graph tests.
- **Risks:** Uses synthetic paths/specs; good for structural checks, not behavioral runtime realism.
- **Study notes:** Equality strategy intentionally normalizes JSON nil/empty differences.

## `sources/virtualization-containers/podman/libpod/container.go`
- **Purpose:** Core `Container` model + broad accessor/state-query surface (config, namespace, network, health, cgroup, runtime metadata).
- **Important symbols/config:**
  - `Container` struct fields: lock/batched/valid/runtime/ociRuntime/network internals.
  - `ContainerState` persistence schema (exec sessions, network status, health/startup counters, checkpoint metadata, etc.).
  - Namespace enum `LinuxNS` and `String()`.
  - Critical access patterns: unlocked config getters vs locked state getters (`syncContainer()` requirement).
  - Helpers: `parseCgroupPath`, `cGroupPath`, `HasHealthCheck`, `NetworkMode`, `NamespaceMode`.
- **Dependencies:** runtime/state services, OCI spec/storage APIs, unix syscalls, network types.
- **Integration role:** Central domain object used by all API/service layers (`container_api`, exec, inspect, copy, graph).
- **Risks:**
  - Correctness strongly depends on lock+sync discipline; bypassing can expose stale state.
  - Some getters recurse to dependency containers (`PortMappings`, namespace sharing), introducing cross-container failure paths.
  - Cgroup path parsing is heuristic-based; edge cgroup layouts may produce unexpected paths.
- **Study notes:** Distinguish immutable config accessors from runtime state accessors before modifying behavior.

## `sources/virtualization-containers/podman/libpod/container_api.go`
- **Purpose:** High-level container lifecycle and user-facing API methods (init/start/stop/kill/attach/wait/copy/checkpoint/reload/etc.).
- **Important symbols/config:**
  - Lifecycle: `Init`, `Start`, `Stop*`, `Kill`, `Cleanup`, `Sync`, `ReloadNetwork`.
  - Attach APIs: `Attach`, `HTTPAttach`, `AttachResize`.
  - Wait APIs: `Wait`, `WaitForExit`, `WaitForConditionWithInterval`, `waitForConmonExit`.
  - `ContainerCheckpointOptions` and `Checkpoint`/`Restore`.
  - Batch execution mode: `Batch`.
- **Dependencies:** OCI runtime, conmon PID/pidfd polling, events, health-check status, storage/archive copy helpers.
- **Integration role:** Main orchestration layer coordinating locks, state sync, runtime calls, and event emission.
- **Risks:**
  - Multiple unlock/relock transitions (especially wait/attach) can race with external state changes; code mitigates via resync.
  - Stop semantics intentionally idempotent for user UX; internal errors may be suppressed from saved state in specific cases.
  - Condition waiting uses concurrent goroutines; correctness depends on cancellation and shared state APIs.
- **Study notes:** For behavior changes, audit event emission and error persistence (`saveContainerError`) paths.

## `sources/virtualization-containers/podman/libpod/container_commit.go`
- **Purpose:** Commit container filesystem/state to a new image via Buildah import/commit flow.
- **Important symbols/config:**
  - `ContainerCommitOptions` wrapper around `buildah.CommitOptions`.
  - `Commit()` handles pause/unpause, metadata transfer (entrypoint/cmd/env/ports/labels/user/workdir), and optional volume inclusion logic.
- **Dependencies:** buildah, libimage, image transport/store reference parsing, runtime image context.
- **Integration role:** Bridge from running/stopped container metadata to image artifact creation.
- **Risks:**
  - Requires image-based rootfs (`Rootfs` containers rejected).
  - Volume inclusion semantics differ for `IncludeVolumes` false (only certain anonymous/user-added cases).
  - Failure to lookup referenced named volume aborts commit.
- **Study notes:** Review merge behavior of `Changes` with `CommitOptions.OverrideChanges` when troubleshooting Dockerfile-style overrides.

## `sources/virtualization-containers/podman/libpod/container_config.go`
- **Purpose:** Canonical persistent schema for container configuration (immutable once created), split into embedded sub-configs.
- **Important symbols/config:**
  - `ContainerConfig` top-level identity/namespace/lock/dependency fields and embedded configs.
  - Sub-config groups: `ContainerRootFSConfig`, `ContainerSecurityConfig`, `ContainerNameSpaceConfig`, `ContainerNetworkConfig`, `ContainerImageConfig`, `ContainerMiscConfig`.
  - Backward-compat fields in network config (`OldPortMappings`, `LegacyNetworks`, `NetworksDeprecated`) and internal migration flag `rewrite`.
- **Dependencies:** OCI spec, libnetwork types, manifest health structs, storage ID mappings, Podman define/specgen/namespaces types.
- **Integration role:** Shared contract for DB serialization, inspect output generation, and runtime behavior decisions.
- **Risks:**
  - JSON tag stability is critical for backward compatibility; comments warn against renaming several legacy tags.
  - Mixed legacy/current fields can create ambiguous source-of-truth unless migration paths are respected.
- **Study notes:** Treat this file as schema authority before touching DB migration code.

## `sources/virtualization-containers/podman/libpod/container_copy_common.go`
- **Purpose:** Common logic for `cp`-style archive transfer into/out of containers with mount handling, namespace-aware path resolution hooks, and ownership mapping.
- **Important symbols/config:**
  - `copyFromArchive`, `copyToArchive`.
  - Cleanup orchestration: container unmount, named-volume mount/unmount, shutdown handlers.
  - Permission helpers: `getContainerUser`, `idtoolsToRuntimeSpec`.
- **Dependencies:** buildah copier, chroot user lookup, archive decompression, rootless handling, idmap utilities, shutdown framework.
- **Integration role:** Filesystem data-plane for API copy operations.
- **Risks:**
  - Complex cleanup stacks; errors during partial setup can leak mounts if not carefully handled.
  - Copy into named volumes includes a deliberate “copy-up/permissions” hack path; fragile if volume state invariants change.
  - Running-container behavior depends on platform-specific `joinMountAndExec`/`resolveCopyTarget`.
- **Study notes:** Read with `container_copy_linux.go`/`container_copy_freebsd.go` for platform semantics.

## `sources/virtualization-containers/podman/libpod/container_copy_freebsd.go`
- **Purpose:** FreeBSD copy-path specialization.
- **Important symbols/config:** `joinMountAndExec` is a no-op wrapper; `resolveCopyTarget` delegates directly to `resolvePath`.
- **Dependencies:** FreeBSD global mount namespace behavior assumption.
- **Integration role:** Simplifies common copy flow by avoiding namespace switching.
- **Risks:** Assumes global mount visibility model remains valid for supported jail/container setup.
- **Study notes:** Contrast with Linux namespace-joining implementation for behavioral differences.

## `sources/virtualization-containers/podman/libpod/container_copy_linux.go`
- **Purpose:** Linux copy-path specialization using namespace entry for accurate runtime filesystem view.
- **Important symbols/config:**
  - `joinMountAndExec` uses goroutine + `runtime.LockOSThread`, `unshare`, `setns` (PID+mount).
  - `resolveCopyTarget` returns root-relative path for running containers.
- **Dependencies:** unix namespace syscalls, container namespace helpers (`namespacePath`, `inHostPidNS`, `pathAbs`).
- **Integration role:** Ensures copy operations for running containers observe container mount namespace, not host view.
- **Risks:**
  - Namespace join sequence failures propagate directly; subtle platform/kernel behavior can affect reliability.
  - Thread-affinity and channel handoff must remain intact to avoid deadlocks/leaks.
- **Study notes:** Important for debugging copy discrepancies between running vs stopped containers.

## `sources/virtualization-containers/podman/libpod/container_exec.go`
- **Purpose:** Full exec-session subsystem: create/start/attach/stop/cleanup/remove/resize plus lightweight no-session exec path.
- **Important symbols/config:**
  - `ExecConfig`, `ExecSession`, `legacyExecSession`.
  - Session lifecycle APIs: `ExecCreate`, `ExecStart`, `ExecStop`, `ExecCleanup`, `ExecRemove`, `ExecResize`, `ExecHTTPStartAndAttach`.
  - One-shot APIs: `Exec`, `ExecNoSession`, `execLightweight`.
  - Exit-code/state persistence helpers: `readExecExitCode`, `writeExecExitCode`, `justWriteExecExitCode`, bundle-path helpers.
- **Dependencies:** OCI runtime exec methods, pidhandle, attach/resize streams, event system, filesystem bundle layout.
- **Integration role:** Connects user/API exec operations to runtime, DB state, and eventing.
- **Risks:**
  - Many lock release/reacquire windows around attach and cleanup; correctness relies on resync.
  - Legacy/new session coexistence adds complexity in active-session reconciliation.
  - Bundle cleanup retries on `ENOTEMPTY/EBUSY` intentionally unlock/relock container, increasing race surface.
- **Study notes:** Map state transitions (`Created` -> `Running` -> `Stopped`) and where exit code is sourced/written.

## `sources/virtualization-containers/podman/libpod/container_freebsd.go`
- **Purpose:** FreeBSD-specific network-disabled determination.
- **Important symbols/config:** `networkDisabled(c)` checks `CreateNetNS`, `PostConfigureNetNS`, and `state.NetNS`.
- **Dependencies:** container config/state only.
- **Integration role:** Platform hook used by generic `Container.NetworkDisabled()`.
- **Risks:** Semantics differ from Linux; callers should not assume cross-platform identical interpretation.
- **Study notes:** Minimal but affects inspect/status behavior for networking mode checks.

## `sources/virtualization-containers/podman/libpod/container_graph.go`
- **Purpose:** Dependency graph construction/traversal for ordered start/stop/remove/migration across container sets.
- **Important symbols/config:**
  - Graph model: `containerNode`, `ContainerGraph`.
  - Builders/checks: `BuildContainerGraph`, `detectCycles` (Tarjan SCC).
  - Traversals: `startNode`, `traverseNodeInwards`, `stopContainerGraph`, `removeContainerGraph`, `migrateNodeDatabase`.
  - Shared traversal state: `nodeTraversal` with sync maps.
- **Dependencies:** container dependency introspection, lock/state ops, parallel work queue, pod updates, runtime removal/migration state interfaces.
- **Integration role:** Safety/control plane for pod-level or bulk container operations with dependency ordering.
- **Risks:**
  - Error propagation is “viral” to dependent nodes; partial failures can cascade widely.
  - Parallel traversal correctness depends on per-node locks + visited map synchronization.
  - Graph input must be complete; missing dependency IDs fail build.
- **Study notes:** Understand edge direction conventions (`dependsOn` vs `dependedOn`) before modifying traversal logic.

## `sources/virtualization-containers/podman/libpod/container_graph_test.go`
- **Purpose:** Unit coverage for container graph construction and cycle detection with varied topologies.
- **Important symbols/config:** tests for empty graph, single/multi-node no-edge, single/multi-cycle cases, expected `noDepNodes` and `notDependedOnNodes`.
- **Dependencies:** test fixture creators from `common_test.go`, in-memory lock manager, testify assertions.
- **Integration role:** Guards graph invariants and detects regressions in dependency-edge semantics.
- **Risks:** Focused on build-time graph properties; does not validate runtime traversal concurrency behavior.
- **Study notes:** Good quick reference for intended interpretation of dependency fields (`UserNsCtr`, `NetNsCtr`, etc.).

## `sources/virtualization-containers/podman/libpod/container_healthcheck_test.go`
- **Purpose:** Unit tests for `Container.HasHealthCheck()` semantics.
- **Important symbols/config:** verifies false on nil/empty/`NONE` sentinel and true on real command forms.
- **Dependencies:** manifest health config type, testify.
- **Integration role:** Prevents regressions in wait-condition and inspect logic that depend on healthcheck presence detection.
- **Risks:** Narrow scope; does not test full healthcheck execution/state transitions.
- **Study notes:** Confirms case-insensitive handling of `"NONE"` sentinel.

## `sources/virtualization-containers/podman/libpod/container_inspect.go`
- **Purpose:** Builds Docker/Podman-compatible inspect payloads from container config/state/spec/runtime storage data.
- **Important symbols/config:**
  - Entry points: `Inspect`, `inspectLocked`, `getContainerInspectData`.
  - Mount/security helpers: `GetMounts`, `GetSecurityOptions`, `parseMountOptionsForInspect`.
  - Config/host config generators: `generateInspectContainerConfig`, `generateInspectContainerHostConfig`.
  - Device/throttle helpers: `GetDevices`, `blkioDeviceThrottle`.
- **Dependencies:** storage driver metadata, OCI spec/state file parsing, healthcheck logs, network info generation, signal/unit formatting.
- **Integration role:** Main data translation layer for `podman inspect` and API consumers.
- **Risks:**
  - Pulls from both config and state-spec (`specFromState`), so drift/corruption in state files can affect output.
  - Some runtime-only values tolerate errors (e.g., cgroup path if stopped), others are fatal.
  - Mount option parsing is permissive (“garbage in, garbage out” behavior noted in comments).
- **Study notes:** When debugging inspect mismatches, trace which fields come from config vs live state vs OCI spec file.

## `sources/virtualization-containers/podman/libpod/container_inspect_freebsd.go`
- **Purpose:** FreeBSD-specific population of inspect host-config fields.
- **Important symbols/config:** `platformInspectContainerHostConfig` sets `PidMode`, `UTSMode`, and device list.
- **Dependencies:** generic namespace/device helpers and FreeBSD assumptions.
- **Integration role:** Platform extension point called by generic inspect host-config generation.
- **Risks:** Limited field coverage vs Linux; parity gaps may exist by design.
- **Study notes:** Use as platform delta reference when comparing inspect outputs across OSes.

