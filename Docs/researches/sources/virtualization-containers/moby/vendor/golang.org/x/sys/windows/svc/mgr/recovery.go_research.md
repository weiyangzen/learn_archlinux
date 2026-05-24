# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/mgr/recovery.go

Source group: `group-034332-df03d3876f37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/mgr/config.go`

**Purpose**
- Defines service configuration model (`Config`) and implements read/update flows for Windows service config fields via SCM APIs.

**Important symbols / configuration**
- Constants map Windows service start/error enums: `StartManual`, `StartAutomatic`, `StartDisabled`, `Error*`.
- `Config` includes core SCM fields plus extended settings: `Description`, `SidType`, `DelayedAutoStart`.
- `Service.Config()`:
  - Uses `windows.QueryServiceConfig` for base fields.
  - Uses `queryServiceConfig2` for description, delayed auto-start, SID type.
- `Service.UpdateConfig()`:
  - Calls `windows.ChangeServiceConfig` for base fields.
  - Then `ChangeServiceConfig2` helpers: `updateSidType`, `updateStartUp`, `updateDescription`.
- `toStringSlice` parses double-null-terminated dependency blocks.

**Dependencies**
- `golang.org/x/sys/windows` Win32 wrappers.
- `syscall` for buffer error checks (`ERROR_INSUFFICIENT_BUFFER`).
- `unsafe` for struct casting and pointer arithmetic.
- Internal helpers from `mgr.go`: `toPtr`, `toStringBlock`.

**Integration role**
- Central read/write layer for service metadata used by creation/opened service handles.
- `queryServiceConfig2` is reused in recovery-related code (`recovery.go`).

**Risks**
- Heavy `unsafe` + buffer reinterpretation; correctness depends on Win32 struct layouts.
- `err.(syscall.Errno)` type assertion can panic if error type differs.
- Password round-trip is incomplete (explicit TODO): query does not return password.
- Multi-step updates are not transactional; partial state changes are possible if a later call fails.

**Study notes**
- Understand Win32 split between `ChangeServiceConfig` (base) and `ChangeServiceConfig2` (extended options).
- Verify expectations around empty strings mapping to `nil` pointers.
- Check caller behavior for partial update failure handling/retries.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/mgr/mgr.go`

**Purpose**
- Implements SCM manager connection and service lifecycle entry points: connect, create, open, list, and lock-status query.

**Important symbols / configuration**
- `Mgr{Handle windows.Handle}` wraps SCM handle.
- `Connect`/`ConnectRemote` use `OpenSCManager(..., SC_MANAGER_ALL_ACCESS)`.
- `LockStatus()` wraps `QueryServiceLockStatus` with dynamic buffer growth.
- `CreateService(...)`:
  - Applies defaults: `StartType=StartManual`, `ServiceType=SERVICE_WIN32_OWN_PROCESS`.
  - Escapes executable and args with `syscall.EscapeArg`.
  - Calls `windows.CreateService`.
  - Applies optional extended config (`SidType`, `Description`, `DelayedAutoStart`) and rolls back by delete+close on failure.
- `ListServices()` uses `EnumServicesStatusEx` with `ERROR_MORE_DATA` loop.

**Dependencies**
- `windows` SCM/service APIs.
- `syscall` UTF-16 conversion and argument escaping.
- `time` for lock duration conversion.
- `unsafe`, `unicode/utf16` for pointer/slice/string-block handling.
- `Config` and helper functions from same package.

**Integration role**
- Entry layer for consumers (e.g., higher-level service install/manage flows in Moby or vendored dependents).
- Produces `Service` handles consumed by `service.go`, `config.go`, `recovery.go`.

**Risks**
- Uses broad access rights (`*_ALL_ACCESS`), which may fail under restricted privileges.
- Rollback after create is best-effort; failures during cleanup are not surfaced separately.
- UTF-16 block construction (`toStringBlock`) skips empty dependency entries silently.
- Listing services omits inaccessible services by API behavior (documented), which can surprise callers expecting full inventory.

**Study notes**
- Compare remote-host behavior and required privileges in real deployments.
- Review how callers close handles; leaking `Mgr`/`Service` handles can exhaust SCM resources.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/mgr/recovery.go`

**Purpose**
- Manages service failure/recovery policy: actions, reset period, reboot message, recovery command, and non-crash-failure flag.

**Important symbols / configuration**
- Recovery action constants: `NoAction`, `ComputerReboot`, `ServiceRestart`, `RunCommand`.
- `RecoveryAction{Type, Delay}` maps to Win32 `SC_ACTION`.
- `SetRecoveryActions(...)` builds `SERVICE_FAILURE_ACTIONS` and writes via `ChangeServiceConfig2`.
- `RecoveryActions()` reads same config via `queryServiceConfig2`.
- Additional setters/getters:
  - `ResetRecoveryActions`, `ResetPeriod`
  - `SetRebootMessage`/`RebootMessage`
  - `SetRecoveryCommand`/`RecoveryCommand`
  - `SetRecoveryActionsOnNonCrashFailures`/`RecoveryActionsOnNonCrashFailures`

**Dependencies**
- `windows` service failure-action structs/constants.
- `time` for ms/Duration conversion.
- `syscall` UTF-16 ptr conversion for message/command.
- `unsafe` for struct pointer casting.
- `queryServiceConfig2` from `config.go`.

**Integration role**
- Extends base service management with reliability policy controls typically needed for production service daemons.

**Risks**
- `SetRecoveryActions` dereferences `actions[0]` even when `recoveryActions` is empty (non-nil empty slice) -> potential panic.
- `RecoveryActions()` returns `nil, err` when `p.Actions == nil`; `err` is likely `nil`, creating ambiguous semantics.
- Duration conversion truncates to milliseconds and can overflow `uint32` for very large durations.
- Reset semantics rely on specific Win32 behavior; passing placeholder one-element slice in `ResetRecoveryActions` is non-obvious.

**Study notes**
- Validate empty-slice behavior against upstream/current `x/sys` versions.
- Confirm expected API contract for “clear actions” vs “no-op” in callers.
- Check privilege requirements for reboot/message/command settings.

---

## `sources/virtualization-containers/moby/vendor/golang.org/x/sys/windows/svc/mgr/service.go`

**Purpose**
- Provides operations on an individual Windows service handle: delete, close, start, control, status query, dependent service enumeration.

**Important symbols / configuration**
- `Service{Name, Handle}` wrapper.
- `Start(args...)` converts args to UTF-16 ptr array and calls `windows.StartService`.
- `Control(c svc.Cmd)`:
  - Calls `windows.ControlService`.
  - Returns status even for specific expected control errors (`INVALID_SERVICE_CONTROL`, `CANNOT_ACCEPT_CTRL`, `NOT_ACTIVE`).
- `Query()` uses `QueryServiceStatusEx` and returns enriched status fields (`ProcessId`, exit codes).
- `ListDependentServices(status)` handles `ERROR_MORE_DATA` buffer growth and trims to `returnedServiceCount`.

**Dependencies**
- `golang.org/x/sys/windows` low-level calls.
- `golang.org/x/sys/windows/svc` for typed command/status enums.
- `syscall` (`ERROR_MORE_DATA`, UTF-16 conversion).
- `unsafe` for struct size/pointer interop.

**Integration role**
- Runtime control plane for services opened/created via `Mgr`; foundational for start/stop/query flows in higher-level orchestrators.

**Risks**
- Service state from `Control` is point-in-time and may race with async transitions.
- Pointer/slice handling in dependent-service enumeration is sensitive to struct sizing assumptions.
- Caller must explicitly `Close()` handles; no guardrails for lifecycle misuse.

**Study notes**
- Pay attention to accepted-control mask semantics (`svc.Accepted`) before issuing pause/stop/etc.
- For robust orchestration, pair `Control`/`Start` with polling (`Query`) and timeouts rather than assuming immediate state convergence.

