# Research: sources/virtualization-containers/moby/daemon/cluster/executor/container/validate_windows_test.go

Source group: `group-032405-e14bcf26371f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/adapter.go`
- **Purpose:** Low-level Swarm task container adapter that translates controller intents into daemon/backend calls (image pull, network/volume prep, create/start/stop/remove, logs/events).
- **Important symbols/config:** `containerAdapter` fields (`backend`, `imageBackend`, `volumeBackend`, `dependencies`), `pullImage`, `waitNodeAttachments`, `create`, `start`, `shutdown`, `logs`; constants `nodeAttachmentReadyInterval`.
- **Dependencies:** Docker daemon backend interfaces (`executorpkg.Backend`, `ImageBackend`, `VolumeBackend`), Swarm task model (`api.Task`), image reference/digest parsing, rate limiter for pull/log spam control.
- **Integration role:** Called by `controller` and `networkAttacherController` as the execution boundary to Engine APIs; `containerConfig` provides normalized task-derived runtime settings.
- **Risks:** Busy-wait loops (`waitNodeAttachments`, `waitClusterVolumes`) can stall until context timeout; `pullImage` tolerates failures (by design) so stale images may run; partial assumptions on default network normalization and overlay attachment behavior.
- **Study notes:** Error-handling intentionally distinguishes retryable/not-found/network-active cases; log subscription path preserves timestamps/details then maps to Swarm log stream semantics.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/adapter_test.go`
- **Purpose:** Verifies `waitNodeAttachments` blocks until missing overlay network attachment appears and ignores non-overlay networks.
- **Important symbols/config:** `TestWaitNodeAttachment`, daemon attachment store setup via `ResetAttachments`, goroutine + `doneChan` synchronization.
- **Dependencies:** Real `daemon.Daemon` attachment store behavior, `containerConfig.networks` map with `api.Network` driver names.
- **Integration role:** Guards controller `Prepare` behavior that depends on node attachment readiness.
- **Risks:** Timing-based sleeps (`200ms`) can be flaky under heavy CI load; test uses shared mutable map update (`attachments`) but single-threaded in this test flow.
- **Study notes:** Confirms expected polling semantics rather than event-driven signaling.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/attachment.go`
- **Purpose:** Controller for attachment-only tasks (unmanaged container network attachment lifecycle from Swarm agent perspective).
- **Important symbols/config:** `networkAttacherController`, `Prepare`→`createNetworks`, `Start`→`networkAttach`, `Wait`→`waitForDetach`, `Remove`→`removeNetworks`.
- **Dependencies:** Same backend/adapter stack as regular container controller, but only network-oriented operations are exercised.
- **Integration role:** Selected by executor when `TaskSpec.Attachment` runtime is used.
- **Risks:** `Update/Shutdown/Terminate/Close` are no-ops; behavior relies heavily on backend correctness for detach signaling and cleanup.
- **Study notes:** Minimal controller intentionally narrows scope to attachment workflow only.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/container.go`
- **Purpose:** Core task-to-engine config translation layer (`containerConfig`) for names, labels, mounts, resources, networking, privileges, service metadata.
- **Important symbols/config:** `newContainerConfig/setTask`, `config`, `hostConfig`, `resources`, `createNetworkingConfig/getEndpointConfig`, `serviceConfig`, `networkCreateRequest`, `applyPrivileges`, `eventFilter`, `validateMounts` precondition.
- **Dependencies:** SwarmKit task schema, Docker API config structs, conversion helpers (`convert`, `genericresource`, `netiputil`, `sliceutil`), backend lookup for predefined networks.
- **Integration role:** Single source of truth for how Swarm task spec becomes daemon container/network create inputs.
- **Risks:** Silent error drops in some conversions (`json.Unmarshal` for tmpfs options, duration parsing ignores errors, CSI mount path lookup ignores `Get` error); map keying networks by name can overwrite duplicates.
- **Study notes:** Label precedence is explicit (spec labels < task annotation labels < system labels); networking handles predefined network ID remap and ingress-exposed ports extraction.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/container_test.go`
- **Purpose:** Unit coverage for key conversion behaviors (isolation, label override precedence, credential spec to security opts, tmpfs options translation).
- **Important symbols/config:** `TestIsolationConversion`, `TestContainerLabels`, `TestCredentialSpecConversion`, `TestTmpfsConversion`.
- **Dependencies:** `containerConfig.hostConfig/labels` logic and Docker API mount/container types.
- **Integration role:** Regression guard for Swarm→Engine config mapping fidelity.
- **Risks:** Tests focus on happy paths/selected modes; many branches in `applyPrivileges`, resources, network config are not covered here.
- **Study notes:** Explicitly documents testing shortcut of passing `nil` volume getter (unsafe for CSI in production).

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/controller.go`
- **Purpose:** Main Swarm exec controller for container task lifecycle (prepare/start/wait/logs/shutdown/terminate/remove/close) with health and event coordination.
- **Important symbols/config:** `controller` state (`pulled`, `cancelPull`, `closed`), `Prepare` timeouts (`waitNodeAttachmentsTimeout`, 5m cluster volume wait), `Start` health-gated service binding, `Wait` + `checkHealth`, `Logs` rate limiter (10 MB/s), `defaultGossipConvergeDelay`.
- **Dependencies:** Adapter APIs, container/event/network types, `cerrdefs` classification, Swarm log publisher interface, `rate` limiter.
- **Integration role:** Implements `exec.Controller` used by Swarm agent runtime loop; mediates idempotency and operational behavior around Engine races/failures.
- **Risks:** Known race around start-after-inspect; fixed sleep for gossip convergence may not fit cluster variance; event-driven waits can block until context cancellation in some edge cases; pull errors are logged but not fatal by design.
- **Study notes:** Error semantics are intentionally nuanced (`ErrTaskPrepared`, `ErrTaskStarted`, wrapped `exitError` with causal unhealthy marker); service binding activation depends on healthcheck state.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/errors.go`
- **Purpose:** Package-level sentinel errors for common controller/config failure states.
- **Important symbols/config:** `ErrImageRequired`, `ErrContainerDestroyed`, `ErrContainerUnhealthy`.
- **Dependencies:** Standard `errors` package only.
- **Integration role:** Shared typed semantics across config validation and lifecycle handling.
- **Risks:** Sentinel-only errors carry little structured context unless wrapped by callers.
- **Study notes:** `ErrContainerUnhealthy` is central to health-check flow and exit-cause propagation.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/executor.go`
- **Purpose:** Swarm executor implementation that describes node capabilities, applies node/network attachment updates, and constructs task controllers.
- **Important symbols/config:** `executor` struct (`node`, `nodeObj`, dependency manager), `Describe`, `Configure`, `Controller`, `SetNetworkBootstrapKeys`, `sortedPlugins`.
- **Dependencies:** Engine system info/plugin manager, Swarm agent dependency manager/template getter, network setup/removal backend APIs, plugin controller path.
- **Integration role:** Top-level bridge between Swarm agent and Docker daemon runtime (container, attachment, plugin runtimes).
- **Risks:** `Configure` handles malformed attachments defensively but still relies on non-nil fields in deeper branches; deletes managed networks best-effort (warns on active endpoints); one TODO ignores CSI `NodeInfo` errors.
- **Study notes:** Tracks prior node attachments (`nodeObj`) to detect removed/changed LB attachments; selects `networkAttacherController` for attachment tasks and plugin runtime only in experimental mode.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/health_test.go`
- **Purpose:** Verifies `checkHealth` only triggers on unhealthy events and ignores other health/container events.
- **Important symbols/config:** `TestHealthStates`, event subscription setup, `logAndExpect` helper, real `daemon.LogContainerEvent`.
- **Dependencies:** Daemon event service implementation and controller event filtering (`task.id`/name labels).
- **Integration role:** Protects health-monitor behavior used by `Wait` and `Start` paths.
- **Risks:** 1-second timeout can be brittle under slow test environments; assumes event routing behavior of daemon test setup.
- **Study notes:** Confirms only `ActionHealthStatusUnhealthy` yields `ErrContainerUnhealthy`.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/network.go`
- **Purpose:** Converts Swarm IPAM config to Docker network IPAM config with aggregated validation errors.
- **Important symbols/config:** `ipamConfig`, `errors.Join`, `MaybeParseCIDR`, `MaybeParseAddr`, gateway `Unmap()`.
- **Dependencies:** `netiputil` parse helpers, Docker network types, Swarm API IPAM struct.
- **Integration role:** Used by network creation paths in `container.go` and `executor.Configure` (ingress setup).
- **Risks:** Returns partially filled config even with joined errors; callers may append invalid/empty fields depending on handling.
- **Study notes:** Error accumulation is field-specific, useful for diagnostics without failing fast at first parse error.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/validate.go`
- **Purpose:** Validates mount semantics early for task container specs.
- **Important symbols/config:** `validateMounts`, absolute-path checks, type-specific source constraints, unknown-type rejection.
- **Dependencies:** `filepath.IsAbs`, Swarm `api.Mount` type enum.
- **Integration role:** Called during `newContainerConfig` setup, preventing invalid task specs from reaching create/start stages.
- **Risks:** Path semantics depend on platform behavior of `filepath`; validation is syntactic and does not verify runtime existence except bind-source existence later in `adapter.checkMounts`.
- **Study notes:** Cluster mounts are intentionally accepted without extra checks in this layer.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/validate_test.go`
- **Purpose:** Tests mount validation behavior across bind/volume/target/tmpfs/invalid-type cases via controller creation.
- **Important symbols/config:** `newTestControllerWithMount`, `TestControllerValidateMount*` cases, string-matching expected errors.
- **Dependencies:** `newController` path (thus `newContainerConfig` + `validateMounts`), OS-specific absolute-path constants.
- **Integration role:** Regression guard ensuring invalid specs fail at controller construction.
- **Risks:** Error assertion via substring matching can be brittle to message text changes; does not deeply test `checkMounts` start-time filesystem existence semantics except indirectly.
- **Study notes:** Demonstrates distinction: non-existent bind source passes construction but is enforced later at start.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/validate_unix_test.go`
- **Purpose:** Unix-only constants for absolute/existing path expectations used by shared validation tests.
- **Important symbols/config:** `testAbsPath`, `testAbsNonExistent`.
- **Dependencies:** Build tag `!windows`.
- **Integration role:** Platform fixture file for `validate_test.go`.
- **Risks:** None significant; simple test-data holder.
- **Study notes:** Keeps cross-platform validation tests readable and deterministic.

### `sources/virtualization-containers/moby/daemon/cluster/executor/container/validate_windows_test.go`
- **Purpose:** Windows-specific validation test for named pipe source requirement.
- **Important symbols/config:** Build tag `windows`, `TestControllerValidateMountNamedPipe`, Windows absolute path constants.
- **Dependencies:** Same `newTestControllerWithMount` helper and mount validation path.
- **Integration role:** Completes platform-specific mount validation coverage.
- **Risks:** Limited Windows coverage (only named pipe case); other Windows path edge cases are not exercised here.
- **Study notes:** Confirms explicit error when `MountTypeNamedPipe` has empty source.

