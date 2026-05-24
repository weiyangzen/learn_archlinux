# Research: sources/virtualization-containers/moby/api/types/container/hostconfig_unix_test.go

Source group: `group-032329-ad1400239c6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/api/types/container/change_type.go`
- **Purpose:** Defines `ChangeType` (`uint8`) enum-like type for filesystem diff kinds.
- **Important symbols/config:** Swagger docs map values `0/1/2` to Modified/Added/Deleted.
- **Dependencies:** None (generated file).
- **Integration role:** Shared type used by API models (e.g., filesystem change payloads).
- **Risks:** Generated; manual edits will be overwritten. Numeric values are wire-contract sensitive.
- **Study notes:** Behavior is implemented in `change_types.go` via constants + `String()`.

### FILE: `sources/virtualization-containers/moby/api/types/container/change_types.go`
- **Purpose:** Defines semantic constants for `ChangeType` and display conversion.
- **Important symbols/config:** `ChangeModify=0`, `ChangeAdd=1`, `ChangeDelete=2`; `String()` returns `"C"|"A"|"D"`.
- **Dependencies:** Uses local `ChangeType`.
- **Integration role:** Bridges numeric API values with classic diff markers.
- **Risks:** Unknown values stringify to `""`, which can hide invalid/forward values if unchecked.
- **Study notes:** No validation helper exists; callers should guard unknown values explicitly.

### FILE: `sources/virtualization-containers/moby/api/types/container/commit.go`
- **Purpose:** Container commit API response type.
- **Important symbols/config:** `type CommitResponse = common.IDResponse` (alias, not new type).
- **Dependencies:** `github.com/moby/moby/api/types/common`.
- **Integration role:** Reuses shared ID response schema across endpoints.
- **Risks:** Alias means methods/typing behavior is exactly `common.IDResponse`; no container-specific extension point.
- **Study notes:** Pattern repeats in exec create response.

### FILE: `sources/virtualization-containers/moby/api/types/container/config.go`
- **Purpose:** Defines portable container runtime config (`Config`) and healthcheck alias.
- **Important symbols/config:** `MinimumDuration = 1ms` for health timing sanity; many fields intentionally `omitempty` for hash compatibility; `HealthConfig` aliases docker image spec.
- **Dependencies:** `time`, `dockerspec`, `network.PortSet`.
- **Integration role:** Core payload embedded in create request and inspect response.
- **Risks:** JSON tag choices affect compatibility hashes (`v1Compatibility`); pointer fields (`StopTimeout`, `Healthcheck`) signal tri-state semantics.
- **Study notes:** Distinguishes portable config from host-specific `HostConfig`; this split is central to API design.

### FILE: `sources/virtualization-containers/moby/api/types/container/config_test.go`
- **Purpose:** Guards JSON marshaling stability for `Config`.
- **Important symbols/config:** Confirms `Config{}` and `Config{OnBuild: []string{}}` serialize identically with omitted `OnBuild`.
- **Dependencies:** `encoding/json`, `gotest.tools/v3/assert`.
- **Integration role:** Prevents accidental API output drift from struct tag/zero-value changes.
- **Risks:** Golden string assertion is strict; intentional field/tag additions require test updates.
- **Study notes:** Demonstrates backward-compatibility priority over minimal JSON output.

### FILE: `sources/virtualization-containers/moby/api/types/container/container.go`
- **Purpose:** Primary container API models for prune/archive/summary/inspect/state/mounts.
- **Important symbols/config:** `PruneReport`, `PathStat`, `MountPoint`, `State`, `Summary`, `InspectResponse`.
- **Dependencies:** `os`, `time`, `mount`, `storage`, OCI image descriptor.
- **Integration role:** Shapes major `/containers/*` response bodies; central interoperability layer.
- **Risks:** Mixed pointer/non-pointer fields encode presence semantics; platform-dependent fields (`Propagation`, labels, storage) can be misinterpreted by clients.
- **Study notes:** `Summary` is list-view; `InspectResponse` is detail-view with richer nested structs.

### FILE: `sources/virtualization-containers/moby/api/types/container/create_request.go`
- **Purpose:** Request model for container create.
- **Important symbols/config:** Embeds `*Config`; optional `HostConfig` and `NetworkingConfig`.
- **Dependencies:** `network.NetworkingConfig`.
- **Integration role:** Canonical create payload wrapper across API/CLI/SDK.
- **Risks:** Nil embedded `*Config` may be legal at type level but likely invalid at runtime.
- **Study notes:** Explicitly codifies portable vs non-portable vs network dimensions.

### FILE: `sources/virtualization-containers/moby/api/types/container/create_response.go`
- **Purpose:** Generated schema for container create response.
- **Important symbols/config:** Required `Id` and `Warnings`.
- **Dependencies:** None besides std tags (generated).
- **Integration role:** Wire contract for successful create endpoint.
- **Risks:** Required fields in schema; producer/consumer mismatch can break strict clients.
- **Study notes:** Generated from swagger; avoid manual edits.

### FILE: `sources/virtualization-containers/moby/api/types/container/disk_usage.go`
- **Purpose:** Generated model for container resource disk-usage summary.
- **Important symbols/config:** `ActiveCount`, `Items []Summary`, `Reclaimable`, `TotalCount`, `TotalSize`.
- **Dependencies:** Local `Summary`.
- **Integration role:** Used in system/data usage reporting endpoints.
- **Risks:** `int64` size counters can overflow in extreme aggregations if mishandled externally.
- **Study notes:** `Items` couples usage report with per-container summary model.

### FILE: `sources/virtualization-containers/moby/api/types/container/errors.go`
- **Purpose:** Defines local invalid-parameter error wrapper.
- **Important symbols/config:** `errInvalidParameter` with marker method `InvalidParameter()` and `Unwrap()`.
- **Dependencies:** None direct.
- **Integration role:** Enables typed invalid-argument detection without importing heavy external error packages.
- **Risks:** Wrapper type is pointer in most uses; value/pointer mismatch can affect type assertions.
- **Study notes:** Tests use marker-interface detection to keep API types package lightweight.

### FILE: `sources/virtualization-containers/moby/api/types/container/exec.go`
- **Purpose:** Exec API response and process metadata models.
- **Important symbols/config:** `ExecCreateResponse` alias to `common.IDResponse`; `ExecInspectResponse`; `ExecProcessConfig`.
- **Dependencies:** `common` types.
- **Integration role:** Contracts for `/exec/{id}/json` and exec creation flows.
- **Risks:** `ExitCode *int` uses nil for “not exited yet”; client code must differentiate nil vs 0.
- **Study notes:** Field tags include uppercase JSON keys for compatibility with historical API format.

### FILE: `sources/virtualization-containers/moby/api/types/container/exec_create_request.go`
- **Purpose:** Request payload for creating an exec instance in a container.
- **Important symbols/config:** Command/env/user/tty/attach flags and optional `ConsoleSize`.
- **Dependencies:** None external.
- **Integration role:** Subset of container config specialized for exec.
- **Risks:** Attach/tty combinations can produce surprising stream behavior if mismatched with start options.
- **Study notes:** `Privileged` here is exec-level elevation toggle, not container-wide security mode.

### FILE: `sources/virtualization-containers/moby/api/types/container/exec_start_request.go`
- **Purpose:** Request payload for starting a created exec instance.
- **Important symbols/config:** `Detach`, `Tty`, optional `ConsoleSize`.
- **Dependencies:** None.
- **Integration role:** Runtime control plane for exec invocation.
- **Risks:** `ConsoleSize` ignored unless `Tty=true`; callers may think resize applied when it is not.
- **Study notes:** Comment indicates temporary adapter struct, hinting historical layering.

### FILE: `sources/virtualization-containers/moby/api/types/container/filesystem_change.go`
- **Purpose:** Generated schema for one filesystem change record.
- **Important symbols/config:** Required `Kind ChangeType` and `Path`.
- **Dependencies:** Local `ChangeType`.
- **Integration role:** Response item type for container filesystem diff endpoints.
- **Risks:** `Kind` numeric+enum semantics depend on shared constants; unknown kinds need defensive handling.
- **Study notes:** Generated; authoritative for API docs alignment.

### FILE: `sources/virtualization-containers/moby/api/types/container/health.go`
- **Purpose:** Health status enums/models and validator.
- **Important symbols/config:** `HealthStatus` constants (`none/starting/healthy/unhealthy`), `Health`, `HealthSummary`, `HealthcheckResult`, `ValidateHealthStatus`.
- **Dependencies:** `fmt`, `strings`, `time`, local `errInvalidParameter`.
- **Integration role:** Used in inspect/summary state and healthcheck reporting.
- **Risks:** Validation returns value-type `errInvalidParameter` (not pointer), which can affect exact type checks.
- **Study notes:** `NoHealthcheck` is valid only in summary contexts where no probe exists.

### FILE: `sources/virtualization-containers/moby/api/types/container/health_test.go`
- **Purpose:** Verifies accepted/rejected health states and exact error message.
- **Important symbols/config:** Table-driven tests over all constants + invalid string.
- **Dependencies:** `gotest.tools/v3/assert`.
- **Integration role:** Locks validation semantics and message text.
- **Risks:** Exact-string assertion makes refactors to wording a breaking test change.
- **Study notes:** Good reference for consumer-facing validation error format.

### FILE: `sources/virtualization-containers/moby/api/types/container/hostconfig.go`
- **Purpose:** Defines non-portable host/runtime config and many namespace/resource mode helpers.
- **Important symbols/config:** Mode types (`CgroupnsMode`, `Isolation`, `IpcMode`, `NetworkMode`, `UsernsMode`, `CgroupSpec`, `UTSMode`, `PidMode`), restart policy + validation, `Resources`, `HostConfig`, helper parsers `containerID`/`validContainer`.
- **Dependencies:** `errors`, `fmt`, `net/netip`, `strings`, `go-units`, `blkiodev`, `mount`, `network`.
- **Integration role:** Core engine-side host-specific contract for create/update/inspect APIs.
- **Risks:** Validation asymmetries are intentional for backward compatibility (e.g., empty restart policy accepted, some `container:` forms allowed/denied by mode); platform-specific behavior delegated to `*_unix.go`/`*_windows.go`.
- **Study notes:** Critical file for API compatibility; many helper methods encode policy decisions clients implicitly rely on.

### FILE: `sources/virtualization-containers/moby/api/types/container/hostconfig_test.go`
- **Purpose:** Validates restart-policy logic and invalid-parameter typing.
- **Important symbols/config:** Exhaustive cases for each policy and retry-count combinations; custom `isInvalidParameter`.
- **Dependencies:** `gotest.tools` assert/cmp.
- **Integration role:** Prevents regressions in policy validation and compatibility exceptions.
- **Risks:** Backward-compat allowances (empty name with any retry count) are counterintuitive but enforced.
- **Study notes:** Type-checking strategy avoids bringing `containerd/errdefs` into API types package.

### FILE: `sources/virtualization-containers/moby/api/types/container/hostconfig_unix.go`
- **Purpose:** Unix-specific implementations for isolation/network mode helpers.
- **Important symbols/config:** `Isolation.IsValid` only allows default; network predicates for bridge/host/user-defined; `NetworkName()` mapping.
- **Dependencies:** `network` constants.
- **Integration role:** OS build-tag specialization for shared `HostConfig` methods.
- **Risks:** Logic differs from Windows; cross-platform clients must not assume identical mode semantics.
- **Study notes:** `IsUserDefined` excludes default/bridge/host/none/container.

### FILE: `sources/virtualization-containers/moby/api/types/container/hostconfig_unix_test.go`
- **Purpose:** Unix behavior matrix tests for mode helpers and restart-policy convenience methods.
- **Important symbols/config:** Table-driven validation for `CgroupnsMode`, `CgroupSpec`, `NetworkMode`, `IpcMode`, `UTSMode`, `UsernsMode`, `PidMode`, `RestartPolicy`.
- **Dependencies:** `gotest.tools`.
- **Integration role:** Documents nuanced semantics (especially `container:` parsing and validity).
- **Risks:** Several TODOs note currently tolerated edge cases (e.g., colons in network names).
- **Study notes:** Best executable spec for helper-method behavior.

### FILE: `sources/virtualization-containers/moby/api/types/container/hostconfig_windows.go`
- **Purpose:** Windows-specific implementations for isolation/network mode helpers.
- **Important symbols/config:** `Isolation.IsValid` allows `default|hyperv|process`; bridge maps to `nat`; host mode always unsupported.
- **Dependencies:** `network` constants.
- **Integration role:** Build-tag alternative to Unix logic for OS-correct behavior.
- **Risks:** `IsHost()` hardcoded false can surprise generic tooling if not OS-aware.
- **Study notes:** `NetworkName()` still has host branch for theoretical completeness.

### FILE: `sources/virtualization-containers/moby/api/types/container/network_settings.go`
- **Purpose:** Container network settings models (full + summary).
- **Important symbols/config:** `NetworkSettings` with sandbox identifiers, `Ports`, and endpoint map; `NetworkSettingsSummary`.
- **Dependencies:** `network` package (`PortMap`, `EndpointSettings`).
- **Integration role:** Embedded in inspect and list APIs.
- **Risks:** Nil/empty `Networks` map differences may affect client assumptions.
- **Study notes:** Summary keeps only network endpoint map for lighter list responses.

### FILE: `sources/virtualization-containers/moby/api/types/container/port_summary.go`
- **Purpose:** Generated model for published/exposed port summary.
- **Important symbols/config:** `IP netip.Addr`, `PrivatePort`, optional `PublicPort`, `Type` enum docs (`tcp|udp|sctp`).
- **Dependencies:** `net/netip`.
- **Integration role:** Used in container summary list responses.
- **Risks:** `Type` is plain string (not typed enum), so invalid values are possible unless upstream validated.
- **Study notes:** `netip.Addr` is zero-value-sensitive in JSON with `omitempty`.

### FILE: `sources/virtualization-containers/moby/api/types/container/state.go`
- **Purpose:** Container lifecycle state enum and validator.
- **Important symbols/config:** `ContainerState` constants (`created/running/paused/restarting/removing/exited/dead`), `ValidateContainerState`.
- **Dependencies:** `fmt`, `strings`, local `errInvalidParameter`.
- **Integration role:** Shared state value contract across summary/inspect/wait logic.
- **Risks:** Unknown state strings reject hard; forward compatibility depends on caller behavior.
- **Study notes:** Error lists all valid states, useful for UX and API clients.

### FILE: `sources/virtualization-containers/moby/api/types/container/state_test.go`
- **Purpose:** Validates accepted state constants and invalid-state error text.
- **Important symbols/config:** Table-driven assertions using exact expected message.
- **Dependencies:** `gotest.tools/v3/assert`.
- **Integration role:** Freezes validation behavior and textual output.
- **Risks:** Message coupling can fail on wording-only changes.
- **Study notes:** Mirrors pattern used in health validator tests.

### FILE: `sources/virtualization-containers/moby/api/types/container/stats.go`
- **Purpose:** Comprehensive container stats schema across Linux/Windows.
- **Important symbols/config:** CPU/memory/blkio/network/pids/storage structs and top-level `StatsResponse` with `Pre*` fields for delta calculations.
- **Dependencies:** `time`.
- **Integration role:** Contract for streaming/snapshot stats APIs used by dashboards/CLI/SDKs.
- **Risks:** Many fields are platform-conditional or omitted; consumers must branch on `OSType` and handle zero/absent values carefully.
- **Study notes:** Comments encode critical semantics (units differ by OS; cgroup v2 partial blkio population).

### FILE: `sources/virtualization-containers/moby/api/types/container/top_response.go`
- **Purpose:** Generated response model for container process listing (`top`).
- **Important symbols/config:** `Titles []string` and row-wise `Processes [][]string`.
- **Dependencies:** None.
- **Integration role:** API response for container process inspection.
- **Risks:** Positional schema (`[][]string`) is brittle; consumer must align with `Titles` order.
- **Study notes:** Flexible but weakly typed by design to mirror `ps` output variability.

### FILE: `sources/virtualization-containers/moby/api/types/container/update_response.go`
- **Purpose:** Generated response for container update operation.
- **Important symbols/config:** `Warnings []string`.
- **Dependencies:** None.
- **Integration role:** Communicates non-fatal caveats from update endpoint.
- **Risks:** Warning-only contract means success can still imply degraded/adjusted behavior.
- **Study notes:** Treat warnings as actionable signals in clients/automation.

### FILE: `sources/virtualization-containers/moby/api/types/container/wait_exit_error.go`
- **Purpose:** Generated nested error payload for wait response.
- **Important symbols/config:** `Message string`.
- **Dependencies:** None.
- **Integration role:** Embedded in `WaitResponse.Error`.
- **Risks:** Optional message may be empty even when error object exists; client should nil-check and content-check.
- **Study notes:** Minimal schema; rich error typing is not represented here.

### FILE: `sources/virtualization-containers/moby/api/types/container/wait_response.go`
- **Purpose:** Generated wait operation success response.
- **Important symbols/config:** Required `StatusCode int64`; optional `Error *WaitExitError`.
- **Dependencies:** Local `WaitExitError`.
- **Integration role:** Returned by container wait endpoint to report exit and possible waiting error details.
- **Risks:** Ambiguity if both status and error are present; consumers need endpoint-specific semantics.
- **Study notes:** Exit code is always primary signal; error is supplemental.

### FILE: `sources/virtualization-containers/moby/api/types/container/waitcondition.go`
- **Purpose:** Defines accepted wait-condition strings for container wait behavior.
- **Important symbols/config:** `WaitConditionNotRunning`, `WaitConditionNextExit`, `WaitConditionRemoved`.
- **Dependencies:** None.
- **Integration role:** Input control for wait API blocking semantics.
- **Risks:** No local validator; invalid strings may only fail deeper in request handling.
- **Study notes:** `next-exit` differs from `not-running` when container is already stopped; important for orchestration logic.

