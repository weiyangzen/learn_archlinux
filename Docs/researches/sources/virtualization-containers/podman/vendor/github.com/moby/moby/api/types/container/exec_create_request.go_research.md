# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/container/exec_create_request.go

Source group: `group-035341-141fc2ef618b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `change_type.go`
- **Purpose**: Defines `ChangeType` enum base type (`uint8`) for filesystem change kinds in container APIs.
- **Important symbols/config**: `type ChangeType uint8`; swagger docs map values `0/1/2` to modified/added/deleted.
- **Dependencies**: None.
- **Integration role**: Shared primitive used by change-report payload types (e.g., filesystem change responses).
- **Risks**: Generated file; manual edits are overwritten. Numeric enum values must stay stable for wire compatibility.
- **Study notes**: Pair with `change_types.go` for semantic constants and string rendering.

### `change_types.go`
- **Purpose**: Declares concrete `ChangeType` constants and string conversion.
- **Important symbols/config**: `ChangeModify=0`, `ChangeAdd=1`, `ChangeDelete=2`; `String()` returns `"C"|"A"|"D"` or `""`.
- **Dependencies**: Local `ChangeType`.
- **Integration role**: Canonical mapping for API/client display and serialization-side interpretation.
- **Risks**: Unknown values stringify to empty string (silent ambiguity unless validated elsewhere).
- **Study notes**: Watch for callers depending on `String()` output rather than numeric kind.

### `commit.go`
- **Purpose**: Defines commit API response type alias.
- **Important symbols/config**: `type CommitResponse = common.IDResponse`.
- **Dependencies**: `github.com/moby/moby/api/types/common`.
- **Integration role**: Reuses common ID response schema for container commit endpoint.
- **Risks**: Alias means upstream shape changes in `IDResponse` propagate here automatically.
- **Study notes**: Track shared response contracts in `common` for cross-endpoint consistency.

### `config.go`
- **Purpose**: Portable container runtime config model.
- **Important symbols/config**: `MinimumDuration` guard (`1ms`); `HealthConfig` alias; major fields in `Config` (env, cmd, image, volumes, healthcheck, stop behavior, labels, shell).
- **Dependencies**: `time`, docker image spec healthcheck type, `network.PortSet`.
- **Integration role**: Core request/inspect payload component; paired with `HostConfig` for non-portable host-specific settings.
- **Risks**: Hash/compat note requires new fields to be `omitempty`; duration unit mistakes mitigated by minimum constant.
- **Study notes**: Distinguish portable (`Config`) vs host-specific (`HostConfig`) responsibilities.

### `container.go`
- **Purpose**: Central response models for container list/inspect/prune/archive metadata and state.
- **Important symbols/config**: `PruneReport`, `PathStat`, `MountPoint`, `State`, `Summary`, `InspectResponse`.
- **Dependencies**: `os`, `time`, mount/storage types, OCI descriptor.
- **Integration role**: Shapes high-traffic Engine API endpoints (`/containers/json`, `/containers/{id}/json`, prune, archive).
- **Risks**: Struct field names/tags (`Id` vs `ID`, optional pointers) are wire-critical; platform-specific semantics embedded in comments.
- **Study notes**: Compare `Summary` vs `InspectResponse` for “brief vs full” contract differences.

### `create_request.go`
- **Purpose**: Request wrapper for container create.
- **Important symbols/config**: `CreateRequest` embeds `*Config`; optional `HostConfig`, `NetworkingConfig`.
- **Dependencies**: `network.NetworkingConfig`.
- **Integration role**: Main input envelope for create API combining portable and host/network settings.
- **Risks**: Embedded pointer can be nil; callers must build coherent combinations across config layers.
- **Study notes**: Understand defaulting/validation paths for absent sub-config blocks.

### `create_response.go`
- **Purpose**: Create API response schema.
- **Important symbols/config**: `CreateResponse { ID json:"Id", Warnings []string }`.
- **Dependencies**: None.
- **Integration role**: Returned by container create endpoint.
- **Risks**: Generated; tag casing (`Id`) must be preserved for compatibility.
- **Study notes**: Warnings channel non-fatal create issues.

### `disk_usage.go`
- **Purpose**: Container resource disk-usage summary model.
- **Important symbols/config**: `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- **Dependencies**: `Summary` type.
- **Integration role**: Used in system/container usage reporting endpoints.
- **Risks**: Generated optional fields (`omitempty`) may be absent; consumers must handle partial data.
- **Study notes**: `Items` links usage reporting to normal container summary schema.

### `errors.go`
- **Purpose**: Internal error wrapper marking invalid-parameter errors.
- **Important symbols/config**: `errInvalidParameter` with `InvalidParameter()` marker and `Unwrap()`.
- **Dependencies**: Go `error` interface behavior.
- **Integration role**: Enables typed error classification in validation functions.
- **Risks**: Pointer receiver marker; returning non-pointer or value form elsewhere may break type checks.
- **Study notes**: Used by state/health/restart validation for consistent API error semantics.

### `exec.go`
- **Purpose**: Exec lifecycle response models.
- **Important symbols/config**: `ExecCreateResponse` alias to `common.IDResponse`; `ExecInspectResponse`; `ExecProcessConfig`.
- **Dependencies**: `common.IDResponse`.
- **Integration role**: Supports `/exec/create` and `/exec/{id}/json` APIs.
- **Risks**: `ExitCode *int` is nullable; consumers must distinguish “not finished” from actual `0`.
- **Study notes**: `DetachKeys []byte` and user/privileged fields affect terminal/session behavior analysis.

### `exec_create_request.go`
- **Purpose**: Input schema for creating exec processes in containers.
- **Important symbols/config**: User, privilege, tty, console size, attach flags, env, cwd, command args.
- **Dependencies**: None.
- **Integration role**: Narrow subset of container config reused for exec sessions.
- **Risks**: Attach/tty combinations can be invalid in practice; no local validation shown here.
- **Study notes**: Compare with `ExecStartRequest` to separate creation-time vs start-time knobs.

### `exec_start_request.go`
- **Purpose**: Start-time options for an existing exec instance.
- **Important symbols/config**: `Detach`, `Tty`, optional `ConsoleSize`.
- **Dependencies**: None.
- **Integration role**: Request body for exec start endpoint.
- **Risks**: Console size ignored unless `Tty=true`; callers may assume otherwise.
- **Study notes**: Minimal “temp struct” indicates compatibility-focused API surface.

### `filesystem_change.go`
- **Purpose**: Schema for one filesystem diff entry.
- **Important symbols/config**: `Kind ChangeType`, `Path string`.
- **Dependencies**: `ChangeType`.
- **Integration role**: Change-list payload element for container filesystem diff endpoints.
- **Risks**: Generated required fields; invalid/unknown `Kind` handling depends on upstream validation.
- **Study notes**: Interpret with `ChangeType` constants/string mapping for UI output.

### `health.go`
- **Purpose**: Health status domain model plus validation.
- **Important symbols/config**: `HealthStatus` enum values (`none/starting/healthy/unhealthy`), `Health`, `HealthSummary`, `HealthcheckResult`, `ValidateHealthStatus`.
- **Dependencies**: `fmt`, `strings`, `time`, local `errInvalidParameter`.
- **Integration role**: Embedded in container state/summary/inspect data and request validation paths.
- **Risks**: Validation returns `errInvalidParameter` value (not pointer), unlike other validators; downstream type checks must account for that.
- **Study notes**: Distinguish full log-bearing `Health` from compact `HealthSummary`.

### `hostconfig.go`
- **Purpose**: Non-portable host/runtime configuration plus many mode enums and validators.
- **Important symbols/config**: Namespace/network/isolation modes; restart policy + `ValidateRestartPolicy`; `Resources`, `HostConfig`, `UpdateConfig`; helper parsers `containerID`, `validContainer`.
- **Dependencies**: `errors`, `fmt`, `net/netip`, `strings`, `go-units`, `blkiodev`, `mount`, `network`.
- **Integration role**: Core host-specific create/update contract; mode helper methods centralize semantics used by daemon/client logic.
- **Risks**: Many stringly-typed modes; backward-compat exceptions (empty restart policy) can preserve legacy quirks; platform split behavior requires per-OS awareness.
- **Study notes**: Treat this as the primary compatibility surface for container runtime policy and resource controls.

### `hostconfig_unix.go`
- **Purpose**: Unix-specific implementations for isolation/network mode helpers.
- **Important symbols/config**: `Isolation.IsValid`, `NetworkMode.IsBridge/IsHost/IsUserDefined/NetworkName`.
- **Dependencies**: `network` package; build tag `!windows`.
- **Integration role**: Selects Unix networking semantics at compile time.
- **Risks**: Behavior diverges from Windows file; tests must run per-OS target.
- **Study notes**: User-defined network detection excludes default/bridge/host/none/container modes.

### `hostconfig_windows.go`
- **Purpose**: Windows-specific mode helper behavior.
- **Important symbols/config**: `Isolation.IsValid` allows default/hyperv/process; bridge maps to NAT; `IsHost` always false.
- **Dependencies**: `network` package.
- **Integration role**: Compile-time Windows semantics for network/isolation handling.
- **Risks**: Host network mode unsupported on Windows; callers assuming parity with Unix can mis-handle.
- **Study notes**: `NetworkName` returns `NetworkNat` for bridge equivalent.

### `network_settings.go`
- **Purpose**: Container network state response models.
- **Important symbols/config**: `NetworkSettings` with sandbox IDs, `Ports network.PortMap`, endpoint map; `NetworkSettingsSummary`.
- **Dependencies**: `network` package.
- **Integration role**: Embedded in inspect/list responses.
- **Risks**: Endpoint map values are pointers and may be nil/partial.
- **Study notes**: Summary type intentionally narrower for list endpoints.

### `port_summary.go`
- **Purpose**: Swagger model for port mapping summary.
- **Important symbols/config**: `IP netip.Addr`, `PrivatePort`, optional `PublicPort`, `Type` enum-like string (`tcp|udp|sctp`).
- **Dependencies**: `net/netip`.
- **Integration role**: Element type in container `Summary.Ports`.
- **Risks**: Generated but `Type` is plain string; strict enum enforcement is external.
- **Study notes**: `netip.Addr` zero value vs omitted field affects JSON handling expectations.

### `state.go`
- **Purpose**: Container lifecycle state enum and validator.
- **Important symbols/config**: `ContainerState` constants; `ValidateContainerState`.
- **Dependencies**: `fmt`, `strings`, local invalid-parameter error type.
- **Integration role**: Used in state-bearing responses and input validation.
- **Risks**: Validation returns `errInvalidParameter` value form like `health.go`.
- **Study notes**: Includes transitional states (`restarting`, `removing`) important for wait logic.

### `stats.go`
- **Purpose**: Full container metrics schema across CPU/memory/IO/network/PIDs, Linux and Windows.
- **Important symbols/config**: `StatsResponse` and nested types (`CPUStats`, `MemoryStats`, `BlkioStats`, `NetworkStats`, `StorageStats`, etc.); `Read/PreRead` sampling fields.
- **Dependencies**: `time`.
- **Integration role**: Contract for stats streaming/snapshot APIs consumed by monitoring tooling.
- **Risks**: Heavy platform-conditional semantics; fields may be omitted/zero depending on OS/cgroup version and one-shot mode.
- **Study notes**: Delta calculations rely on `PreCPUStats` + timestamps; consumers must guard for missing preread sample.

### `top_response.go`
- **Purpose**: Response model for container process listing (`top`).
- **Important symbols/config**: `Titles []string`, `Processes [][]string`.
- **Dependencies**: None.
- **Integration role**: Encodes `ps`-like tabular output via title/value arrays.
- **Risks**: Positional schema (array columns) is brittle if title order changes.
- **Study notes**: Consumers should map each row by `Titles` index rather than fixed column assumptions.

### `update_response.go`
- **Purpose**: Response schema for container update operation.
- **Important symbols/config**: `Warnings []string`.
- **Dependencies**: None.
- **Integration role**: Returns non-fatal side effects/limitations from update endpoint.
- **Risks**: Generated model; warnings may be present even when update succeeds.
- **Study notes**: Treat warnings as actionable compatibility/runtime hints.

### `wait_exit_error.go`
- **Purpose**: Error payload for wait responses.
- **Important symbols/config**: `WaitExitError { Message string }`.
- **Dependencies**: None.
- **Integration role**: Nested in wait response to carry textual error details.
- **Risks**: Optional message only; no typed code field for machine classification.
- **Study notes**: Must be interpreted alongside wait status code and endpoint behavior.

### `wait_response.go`
- **Purpose**: Wait endpoint success response model.
- **Important symbols/config**: `Error *WaitExitError`, required `StatusCode int64`.
- **Dependencies**: `WaitExitError`.
- **Integration role**: Core contract for container wait completion semantics.
- **Risks**: `Error` can coexist with status semantics depending on daemon behavior; client logic should handle both.
- **Study notes**: Required status code makes this usable even when error payload absent.

### `waitcondition.go`
- **Purpose**: Enumerates wait-mode options controlling when wait unblocks.
- **Important symbols/config**: `WaitConditionNotRunning`, `WaitConditionNextExit`, `WaitConditionRemoved`.
- **Dependencies**: None.
- **Integration role**: Input parameter domain for wait API behavior.
- **Risks**: Subtle semantics (`next-exit` can block through current exited/created states until next run/exit/remove).
- **Study notes**: Critical for orchestrators to avoid deadlocks or unexpected early returns.

