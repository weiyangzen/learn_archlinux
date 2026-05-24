# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/exec_create_request.go

Source group: `group-033734-fdef29da61b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/change_type.go`
- **Purpose:** Declares `ChangeType` (`uint8`) for filesystem-diff change kinds; generated from swagger.
- **Important symbols/config:** `type ChangeType uint8`, documented numeric mapping (`0` modify, `1` add, `2` delete).
- **Dependencies:** None.
- **Integration role:** Base enum used by `FilesystemChange.Kind` and string-mapped in `change_types.go`.
- **Risks:** Generated file; manual edits will be overwritten.
- **Study notes:** Treat docs and runtime constants together (`change_types.go` is canonical for behavior).

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/change_types.go`
- **Purpose:** Defines concrete `ChangeType` constants and printable code mapping.
- **Important symbols/config:** `ChangeModify`, `ChangeAdd`, `ChangeDelete`; `func (ChangeType) String() string` returns `"C"`, `"A"`, `"D"`.
- **Dependencies:** `ChangeType` from `change_type.go`.
- **Integration role:** Used when serializing/displaying filesystem change results.
- **Risks:** Unknown enum returns empty string, which can hide invalid values.
- **Study notes:** Validate callers that depend on non-empty string output.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/commit.go`
- **Purpose:** API response type for commit operation.
- **Important symbols/config:** `type CommitResponse = common.IDResponse` (type alias, not new type).
- **Dependencies:** `github.com/moby/moby/api/types/common`.
- **Integration role:** Shares standard `{ID}` response shape with other endpoints.
- **Risks:** Alias couples behavior/JSON shape to `common.IDResponse` changes.
- **Study notes:** Check `common.IDResponse` to confirm schema guarantees.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/config.go`
- **Purpose:** Defines portable container runtime config (`Config`) plus healthcheck alias.
- **Important symbols/config:** `MinimumDuration = 1ms`; `HealthConfig` alias; large `Config` struct with portability contract and `omitempty` stability note.
- **Dependencies:** `time`, `dockerspec.HealthcheckConfig`, `network.PortSet`.
- **Integration role:** Core payload in create/inspect APIs and image/container compatibility hashing paths.
- **Risks:** Comments warn hash/compatibility sensitivity if fields lack `omitempty`; duration unit mistakes mitigated by `MinimumDuration`.
- **Study notes:** Distinguish portable `Config` vs non-portable `HostConfig` from `hostconfig.go`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/container.go`
- **Purpose:** Main container API model set (prune, path stat, mount points, state, summary, inspect).
- **Important symbols/config:** `PruneReport`, `PathStat`, `MountPoint`, `State`, `Summary`, `InspectResponse`.
- **Dependencies:** `os`, `time`, `mount`, `storage`, `ocispec`.
- **Integration role:** Backs `/containers/json`, `/containers/{id}/json`, archive stat, prune endpoints.
- **Risks:** Mixed pointer/non-pointer optional fields can affect backward compatibility and omitted JSON behavior.
- **Study notes:** Compare `Summary` vs `InspectResponse` to understand lightweight vs full inspect contracts.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/create_request.go`
- **Purpose:** Request wrapper for container create API.
- **Important symbols/config:** `CreateRequest` embeds `*Config`, adds `HostConfig` and `NetworkingConfig`.
- **Dependencies:** `network.NetworkingConfig`.
- **Integration role:** Combines portable + host + network settings in one request body.
- **Risks:** Embedded `*Config` can be `nil`; consumers must defensively handle.
- **Study notes:** Schema aligns with daemon create endpoint layering.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/create_response.go`
- **Purpose:** Generated response model for container creation.
- **Important symbols/config:** `CreateResponse{ID, Warnings}` with `json:"Id"`/`json:"Warnings"`.
- **Dependencies:** None.
- **Integration role:** Returned by create API clients/servers.
- **Risks:** Generated; edits lost. `Required` semantics live in swagger, not enforced by Go type system.
- **Study notes:** Keep key casing (`Id`) in mind for wire compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/disk_usage.go`
- **Purpose:** Generated model for container disk-usage accounting.
- **Important symbols/config:** `DiskUsage{ActiveCount, Items []Summary, Reclaimable, TotalCount, TotalSize}`.
- **Dependencies:** `Summary` type from `container.go`.
- **Integration role:** Likely response model for system/data usage endpoints.
- **Risks:** Numeric fields are `int64`; ensure no unsigned assumptions in consumers.
- **Study notes:** `Items` reuse summary schema, so summary changes can ripple.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/errors.go`
- **Purpose:** Internal error wrapper marking invalid parameters.
- **Important symbols/config:** `errInvalidParameter` embeds `error`; methods `InvalidParameter()` and `Unwrap()`.
- **Dependencies:** None.
- **Integration role:** Enables typed error classification and unwrapping across validators.
- **Risks:** Marker method has pointer receiver, but some validators return value form elsewhere; classification may be inconsistent.
- **Study notes:** Audit `Validate*` callsites for `errors.As` expectations.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/exec.go`
- **Purpose:** Models exec-create and exec-inspect APIs.
- **Important symbols/config:** `ExecCreateResponse` alias; `ExecInspectResponse`; `ExecProcessConfig`.
- **Dependencies:** `common.IDResponse`.
- **Integration role:** Represents lifecycle/status of exec instances inside containers.
- **Risks:** `ExitCode *int` nullable semantics require caller distinction between “not exited” and real code.
- **Study notes:** Field JSON tags mix uppercase key names matching historical API.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/exec_create_request.go`
- **Purpose:** Request config subset for creating exec sessions.
- **Important symbols/config:** `ExecCreateRequest` with TTY, attach flags, env, command, `ConsoleSize`.
- **Dependencies:** None.
- **Integration role:** Input to `exec create` endpoint.
- **Risks:** No built-in validation; invalid combinations handled downstream.
- **Study notes:** Structure intentionally mirrors a subset of container `Config`.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/exec_start_request.go`
- **Purpose:** Start options for an existing exec session.
- **Important symbols/config:** `ExecStartRequest{Detach, Tty, ConsoleSize}`.
- **Dependencies:** None.
- **Integration role:** Input to `exec start`; controls attachment and terminal sizing.
- **Risks:** `ConsoleSize` ignored when `Tty=false`; callers may assume otherwise.
- **Study notes:** Minimal “temp struct” indicates legacy/compat shim usage.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/filesystem_change.go`
- **Purpose:** Generated model for one filesystem diff entry.
- **Important symbols/config:** `FilesystemChange{Kind ChangeType, Path string}`.
- **Dependencies:** `ChangeType`.
- **Integration role:** Returned by container filesystem changes APIs.
- **Risks:** `Kind` required but enum validity still depends on producer correctness.
- **Study notes:** Pair with `ChangeType.String()` for user-facing rendering.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/health.go`
- **Purpose:** Health status domain model plus validation.
- **Important symbols/config:** `HealthStatus` constants (`none/starting/healthy/unhealthy`), `Health`, `HealthSummary`, `HealthcheckResult`, `ValidateHealthStatus`.
- **Dependencies:** `fmt`, `strings`, `time`, internal `errInvalidParameter`.
- **Integration role:** Embedded in container state/summary for health reporting.
- **Risks:** `ValidateHealthStatus` returns `errInvalidParameter` by value (not pointer), unlike some other validators.
- **Study notes:** `NoHealthcheck` is valid for summary, while `Health.Status` comment lists runtime states.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/hostconfig.go`
- **Purpose:** Non-portable host/runtime config and namespace/resource policy definitions.
- **Important symbols/config:** Namespace/isolation mode types and helpers; `RestartPolicy` + `ValidateRestartPolicy`; `Resources`; `HostConfig`; parsing helpers `containerID`/`validContainer`.
- **Dependencies:** `errors`, `fmt`, `net/netip`, `strings`, `go-units`, `blkiodev`, `mount`, `network`.
- **Integration role:** Core daemon-facing host configuration for create/update paths.
- **Risks:** Large cross-platform struct is high-change surface; subtle mode validation differences and backward-compat exceptions (`RestartPolicy.Name == ""`).
- **Study notes:** Read together with `hostconfig_unix.go` and `hostconfig_windows.go` for platform-specific network/isolation semantics.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/hostconfig_unix.go`
- **Purpose:** Unix-specific implementations for isolation and network mode helpers.
- **Important symbols/config:** `Isolation.IsValid`, `NetworkMode.IsBridge/IsHost/IsUserDefined/NetworkName`.
- **Dependencies:** `network` constants.
- **Integration role:** Build-tagged behavior shaping mode interpretation on non-Windows builds.
- **Risks:** Same `NetworkMode` string can resolve differently across OSes.
- **Study notes:** `IsUserDefined` excludes default/bridge/host/none/container modes.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/hostconfig_windows.go`
- **Purpose:** Windows-specific versions of isolation/network mode logic.
- **Important symbols/config:** `Isolation.IsValid` permits `hyperv` and `process`; bridge maps to `network.NetworkNat`; `IsHost` hardcoded false.
- **Dependencies:** `network`.
- **Integration role:** Ensures API semantics match Windows networking/isolation capabilities.
- **Risks:** Behavior divergence from Unix can cause cross-platform config bugs.
- **Study notes:** `NetworkName()` returns `nat` for bridge-mode equivalent.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/network_settings.go`
- **Purpose:** Container network settings models for inspect and summary responses.
- **Important symbols/config:** `NetworkSettings{SandboxID, SandboxKey, Ports, Networks}` and `NetworkSettingsSummary`.
- **Dependencies:** `network.PortMap`, `network.EndpointSettings`.
- **Integration role:** Attached to summary/inspect container responses.
- **Risks:** `Networks` map values are pointers; nil entries must be handled safely.
- **Study notes:** Summary intentionally omits sandbox internals.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/port_summary.go`
- **Purpose:** Generated port mapping summary model.
- **Important symbols/config:** `PortSummary{IP netip.Addr, PrivatePort, PublicPort, Type}`.
- **Dependencies:** `net/netip`.
- **Integration role:** Used in container list summaries.
- **Risks:** `Type` is plain string despite documented enum; validation is external.
- **Study notes:** `IP` omitempty implies unspecified binding support.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/state.go`
- **Purpose:** Enumerates container lifecycle state strings and validator.
- **Important symbols/config:** `ContainerState` constants (`created`, `running`, etc.), `ValidateContainerState`.
- **Dependencies:** `fmt`, `strings`, `errInvalidParameter`.
- **Integration role:** Shared state type across `State`, `Summary`, filters, and API inputs.
- **Risks:** Same pointer/value invalid-parameter inconsistency as `health.go`.
- **Study notes:** `StateDead` has cleanup-on-daemon-restart semantics in docs.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/stats.go`
- **Purpose:** Full container metrics schema for streaming/point-in-time stats.
- **Important symbols/config:** CPU, memory, blkio, network, pids, storage structs; top-level `StatsResponse` with `Read/PreRead` and `PreCPUStats`.
- **Dependencies:** `time`.
- **Integration role:** Wire format for container stats endpoints across Linux/Windows.
- **Risks:** Platform-conditional fields, mixed units (ns vs 100ns), and optional omissions can cause miscalculated dashboards.
- **Study notes:** Consumers should branch on `OSType` and presence of fields, not assume uniform availability.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/top_response.go`
- **Purpose:** Generated response model for container `top`.
- **Important symbols/config:** `TopResponse{Processes [][]string, Titles []string}`.
- **Dependencies:** None.
- **Integration role:** Encodes process table output from daemon.
- **Risks:** Positional `[][]string` requires strict alignment with `Titles`.
- **Study notes:** Treat rows as schema-by-index, not typed objects.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/update_response.go`
- **Purpose:** Generated response for container update operation.
- **Important symbols/config:** `UpdateResponse{Warnings []string}`.
- **Dependencies:** None.
- **Integration role:** Returns non-fatal adjustment warnings after runtime update requests.
- **Risks:** No structured warning code/type, only free-text strings.
- **Study notes:** Clients may need string matching for UX, which is brittle.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/wait_exit_error.go`
- **Purpose:** Generated nested error payload for wait responses.
- **Important symbols/config:** `WaitExitError{Message string}`.
- **Dependencies:** None.
- **Integration role:** Attached under `WaitResponse.Error`.
- **Risks:** Message-only error loses machine-readable classification.
- **Study notes:** `omitempty` means absence must be interpreted as no wait error.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/wait_response.go`
- **Purpose:** Generated wait endpoint success payload.
- **Important symbols/config:** `WaitResponse{Error *WaitExitError, StatusCode int64}`.
- **Dependencies:** `WaitExitError`.
- **Integration role:** Used by container wait API to report exit and optional error context.
- **Risks:** `StatusCode` required even when `Error` exists; callers must handle both fields jointly.
- **Study notes:** Prefer explicit checks for `Error != nil` over status-only handling.

## `sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/container/waitcondition.go`
- **Purpose:** Declares wait condition enum for selecting wait behavior.
- **Important symbols/config:** `WaitConditionNotRunning`, `WaitConditionNextExit`, `WaitConditionRemoved`.
- **Dependencies:** None.
- **Integration role:** Parameter type for wait API semantics.
- **Risks:** No local validator; invalid strings can pass until server-side checks.
- **Study notes:** `next-exit` semantics are edge-sensitive when container already non-running.

