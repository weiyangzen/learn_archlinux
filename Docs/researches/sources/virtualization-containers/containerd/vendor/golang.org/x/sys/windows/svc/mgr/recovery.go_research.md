# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/svc/mgr/recovery.go

Source group: `group-029174-004eb26076aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/svc/mgr/config.go`

- **Purpose:** Defines service configuration model (`Config`) and implements read/update flows for Windows SCM config fields.
- **Important symbols/config:** `Config`, `Service.Config()`, `Service.UpdateConfig()`, `queryServiceConfig2`, constants for start type and error severity.
- **Dependencies:** `golang.org/x/sys/windows` SCM APIs (`QueryServiceConfig`, `QueryServiceConfig2`, `ChangeServiceConfig`, `ChangeServiceConfig2`), `syscall`, `unsafe`, helpers from `mgr.go` (`toPtr`, `toStringBlock`).
- **Integration role:** Core bridge from Go structs to native SCM config blobs; used by service creation and mutation paths.
- **Risks:** Multiple unsafe pointer casts and manual buffer sizing; repeated `err.(syscall.Errno)` assertions assume errno-typed errors; `UpdateConfig` is multi-step and not atomic (partial updates possible if later step fails); password is write-only (not retrievable, noted in TODO).
- **Study notes:** `toStringSlice` parses double-NUL-terminated dependency blocks; delayed auto-start and SID type are handled through `ChangeServiceConfig2` side channels, not base `ChangeServiceConfig`.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/svc/mgr/mgr.go`

- **Purpose:** Manages SCM connection lifecycle and service-level operations at manager scope (connect, create/open/list services, lock status).
- **Important symbols/config:** `Mgr`, `Connect/ConnectRemote/Disconnect`, `LockStatus()`, `CreateService`, `OpenService`, `ListServices`, `toPtr`, `toStringBlock`.
- **Dependencies:** `windows.OpenSCManager`, `CreateService`, `OpenService`, `EnumServicesStatusEx`, `QueryServiceLockStatus`; string encoding via `syscall` + `utf16`.
- **Integration role:** Entry point for obtaining SCM handle and provisioning services before per-service control in `service.go`.
- **Risks:** Uses high privileges (`SC_MANAGER_ALL_ACCESS`, `SERVICE_ALL_ACCESS`); `toStringBlock` filters empty dependency entries silently; list behavior intentionally omits services without query rights.
- **Study notes:** `CreateService` safely quotes exe/args via `syscall.EscapeArg`; post-create options (SID type, description, delayed start) are applied incrementally with cleanup on failure.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/svc/mgr/recovery.go`

- **Purpose:** Exposes Windows service failure-recovery policy controls (actions, reset period, reboot message, recovery command, non-crash flag).
- **Important symbols/config:** `RecoveryAction`, constants (`NoAction`, `ComputerReboot`, `ServiceRestart`, `RunCommand`), `SetRecoveryActions`, `RecoveryActions`, `ResetPeriod`, `SetRecoveryActionsOnNonCrashFailures`.
- **Dependencies:** `windows.SERVICE_FAILURE_ACTIONS`, `SERVICE_FAILURE_ACTIONS_FLAG`, `ChangeServiceConfig2`, `queryServiceConfig2`, `time`, `unsafe`.
- **Integration role:** Extends base service config with failure-handling semantics used for resilient long-running services.
- **Risks:** `SetRecoveryActions` checks only `nil`; empty-but-non-nil slice causes `&actions[0]` panic; duration conversion truncates to milliseconds and may overflow `uint32` for very large delays.
- **Study notes:** `RecoveryActions()` returns parsed action list only; reset period and messages are retrieved via separate helpers despite sharing the same native config record.

## FILE: `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/windows/svc/mgr/service.go`

- **Purpose:** Implements per-service control plane (delete/close/start/control/query/list dependents).
- **Important symbols/config:** `Service`, `Start`, `Control`, `Query`, `ListDependentServices`.
- **Dependencies:** `windows` service APIs (`StartService`, `ControlService`, `QueryServiceStatusEx`, `EnumDependentServices`), status types from `golang.org/x/sys/windows/svc`.
- **Integration role:** Runtime operations after manager-level open/create; likely used by higher-level orchestration to start/stop and inspect Windows services.
- **Risks:** `Control` intentionally returns status with certain control errors (callers must inspect both status and error); dependent-service enumeration relies on manual buffer arithmetic.
- **Study notes:** `Query` exposes richer process/exit-code fields than `Control`; dependent listing correctly ignores trailing capacity beyond returned count.

