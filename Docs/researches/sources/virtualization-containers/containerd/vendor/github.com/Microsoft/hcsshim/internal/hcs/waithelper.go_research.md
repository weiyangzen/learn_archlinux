# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/waithelper.go

Source group: `group-028660-20cd7a981b7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/callback.go`

- **Purpose**
  - Central callback plumbing for HCS async notifications (system/process lifecycle events), with channel fan-out to waiters.
- **Important symbols/config**
  - `hcsNotification` enum + `String()` mapping for system/process/common events.
  - Global callback registry: `nextCallback`, `callbackMap`, `callbackMapLock`.
  - `notificationWatcherCallback = syscall.NewCallback(notificationWatcher)` bridges Go function to Windows callback ABI.
  - `notificationWatcherContext` stores `channels`, callback handle, `systemID`, `processID`.
  - `newSystemChannels()` and `newProcessChannels()` define which notifications are expected for each object type.
- **Dependencies**
  - `vmcompute` callback handle type, `interop.Win32FromHresult` error conversion, `logrus` + internal `logfields`.
- **Integration role**
  - Used by `System.registerCallback`/`Process.registerCallback`; `waithelper.go` waits on these channels.
  - Converts negative HRESULT status into Go errors and routes to per-notification channel.
- **Risks**
  - Callback map is global state; correctness depends on strict register/unregister lifecycle.
  - Sends into buffered size-1 channels; repeated same notification before receive could block callback path.
  - Unknown callback number is silently ignored in callback handler.
- **Study notes**
  - Understand channel topology first; then trace `waitForNotification` to see how async ops complete.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/doc.go`

- **Purpose**
  - Package marker only (`package hcs`), no doc text.
- **Integration role**
  - No runtime role; just package-level file.
- **Study notes**
  - Ignore for behavior analysis.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/errors.go`

- **Purpose**
  - Canonical HCS error constants, structured error wrappers, and classifier helpers (`IsNotExist`, `IsTimeout`, etc.).
- **Important symbols/config**
  - Windows/HCS error constants: e.g. `ErrComputeSystemDoesNotExist`, `ErrVmcomputeOperationPending`, `ErrProcessAlreadyStopped`.
  - Wrapper types:
    - `HcsError` (`Op`, wrapped `Err`, parsed `Events`), implements `net.Error`.
    - `SystemError`, `ProcessError` add object identity context.
  - JSON parsing path: `processHcsResult` -> `hcsResult.ErrorEvents`.
  - Utility predicates: `IsAny`, `IsNotSupported`, `IsAlreadyStopped`, etc.
- **Dependencies**
  - `encoding/json`, `errors`, `net`, `syscall`, internal `log`.
- **Integration role**
  - Used across all HCS operations to normalize raw vmcompute errors and annotate with operation/object context.
  - Error classifiers drive control flow (retry/ignore/fallback behavior) in `system.go` and `process.go`.
- **Risks**
  - `ErrNotSupported` name comment duplication/mismatch (`ErrPlatformNotSupported` also exists) can confuse consumers.
  - `IsAlreadyStopped` and `IsNotExist` both treat `ErrElementNotFound` as true (intentional ambiguity noted).
- **Study notes**
  - Treat this file as policy layer for interpreting HCS semantics; many call-site decisions rely on these predicates.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/process.go`

- **Purpose**
  - Implements process lifecycle/control inside a compute system: signal/kill/wait/stdio/close/callback registration.
- **Important symbols/config**
  - `Process` struct: handle locking, stdio caching/ownership, callback id, wait state (`waitBlock`, `exitCode`, `waitError`), `killSignalDelivered`.
  - `Kill` strategy: open a fresh system handle and process handle to avoid HCS signal serialization behind other signals.
  - `waitBackground` listens for `hcsNotificationProcessExited`, then fetches process properties for exit code.
  - Stdio APIs:
    - `StdioLegacy()` obtains/open raw handles (caller owns close).
    - `Stdio()` returns cached stream refs.
    - `CloseStdin/CloseStdout/CloseStderr` explicit stream-side cleanup.
  - `Close()` unregisters callback, closes vmcompute handle, unblocks waiters with `ErrAlreadyClosed`.
- **Dependencies**
  - `vmcompute`, schema2 types, `guestrequest`, tracing (`oc`, `opencensus`), internal logging.
- **Integration role**
  - Returned by `System.CreateProcess`/`OpenProcess`; satisfies `cow.Process`.
  - Cooperates with shared callback/wait helper infrastructure for async completion.
- **Risks**
  - Concurrent lifecycle calls are lock-sensitive; safety relies on `handleLock` and `closedWaitOnce`.
  - Forced wait unblock workaround in `processSignalResult` (1s delayed close) indicates potential HCS deadlock edge.
  - `Kill` may escalate to terminating full container if alternate handle open fails.
- **Study notes**
  - Trace `CreateProcess -> registerCallback -> go waitBackground` to understand steady-state lifecycle.
  - Distinguish “signal delivered” vs actual process exit (`Kill` is non-blocking).

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/service.go`

- **Purpose**
  - Service-level HCS operations (not tied to a single container/system).
- **Important symbols/config**
  - `GetServiceProperties(ctx, PropertyQuery)` marshals query, calls `HcsGetServiceProperties`, unmarshals `ServiceProperties`.
  - `ModifyServiceSettings(ctx, ModificationRequest)` marshals request, calls `HcsModifyServiceSettings`.
- **Dependencies**
  - schema2 (`PropertyQuery`, `ServiceProperties`, `ModificationRequest`), `vmcompute`, shared `processHcsResult`.
- **Integration role**
  - Thin adapter from typed Go structures to vmcompute JSON API with consistent `HcsError` wrapping.
- **Risks**
  - Returns `ErrUnexpectedValue` when JSON payload empty; callers must handle this explicitly.
- **Study notes**
  - Straightforward serialization wrapper; main value is consistent error/event handling.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/system.go`

- **Purpose**
  - Core compute system (container/utility VM) lifecycle and operations: create/open/start/pause/resume/save/modify/query/process-management/close.
- **Important symbols/config**
  - `System` struct: vmcompute handle, callback id, wait state, cached metadata (`os`, `typ`, `owner`), start/stop timestamps.
  - Async lifecycle ops use callback completion with timeouts via `processAsyncHcsResult` and notification types.
  - `CreateComputeSystem`/`OpenComputeSystem`: register callback, start background wait goroutine, cache properties.
  - `Properties` (schema1) vs `PropertiesV2` (schema2); V2 supports in-proc optimization path for container stats.
  - In-proc stats path:
    - `queryInProc` + `statisticsInProc` use `jobobject` on silo name for faster private working set collection.
    - Falls back to HCS for failed/unsupported property types.
  - Process APIs: `CreateProcess`, `OpenProcess` build `Process` objects and wire callbacks/waits.
- **Dependencies**
  - `vmcompute`, schema1/schema2, `jobobject`, timeout constants, tracing/logging, `cow` interfaces.
- **Integration role**
  - Main orchestration layer for HCS-backed container runtime behavior.
  - Bridge between containerd/hcsshim higher-level calls and low-level vmcompute API.
- **Risks**
  - Correctness depends on callback registration/unregistration order and handle state transitions.
  - In-proc property query requires ability to open job object (privilege/environment dependent); fallback path is critical.
  - `CloseCtx` context cancellation can interrupt cleanup and leave partial teardown.
- **Study notes**
  - First read lifecycle path (`Create/Open -> Start -> Wait/Close`), then property/query optimization branch.
  - Pay attention to which errors are tolerated in `Shutdown`/`Terminate` (idempotent behavior design).

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/utils.go`

- **Purpose**
  - Small utilities for handle-to-file conversion and NTFS VHD creation/formatting.
- **Important symbols/config**
  - `makeOpenFiles([]syscall.Handle)` wraps handles with `winio.NewOpenFile`; ensures cleanup on partial failure.
  - `CreateNTFSVHD(ctx, path, sizeGB)`:
    - create VHDX (`diskutil.CreateVhdx`)
    - open virtual disk
    - format writable layer via `computestorage.FormatWritableLayerVhd`.
- **Dependencies**
  - `go-winio`, `go-winio/vhd`, `computestorage`, `x/sys/windows`, `pkg/errors`.
- **Integration role**
  - Used by process/system code when exposing stdio handles and by storage setup paths needing prepared writable VHDs.
- **Risks**
  - Handle/resource management is manual; leaks avoided only if all error paths stay correct.
- **Study notes**
  - `makeOpenFiles` is a reusable pattern for safe batch handle wrapping in Windows code.

---

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/hcs/waithelper.go`

- **Purpose**
  - Shared async-operation wait logic for HCS operations that may return `OperationPending`.
- **Important symbols/config**
  - `processAsyncHcsResult`: if pending, block on callback notification; else return parsed events + original error.
  - `waitForNotification`:
    - validates callback exists
    - selects on expected channel, `SystemExited`, `ServiceDisconnect`, optional timer.
    - maps outcomes to `ErrHandleClose`, `ErrUnexpectedContainerExit`, `ErrUnexpectedProcessAbort`, `ErrTimeout`.
- **Dependencies**
  - callback globals from `callback.go`, internal logging.
- **Integration role**
  - Central completion path used by system/process async ops (create/start/pause/resume/save/waits).
- **Risks**
  - Assumes expected notification channel is present in context map; missing channel becomes `ErrInvalidNotificationType`.
  - Mixed select behavior when expected notification is also `SystemExited` is handled explicitly but subtle.
- **Study notes**
  - This file encodes async semantics policy; read together with `callback.go` to understand all wait outcomes.

