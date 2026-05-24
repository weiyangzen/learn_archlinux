# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/security.go

Source group: `group-034329-ebb09412b641`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/security.go`

- **Purpose**: Windows-only runtime detection helpers for service context:
  - `IsAnInteractiveSession()` (deprecated) checks token group membership.
  - `IsWindowsService()` infers service execution from parent process metadata.
- **Important symbols/configuration**:
  - `allocSid(subAuth0)` wraps `AllocateAndInitializeSid` for NT authority SIDs.
  - Uses `SECURITY_INTERACTIVE_RID` and `SECURITY_SERVICE_RID` in token-group scan.
  - `IsWindowsService()` uses `NtQueryInformationProcess(ProcessBasicInformation)` and `NtQuerySystemInformation(SystemProcessInformation)`; requires parent `SessionID == 0` and image name equals `services.exe` (case-insensitive).
  - Build tag: `//go:build windows`.
- **Dependencies**:
  - `golang.org/x/sys/windows` (SID APIs, token APIs, NT query APIs, process info structs/constants).
  - `unsafe` for raw buffer/struct traversal.
  - `strings.EqualFold` for process-name comparison.
- **Integration role**:
  - Provides environment detection used by higher-level service startup logic to distinguish service-hosted vs interactive execution paths.
- **Risks / edge cases**:
  - Native NT query APIs and `unsafe` pointer walking are brittle if structure expectations drift.
  - Parent-process heuristic can fail in unusual launch topologies (wrappers, nonstandard service hosts).
  - Buffer growth loop depends on `STATUS_INFO_LENGTH_MISMATCH` semantics.
- **Study notes**:
  - Compare old token-group method vs newer parent-process heuristic and why deprecation happened.
  - Trace memory ownership patterns (`FreeSid`, no leak in query loop allocations).
  - Verify behavior under containerized/virtualized Windows service environments.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/service.go`

- **Purpose**: Core Windows Service Control Manager (SCM) bridge for running a Go `Handler` as a Windows service.
- **Important symbols/configuration**:
  - Public enums/types: `State`, `Cmd`, `Accepted`, `ActivityStatus`, `Status`, `StartReason`, `ChangeRequest`, `Handler`.
  - `Run(name, handler)` registers callbacks and starts `StartServiceCtrlDispatcher`.
  - `serviceMain` is SCM entrypoint: registers control handler, starts user `Handler.Execute`, multiplexes control events/status updates/exit.
  - `updateStatus` maps `Status` + `exitCode` to Win32 `SERVICE_STATUS`.
  - `StatusHandle()` exposes raw service status handle during execution.
  - `DynamicStartReason()` queries `SERVICE_DYNAMIC_INFORMATION_LEVEL_START_REASON`, frees returned memory with `LocalFree`.
  - Global singleton `theService` enforces one-service-per-process.
- **Dependencies**:
  - Heavy use of `golang.org/x/sys/windows` for SCM registration, callbacks, status updates, dynamic info query, constants.
  - `unsafe` for callback arg conversion and dynamic info pointer handling.
  - `sync.Once` for one-time callback thunk initialization.
- **Integration role**:
  - This is the central adapter between SCM control flow and service business logic implemented via `Handler.Execute`.
  - Upstream callers implement `Handler`, consume `ChangeRequest`, and emit `Status`.
- **Risks / edge cases**:
  - Global mutable `theService` is process-wide and not multi-service safe.
  - `ctlHandler` currently hardcodes `context: 123456` (test hook for issue #25660), which may diverge from actual event context expectations.
  - Channel choreography in `serviceMain` is sensitive to deadlocks if handler misbehaves (e.g., not consuming requests or not emitting coherent statuses).
  - Error translation to SCM exit codes is best-effort; incorrect `Status` progression/checkpoints can trigger SCM timeout behavior.
- **Study notes**:
  - Follow full lifecycle: `Run` -> `StartServiceCtrlDispatcher` -> `serviceMain` -> `Handler.Execute` -> `SetServiceStatus`.
  - Review which `Accepted` bits are safe to advertise at each `State`.
  - Examine how exit code semantics (`service-specific` vs Win32) surface in SCM/event logs.

