# Research: sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/exec_create_request.go

Source group: `group-027753-926d5833b9d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/change_type.go`
- **Purpose:** Defines `ChangeType` enum base type (`uint8`) for filesystem diff kinds.
- **Important symbols/config:** `type ChangeType uint8`; swagger-documented mapping `0/1/2 -> C/A/D`.
- **Dependencies:** None.
- **Integration role:** Shared enum used by container filesystem-change API payloads.
- **Risks:** Generated file; manual edits will be overwritten.
- **Study notes:** Actual constant names/behavior are implemented in `change_types.go`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/change_types.go`
- **Purpose:** Implements concrete change constants and string serialization.
- **Important symbols/config:** `ChangeModify`, `ChangeAdd`, `ChangeDelete`; `func (ChangeType) String()`.
- **Dependencies:** `ChangeType` from `change_type.go`.
- **Integration role:** Converts internal enum values to Docker CLI/API-like short codes (`C`, `A`, `D`).
- **Risks:** Unknown enum values stringify to `""`, which can hide invalid states if not validated.
- **Study notes:** Used by change-listing paths (`/containers/{id}/changes` style responses).

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/commit.go`
- **Purpose:** Declares commit API response type.
- **Important symbols/config:** `type CommitResponse = common.IDResponse` (alias).
- **Dependencies:** `github.com/moby/moby/api/types/common`.
- **Integration role:** Reuses common “ID-only” response schema for container commit results.
- **Risks:** Alias couples behavior/schema changes to `common.IDResponse`.
- **Study notes:** No local fields; inspect `common.IDResponse` for JSON shape.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/config.go`
- **Purpose:** Defines portable container runtime config (`Config`) plus healthcheck alias.
- **Important symbols/config:** `MinimumDuration = 1ms`; `HealthConfig` alias; `Config` fields for env/cmd/image/ports/labels/stop semantics.
- **Dependencies:** `time`, `dockerspec.HealthcheckConfig`, `network.PortSet`.
- **Integration role:** Core payload for create/inspect/image-config compatibility; pairs with `HostConfig` for full container spec.
- **Risks:** Hash-compat note requires `omitempty` discipline for added fields; duration unit confusion guarded only by constant (not enforced here).
- **Study notes:** Portable vs non-portable split is central: `Config` vs `HostConfig`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/container.go`
- **Purpose:** Holds major container API response models (prune, inspect, summary, state, mount metadata).
- **Important symbols/config:** `PruneReport`, `PathStat`, `MountPoint`, `State`, `Summary`, `InspectResponse`.
- **Dependencies:** `os`, `time`, `mount`, `storage`, OCI descriptor type.
- **Integration role:** JSON contracts for `/containers/json`, `/containers/{id}/json`, archive endpoints, prune endpoint.
- **Risks:** `State.StartedAt/FinishedAt` are strings (not `time.Time`); optional pointer fields can be nil and must be handled carefully.
- **Study notes:** `Summary` is lightweight list view; `InspectResponse` is richer object graph.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/create_request.go`
- **Purpose:** Defines request wrapper for container creation.
- **Important symbols/config:** `CreateRequest` embedding `*Config`, plus `HostConfig` and `NetworkingConfig`.
- **Dependencies:** `network.NetworkingConfig`.
- **Integration role:** Single API input envelope for daemon create calls.
- **Risks:** Embedded `*Config` can be nil; callers must validate before marshal/use.
- **Study notes:** Encodes portable + host-specific + networking in one request object.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/create_response.go`
- **Purpose:** Swagger-generated create response schema.
- **Important symbols/config:** `CreateResponse{ID, Warnings}` with JSON tags `Id` and `Warnings`.
- **Dependencies:** None.
- **Integration role:** Contract for successful container creation responses.
- **Risks:** Generated file; edits are non-durable.
- **Study notes:** `Warnings` is required even when empty.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/disk_usage.go`
- **Purpose:** Swagger-generated container disk-usage summary.
- **Important symbols/config:** `DiskUsage{ActiveCount, Items, Reclaimable, TotalCount, TotalSize}`.
- **Dependencies:** `Summary` type.
- **Integration role:** Part of system-disk-usage style API reporting for containers.
- **Risks:** Integer fields are `int64`; downstream should avoid unit ambiguity (bytes vs count fields).
- **Study notes:** `Items` embeds per-container summaries for detail views.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/errors.go`
- **Purpose:** Defines typed invalid-parameter wrapper error.
- **Important symbols/config:** `errInvalidParameter`, marker method `InvalidParameter()`, `Unwrap()`.
- **Dependencies:** Go `error` interface only.
- **Integration role:** Enables error classification (invalid user input) across validators in this package.
- **Risks:** Mixed return styles (`errInvalidParameter{...}` value vs `&errInvalidParameter{...}` pointer) depend on method set expectations by consumers.
- **Study notes:** Marker-pattern likely used by higher-level error helpers via interface checks.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/exec.go`
- **Purpose:** Models exec lifecycle responses and process config.
- **Important symbols/config:** `ExecCreateResponse` alias, `ExecInspectResponse`, `ExecProcessConfig`.
- **Dependencies:** `common.IDResponse`.
- **Integration role:** Contracts for `/exec/{id}/json` and exec-create responses.
- **Risks:** `ExitCode *int` nil means “not available yet”; must distinguish from zero exit code.
- **Study notes:** `DetachKeys` is `[]byte`, not string; serialization/UX conversions may be needed.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/exec_create_request.go`
- **Purpose:** Request payload for creating an exec instance in a running container.
- **Important symbols/config:** `ExecCreateRequest` fields: user, tty, env, cwd, cmd, stream attachments, `ConsoleSize`.
- **Dependencies:** None.
- **Integration role:** Input schema for exec-create API.
- **Risks:** Comment says subset of `Config`, but semantics differ (runtime exec context); misuse can cause expectation mismatches.
- **Study notes:** `ConsoleSize` pointer allows omit vs explicit zero dimensions.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/exec_start_request.go`
- **Purpose:** Start-time options for a created exec instance.
- **Important symbols/config:** `ExecStartRequest{Detach, Tty, ConsoleSize}`.
- **Dependencies:** None.
- **Integration role:** Input for exec-start endpoint to control attach/terminal behavior.
- **Risks:** `ConsoleSize` ignored when `Tty=false`; caller may assume resize still applies.
- **Study notes:** Minimal “transport-time” config; command itself is defined at exec-create.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/filesystem_change.go`
- **Purpose:** Swagger-generated model for one filesystem change record.
- **Important symbols/config:** `FilesystemChange{Kind ChangeType, Path string}`.
- **Dependencies:** `ChangeType`.
- **Integration role:** Element type for filesystem-diff/change listing APIs.
- **Risks:** Generated; manual edits lost.
- **Study notes:** Pairs with `ChangeType.String()` for user-facing rendering.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/health.go`
- **Purpose:** Defines health status enums, health result structs, and validation.
- **Important symbols/config:** `HealthStatus` constants (`none/starting/healthy/unhealthy`), `Health`, `HealthSummary`, `HealthcheckResult`, `ValidateHealthStatus`.
- **Dependencies:** `fmt`, `strings`, `time`, local `errInvalidParameter`.
- **Integration role:** Used in inspect/summary responses and health-related filtering/validation paths.
- **Risks:** Validation returns value `errInvalidParameter` (not pointer); code checking concrete pointer type may miss it.
- **Study notes:** `NoHealthcheck` exists for summary contexts; `Health` struct comment excludes it for live state.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/hostconfig.go`
- **Purpose:** Main non-portable host/runtime config schema plus namespace modes, restart policy, resource limits, and validators.
- **Important symbols/config:** Mode types (`CgroupnsMode`, `IpcMode`, `NetworkMode`, `PidMode`, etc.), `Resources`, `HostConfig`, `RestartPolicy` + `ValidateRestartPolicy`, helpers `containerID`/`validContainer`.
- **Dependencies:** `errors`, `fmt`, `net/netip`, `strings`, `go-units`, `blkiodev`, `mount`, `network`.
- **Integration role:** Critical daemon API contract for host-coupled container behavior (cgroups, namespaces, mounts, logging, restart semantics).
- **Risks:** Very broad surface; platform and API-version compatibility pitfalls. Some validators intentionally allow legacy/empty values for backward compatibility.
- **Study notes:** Namespaces and mode parsing depend heavily on string conventions (`container:<id>`); restart-policy validation is one key guardrail.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/hostconfig_unix.go`
- **Purpose:** Unix-specific implementations for isolation/network-mode helpers.
- **Important symbols/config:** `Isolation.IsValid`, `NetworkMode.IsBridge/IsHost/IsUserDefined/NetworkName`.
- **Dependencies:** `network` package constants.
- **Integration role:** Build-tagged behavior shaping mode validation and network naming on non-Windows platforms.
- **Risks:** Divergence from Windows logic is intentional; cross-platform callers must not assume identical mode sets.
- **Study notes:** On Unix, bridge/host are explicit first-class modes.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/hostconfig_windows.go`
- **Purpose:** Windows-specific isolation/network-mode helper behavior.
- **Important symbols/config:** `Isolation.IsValid` allows `hyperv`/`process`; bridge maps to `nat`; `IsHost` hardcoded false.
- **Dependencies:** `network` package constants.
- **Integration role:** Platform override for Windows daemon semantics.
- **Risks:** Host-network unsupported on Windows; logic relying on host-mode availability must branch by OS.
- **Study notes:** `NetworkName()` returns `nat` for bridge equivalence.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/network_settings.go`
- **Purpose:** Defines network settings models for inspect and summary views.
- **Important symbols/config:** `NetworkSettings{SandboxID,SandboxKey,Ports,Networks}`, `NetworkSettingsSummary`.
- **Dependencies:** `network.PortMap`, `network.EndpointSettings`.
- **Integration role:** Exposes runtime networking state in container API responses.
- **Risks:** `Networks` map values are pointers; nil entries possible and should be handled defensively.
- **Study notes:** Summary type intentionally trims fields for list endpoints.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/port_summary.go`
- **Purpose:** Swagger-generated port mapping summary model.
- **Important symbols/config:** `PortSummary{IP netip.Addr, PrivatePort, PublicPort, Type}`.
- **Dependencies:** `net/netip`.
- **Integration role:** Used in `Summary.Ports` for `/containers/json`.
- **Risks:** `Type` is plain string though documented enum-like values; invalid values can slip through without explicit validation here.
- **Study notes:** `IP` uses modern `netip.Addr`, not `string` or `net.IP`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/state.go`
- **Purpose:** Defines container lifecycle state enum and validator.
- **Important symbols/config:** `ContainerState` constants (`created`, `running`, etc.), `ValidateContainerState`.
- **Dependencies:** `fmt`, `strings`, local `errInvalidParameter`.
- **Integration role:** Normalizes state values used across inspect/summary/filtering.
- **Risks:** Same value-vs-pointer `errInvalidParameter` pattern as health validator.
- **Study notes:** `StateDead` semantics include failed deletion cleanup on daemon restart.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/stats.go`
- **Purpose:** Comprehensive metrics schema for container stats across Linux/Windows.
- **Important symbols/config:** `StatsResponse` and nested `CPUStats`, `MemoryStats`, `BlkioStats`, `NetworkStats`, `PidsStats`, `StorageStats`, plus pre-sample fields.
- **Dependencies:** `time`.
- **Integration role:** Response contract for streaming/one-shot stats endpoints.
- **Risks:** Mixed platform semantics/units (Linux ns vs Windows 100ns); many optional/OS-specific fields require careful client interpretation.
- **Study notes:** `PreRead`/`PreCPUStats` support delta calculations; comments document cgroup v2 partial population caveats.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/top_response.go`
- **Purpose:** Swagger-generated response for container process listing (`top`).
- **Important symbols/config:** `TopResponse{Processes [][]string, Titles []string}`.
- **Dependencies:** None.
- **Integration role:** Encodes tabular process output for top endpoint.
- **Risks:** Positional data in `Processes` depends on `Titles` order; consumers must align indexes.
- **Study notes:** Generic string matrix preserves daemon/ps variability.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/update_response.go`
- **Purpose:** Swagger-generated response for container update operations.
- **Important symbols/config:** `UpdateResponse{Warnings []string}`.
- **Dependencies:** None.
- **Integration role:** Communicates non-fatal update caveats.
- **Risks:** No structured warning codes; clients may need text parsing for automation.
- **Study notes:** Empty warnings list still represents successful update.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/wait_exit_error.go`
- **Purpose:** Swagger-generated error payload element for wait results.
- **Important symbols/config:** `WaitExitError{Message string}`.
- **Dependencies:** None.
- **Integration role:** Nested under wait response when wait finishes with error context.
- **Risks:** Message-only shape lacks typed error metadata.
- **Study notes:** Optional field; absent error object indicates normal wait completion.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/wait_response.go`
- **Purpose:** Swagger-generated container wait response model.
- **Important symbols/config:** `WaitResponse{Error *WaitExitError, StatusCode int64}`.
- **Dependencies:** `WaitExitError`.
- **Integration role:** Contract for wait endpoint completion result.
- **Risks:** `StatusCode` required even when `Error` exists; callers should interpret both.
- **Study notes:** Use with `WaitCondition` values from `waitcondition.go`.

### `sources/virtualization-containers/buildah/vendor/github.com/moby/moby/api/types/container/waitcondition.go`
- **Purpose:** Defines accepted wait-condition selectors for container wait behavior.
- **Important symbols/config:** `WaitConditionNotRunning`, `WaitConditionNextExit`, `WaitConditionRemoved`.
- **Dependencies:** None.
- **Integration role:** Input enum guiding daemon blocking semantics in wait API.
- **Risks:** Behavioral differences are subtle (`not-running` vs `next-exit`); incorrect choice can cause unexpected blocking.
- **Study notes:** Default is `not-running`; `next-exit` is edge-case-safe when current state is already exited/created.

