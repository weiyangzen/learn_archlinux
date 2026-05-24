# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/waithelper.go

Source group: `group-032907-727e0ab8079e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/callback.go`
- **Purpose**: Central callback/notification dispatch for HCS compute-system and process events (Windows-only).
- **Important symbols/config**:
  - `hcsNotification` enum + `String()` for typed event names.
  - Global callback registry: `nextCallback`, `callbackMap`, `callbackMapLock`.
  - `notificationWatcherCallback = syscall.NewCallback(notificationWatcher)` bridges Go callback to Win32 API.
  - `notificationWatcherContext` stores per-registration channels, callback handle, system/process IDs.
  - `newSystemChannels()` / `newProcessChannels()` define supported waitable notifications.
- **Dependencies**: `syscall`, `sync`, `vmcompute` callback handle types, `interop.Win32FromHresult`, `logrus`.
- **Integration role**: Shared infrastructure used by `System`/`Process` register/unregister logic and `waitForNotification`.
- **Risks**:
  - Callback path writes into buffered channels of size 1; if an expected event arrives twice before consumption, callback goroutine can block.
  - Global mutable map requires strict lifecycle hygiene to avoid leaks/stale entries.
- **Study notes**: Notification status HRESULT is converted to Go error early; downstream waiters receive only `error` per notification type.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/doc.go`
- **Purpose**: Package marker only (`package hcs`), no docs/content.
- **Important symbols/config**: None.
- **Dependencies**: None.
- **Integration role**: Placeholder file for package-level docs/build organization.
- **Risks**: No package-level documentation in this file.
- **Study notes**: Behavior is entirely defined elsewhere.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/errors.go`
- **Purpose**: Defines canonical HCS error values, typed wrappers, event parsing, and helper predicates.
- **Important symbols/config**:
  - Error constants (Win32/HCS HRESULT-style `syscall.Errno`) and package sentinel errors (`ErrTimeout`, `ErrAlreadyClosed`, etc.).
  - `ErrorEvent` + `hcsResult` decode structured error events from HCS JSON result payloads.
  - `HcsError`, `SystemError`, `ProcessError` wrap op metadata and event details; implement `net.Error`.
  - Classifiers: `IsNotExist`, `IsAlreadyStopped`, `IsNotSupported`, `IsTimeout`, `IsAny`, etc.
- **Dependencies**: `encoding/json`, `errors`, `net`, `syscall`, internal logger.
- **Integration role**: Shared error normalization layer used by service/system/process operations.
- **Risks**:
  - `ErrNotSupported` name appears in comment twice with differing intent (`ErrPlatformNotSupported` also exists), which can confuse callers.
  - Some classifiers intentionally overlap (`ErrElementNotFound` maps to both “not exist” and “already stopped”).
- **Study notes**: `IsTimeout` explicitly guards against wrapper types that always satisfy `net.Error`, avoiding false positives.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/process.go`
- **Purpose**: Implements HCS process lifecycle, signaling, stdio management, wait/exit handling, and callback registration.
- **Important symbols/config**:
  - `Process` struct: handle locks, stdio cache, callback number, wait synchronization (`waitBlock`, `closedWaitOnce`), kill de-dup flag.
  - `Signal` and `Kill` semantics; `Kill` may open a fresh system handle to avoid signal serialization delays.
  - `waitBackground()` waits on `hcsNotificationProcessExited`, then queries process properties for exit code.
  - Stdio APIs: `StdioLegacy`, `Stdio`, `CloseStdin/Stdout/Stderr`, plus cleanup in `Close()`.
- **Dependencies**: `vmcompute` process APIs, schema2 + guestrequest modify payloads, `oc/trace` telemetry, `makeOpenFiles`.
- **Integration role**: Concrete `cow.Process` implementation returned by `System.CreateProcess/OpenProcess`.
- **Risks**:
  - Concurrent lifecycle operations are lock-sensitive; misuse can race with `Close`.
  - Force-unblock workaround in `processSignalResult` sets synthetic `exitCode=-1` after 1s on some invalid-state paths.
  - `Kill` fallback may terminate whole container if opening a fresh handle fails.
- **Study notes**: Design prioritizes not hanging waiters, even at cost of best-effort/heuristic recovery in edge states.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/service.go`
- **Purpose**: Thin wrappers for host compute service property query and service settings modification.
- **Important symbols/config**:
  - `GetServiceProperties(ctx, hcsschema.PropertyQuery)` -> `*hcsschema.ServiceProperties`.
  - `ModifyServiceSettings(ctx, hcsschema.ModificationRequest)`.
  - Both parse `resultJSON` via `processHcsResult` and wrap errors as `HcsError`.
- **Dependencies**: `vmcompute` service APIs, schema2 JSON contracts.
- **Integration role**: Package-level helpers for service-wide operations (not tied to a single container/process instance).
- **Risks**:
  - Empty `propertiesJSON` treated as `ErrUnexpectedValue`; callers must handle this as protocol anomaly.
- **Study notes**: Error events from HCS are preserved, improving diagnostics over raw syscall errors.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/system.go`
- **Purpose**: Core compute-system lifecycle and property/query/process-host implementation.
- **Important symbols/config**:
  - `System` struct: handle, ID, callback number, wait state, cached `os/typ/owner`, start time.
  - Lifecycle methods: `CreateComputeSystem`, `OpenComputeSystem`, `Start`, `Pause`, `Resume`, `Save`, `Shutdown`, `Terminate`, `Close`.
  - Async op handling via callbacks + `processAsyncHcsResult` and timeouts (`timeout.System*`).
  - `Properties` (schema1) and `PropertiesV2` with in-proc optimization path for container statistics (`queryInProc`, `statisticsInProc`) using `jobobject`.
  - Process hosting: `CreateProcess`, `OpenProcess`.
- **Dependencies**: `vmcompute`, schema1/schema2, `jobobject`, logging, tracing, timeout config, `cow` interfaces.
- **Integration role**: Main `cow.Container`/`cow.ProcessHost` bridge to HCS; owns callback lifecycle for system events.
- **Risks**:
  - Callback registration/unregistration correctness is critical; leaks can break waits.
  - In-proc stats path requires opening job/silo and may fail by privilege/environment, triggering fallback.
  - `CloseCtx` context cancellation can prevent full cleanup.
- **Study notes**: Strong dual-path design: optimized in-proc stats when possible, safe fallback to HCS query when not.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/utils.go`
- **Purpose**: Utility helpers for handle-to-file conversion and creating NTFS-formatted VHDX.
- **Important symbols/config**:
  - `makeOpenFiles([]syscall.Handle)` opens all handles with rollback-on-error semantics.
  - `CreateNTFSVHD(ctx, vhdPath, sizeGB)` creates/open VHDX and formats writable layer via `computestorage`.
- **Dependencies**: `go-winio`, `go-winio/vhd`, `computestorage`, `x/sys/windows`, `pkg/errors`.
- **Integration role**: Shared support used by process stdio setup and storage provisioning paths.
- **Risks**:
  - Handle/resource cleanup correctness is manual and easy to regress.
  - VHD ops are host/privilege dependent and can fail at multiple stages.
- **Study notes**: `makeOpenFiles` is defensive: closes both raw handles and partially opened files on failure.

## `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/hcs/waithelper.go`
- **Purpose**: Wait orchestration for async HCS operations and notification-based completion/error mapping.
- **Important symbols/config**:
  - `processAsyncHcsResult`: if `IsPending(err)`, block on expected notification; else return immediate result/events.
  - `waitForNotification`: validates callback presence, selects on expected event, system-exit, service-disconnect, optional timeout.
  - Special mappings: unexpected system exit -> `ErrUnexpectedContainerExit`; service disconnect -> `ErrUnexpectedProcessAbort`; timeout -> `ErrTimeout`.
- **Dependencies**: callback globals from `callback.go`, `time`, internal logger.
- **Integration role**: Common async completion primitive used heavily by `System` and `Process` operations.
- **Risks**:
  - Correctness depends on channel availability in `notificationChannels`; unknown notification types fail fast.
  - Channel closure during unregister maps to `ErrHandleClose`, which callers must treat as lifecycle race/closure.
- **Study notes**: This file encodes the package’s core async contract: pending HRESULT + callback-driven completion.

