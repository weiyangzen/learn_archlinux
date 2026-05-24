# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/exec_create_request.go

Source group: `group-037344-3210d7bac45e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/change_type.go`
- **Purpose:** Generated enum base type for filesystem change kinds in container APIs.
- **Important symbols/configuration:** `type ChangeType uint8`; documented mapping `0/1/2 -> C/A/D`.
- **Dependencies:** None.
- **Integration role:** Shared by change-report DTOs (e.g., `FilesystemChange`).
- **Risks:** Generated file; manual edits will be overwritten.
- **Study notes:** Actual symbolic constants/formatting logic live in `change_types.go`.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/change_types.go`
- **Purpose:** Defines semantic constants and string rendering for `ChangeType`.
- **Important symbols/configuration:** `ChangeModify`, `ChangeAdd`, `ChangeDelete`; `String()` returns `"C"`, `"A"`, `"D"`.
- **Dependencies:** `ChangeType` from `change_type.go`.
- **Integration role:** Converts numeric wire/state values to compact change codes.
- **Risks:** Unknown values stringify to `""`, which can hide invalid state if not validated upstream.
- **Study notes:** No parser from `"C"/"A"/"D"` back to enum in this package.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/commit.go`
- **Purpose:** Container commit API response alias.
- **Important symbols/configuration:** `type CommitResponse = common.IDResponse`.
- **Dependencies:** `github.com/moby/moby/api/types/common`.
- **Integration role:** Reuses shared “object ID” response shape.
- **Risks:** Alias couples commit response schema to common ID contract.
- **Study notes:** “Distinct type” behavior (custom methods/docs) is not possible with alias.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/config.go`
- **Purpose:** Portable container runtime configuration model (image-level/container-level intent).
- **Important symbols/configuration:** `MinimumDuration`; `HealthConfig` alias; large `Config` struct with portability guidance and `omitempty` hash-compat requirement.
- **Dependencies:** `time`, `docker-image-spec` healthcheck type, `network.PortSet`.
- **Integration role:** Core input/output object for create/inspect flows; paired with `HostConfig` for non-portable settings.
- **Risks:** Mixed required/omitempty fields can affect backward compatibility and hash stability; pointer fields (`StopTimeout`, `Healthcheck`) encode “unset vs zero”.
- **Study notes:** Comments explicitly separate portable vs host-specific concerns.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/container.go`
- **Purpose:** Main container API response types (prune, inspect, summary, state, mounts, archive path stats).
- **Important symbols/configuration:** `PruneReport`, `PathStat`, `MountPoint`, `State`, `Summary`, `InspectResponse`.
- **Dependencies:** `os`, `time`, `mount`, `storage`, OCI descriptor type.
- **Integration role:** Shapes data returned by `/containers/*` endpoints and inspect/list views.
- **Risks:** Many optional pointers (`GraphDriver`, `Storage`, `Size*`) require nil-safe handling; JSON tags include legacy naming (`Id`) and mixed casing.
- **Study notes:** `MountPoint` and `State` are shared primitives across summary and inspect.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/create_request.go`
- **Purpose:** Request wrapper for container creation.
- **Important symbols/configuration:** `CreateRequest` embeds `*Config` and includes `HostConfig` + `NetworkingConfig`.
- **Dependencies:** `network.NetworkingConfig`.
- **Integration role:** Combines portable + non-portable + networking inputs in one API payload.
- **Risks:** Embedded `*Config` can be nil; callers must ensure required fields exist.
- **Study notes:** Explicitly models Docker’s “Config + HostConfig + NetworkingConfig” split.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/create_response.go`
- **Purpose:** Generated response DTO for create endpoint.
- **Important symbols/configuration:** `CreateResponse{ID, Warnings}` with required fields.
- **Dependencies:** None.
- **Integration role:** Standard return payload from container create.
- **Risks:** Generated file overwrite risk; consumers should not rely on undocumented fields.
- **Study notes:** Uses JSON key `"Id"` (capitalization matters for clients).

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/disk_usage.go`
- **Purpose:** Generated DTO for container disk-usage summaries.
- **Important symbols/configuration:** `DiskUsage{ActiveCount, Items, Reclaimable, TotalCount, TotalSize}`.
- **Dependencies:** `Summary` type.
- **Integration role:** Aggregated response for system/data usage APIs.
- **Risks:** `int64` counters/sizes should be treated carefully in languages with smaller integer ranges.
- **Study notes:** `Items` includes per-container summaries, not just totals.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/errors.go`
- **Purpose:** Internal typed error wrapper for invalid parameters.
- **Important symbols/configuration:** `errInvalidParameter` embedding `error`; marker method `InvalidParameter()`; `Unwrap()`.
- **Dependencies:** None.
- **Integration role:** Enables semantic error classification and wrapping.
- **Risks:** Methods are on pointer receiver; returning non-pointer wrapper elsewhere can break marker/unwrap behavior.
- **Study notes:** Check consistency of `&errInvalidParameter{...}` vs value returns across package.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/exec.go`
- **Purpose:** Types for exec create/inspect APIs.
- **Important symbols/configuration:** `ExecCreateResponse` alias, `ExecInspectResponse`, `ExecProcessConfig`.
- **Dependencies:** `common.IDResponse`.
- **Integration role:** Represents lifecycle/state of exec sessions inside containers.
- **Risks:** `ExitCode *int` uses nil to mean “not exited”; must not be treated as zero.
- **Study notes:** TODO notes alias should eventually become a distinct type.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/exec_create_request.go`
- **Purpose:** Request payload for creating exec command.
- **Important symbols/configuration:** `ExecCreateRequest` fields for user, tty, env, cwd, cmd, attach flags, `ConsoleSize`.
- **Dependencies:** None.
- **Integration role:** Subset of container config specialized for one exec invocation.
- **Risks:** Field comments imply behavior contracts not validated here.
- **Study notes:** `ConsoleSize` pointer encodes optional terminal sizing.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/exec_start_request.go`
- **Purpose:** Request payload for starting an existing exec instance.
- **Important symbols/configuration:** `ExecStartRequest{Detach, Tty, ConsoleSize}`.
- **Dependencies:** None.
- **Integration role:** Controls attach/detach and TTY behavior at start time.
- **Risks:** `ConsoleSize` ignored when `Tty=false`; clients should avoid assuming resize effect.
- **Study notes:** Marked as temporary/bridge struct in comment.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/filesystem_change.go`
- **Purpose:** Generated DTO for a single filesystem diff entry.
- **Important symbols/configuration:** `FilesystemChange{Kind ChangeType, Path string}`.
- **Dependencies:** `ChangeType`.
- **Integration role:** Element type for container “changes” APIs.
- **Risks:** Generated file; schema changes come from swagger, not manual edits.
- **Study notes:** `Kind` required, so empty/invalid default enum should be handled before serialization.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/health.go`
- **Purpose:** Healthcheck status model and validator.
- **Important symbols/configuration:** `HealthStatus` constants, `Health`, `HealthSummary`, `HealthcheckResult`, `ValidateHealthStatus`.
- **Dependencies:** `fmt`, `strings`, `time`, local `errInvalidParameter`.
- **Integration role:** Used in inspect/list/state surfaces to expose health state/history.
- **Risks:** `ValidateHealthStatus` returns `errInvalidParameter` by value (not pointer), inconsistent with pointer-based marker wrapper usage elsewhere.
- **Study notes:** `NoHealthcheck` included in summary status set, but `Health.Status` comment mentions only starting/healthy/unhealthy.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/hostconfig.go`
- **Purpose:** Defines non-portable host/runtime/container-engine configuration and validation helpers.
- **Important symbols/configuration:** Namespace/isolation/network/user/pid modes; `RestartPolicy` + validator; `Resources`; `HostConfig`; container mode parsers `containerID`/`validContainer`.
- **Dependencies:** `errors`, `fmt`, `net/netip`, `strings`, `go-units`, `blkiodev`, `mount`, `network`.
- **Integration role:** Central schema for host-specific create/update behavior across Linux/Windows.
- **Risks:** Very broad surface; many stringly-typed modes and cross-platform semantics can drift; compatibility logic (empty restart policy) preserves legacy behavior but may mask misconfiguration.
- **Study notes:** Mode helpers (`IsHost`, `IsContainer`, `Valid`, `NetworkName` split by build tags) are critical for consistent daemon/client behavior.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/hostconfig_unix.go`
- **Purpose:** Unix-specific implementations for isolation/network-mode helpers.
- **Important symbols/configuration:** `Isolation.IsValid`, `NetworkMode.IsBridge/IsHost/IsUserDefined/NetworkName`.
- **Dependencies:** `network` constants.
- **Integration role:** Provides Linux/Unix interpretation for shared mode APIs.
- **Risks:** Behavior differs from Windows file; cross-platform callers must not assume identical `NetworkName`.
- **Study notes:** User-defined network detection is exclusion-based.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/hostconfig_windows.go`
- **Purpose:** Windows-specific implementations for isolation/network-mode helpers.
- **Important symbols/configuration:** Windows accepts `hyperv`/`process`; bridge maps to NAT; host mode unsupported.
- **Dependencies:** `network` constants.
- **Integration role:** Platform specialization under non-unix build.
- **Risks:** `IsHost()` always false; code expecting host-mode parity with Unix can misbehave.
- **Study notes:** `NetworkName()` includes unreachable host-mode branch for forward compatibility/comment clarity.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/network_settings.go`
- **Purpose:** API-exposed container networking state structures.
- **Important symbols/configuration:** `NetworkSettings{SandboxID,SandboxKey,Ports,Networks}` and summary variant.
- **Dependencies:** `network.PortMap`, `network.EndpointSettings`.
- **Integration role:** Embedded in inspect/summary responses.
- **Risks:** Endpoint map values are pointers; nil checks required during traversal.
- **Study notes:** Summary intentionally excludes low-level sandbox identifiers/ports details.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/port_summary.go`
- **Purpose:** Generated port mapping summary DTO.
- **Important symbols/configuration:** `PortSummary{IP, PrivatePort, PublicPort, Type}`; enum doc for protocol values.
- **Dependencies:** `net/netip`.
- **Integration role:** Used in container listing summaries.
- **Risks:** `Type` is plain string, so protocol constraints are doc-level unless validated elsewhere.
- **Study notes:** `PublicPort` optional; absent means not published.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/state.go`
- **Purpose:** Container lifecycle state enum + validator.
- **Important symbols/configuration:** `ContainerState` constants (`created`, `running`, etc.), `ValidateContainerState`.
- **Dependencies:** `fmt`, `strings`, local `errInvalidParameter`.
- **Integration role:** Shared state vocabulary across list/inspect/wait semantics.
- **Risks:** Same value-vs-pointer `errInvalidParameter` inconsistency as health validator.
- **Study notes:** `validStates` list used only for error message composition.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/stats.go`
- **Purpose:** Full container resource statistics schema (CPU/memory/network/IO/pids, Linux+Windows).
- **Important symbols/configuration:** `StatsResponse` and nested `CPUStats`, `MemoryStats`, `BlkioStats`, `NetworkStats`, `StorageStats`, `PreCPUStats` delta fields.
- **Dependencies:** `time`.
- **Integration role:** Wire model for `/containers/{id}/stats` streaming/snapshot APIs.
- **Risks:** Platform-conditional fields require OS-aware parsing; many optional/zero fields can be misinterpreted; unit differences Linux vs Windows are easy to mishandle.
- **Study notes:** Includes previous sample fields (`PreRead`, `PreCPUStats`) for client-side rate calculations.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/top_response.go`
- **Purpose:** Generated response for container process list (`top`).
- **Important symbols/configuration:** `TopResponse{Processes [][]string, Titles []string}`.
- **Dependencies:** None.
- **Integration role:** Tabular process data transport for CLI/UI rendering.
- **Risks:** Positional string arrays require strict client alignment with `Titles`.
- **Study notes:** Structure mirrors `ps` output semantics, not strongly typed process fields.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/update_response.go`
- **Purpose:** Generated response DTO for container update endpoint.
- **Important symbols/configuration:** `UpdateResponse{Warnings []string}`.
- **Dependencies:** None.
- **Integration role:** Communicates non-fatal update caveats.
- **Risks:** Warnings are free-form text; not stable for programmatic logic.
- **Study notes:** No explicit success boolean; success implied by HTTP status.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/wait_exit_error.go`
- **Purpose:** Generated error payload model used in wait responses.
- **Important symbols/configuration:** `WaitExitError{Message string}`.
- **Dependencies:** None.
- **Integration role:** Nested under wait response to describe wait-time failure details.
- **Risks:** Only message text, no machine-readable code.
- **Study notes:** Field is optional in parent response.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/wait_response.go`
- **Purpose:** Generated response DTO for container wait endpoint.
- **Important symbols/configuration:** `WaitResponse{Error *WaitExitError, StatusCode int64}`.
- **Dependencies:** `WaitExitError`.
- **Integration role:** Reports container exit code and optional wait error.
- **Risks:** `StatusCode` may coexist with non-nil `Error`; clients should define precedence rules.
- **Study notes:** Required exit status enables deterministic wait completion handling.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/container/waitcondition.go`
- **Purpose:** Defines wait strategy modes for container wait API calls.
- **Important symbols/configuration:** `WaitConditionNotRunning`, `WaitConditionNextExit`, `WaitConditionRemoved`.
- **Dependencies:** None.
- **Integration role:** Drives server-side blocking semantics for wait operations.
- **Risks:** Subtle behavioral differences (`not-running` vs `next-exit`) can cause unexpected blocking if misunderstood.
- **Study notes:** Comments clearly document edge behavior when container is already exited/created.

