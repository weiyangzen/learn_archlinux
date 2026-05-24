# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/jobobject/jobobject.go

Source group: `group-028666-18ed72839dec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/jobobject/doc.go`
- **Purpose**: Package-level intent statement for a higher-level Windows Job Object wrapper on top of `x/sys/windows`, with missing APIs filled via internal `winapi`.
- **Important symbols/config**: No code symbols; points to Win32 Job Object docs and architecture split (`x/sys/windows` + `internal/winapi`).
- **Dependencies**: Conceptual dependency on Win32 Job Object API.
- **Integration role**: Serves as boundary definition for the rest of the package.
- **Risks**: None in file; it documents a mixed API surface that can drift if `x/sys/windows` coverage changes.
- **Study notes**: Read this first to understand why some calls are in `windows` vs `winapi`.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/jobobject/iocp.go`
- **Purpose**: Global IOCP-based notification pipeline for Job Object events.
- **Important symbols/config**:
  - `ioInitOnce`, `ioCompletionPort`, `jobMap`: singleton IOCP and per-job queue registry.
  - `pollIOCP`: infinite poll loop using `GetQueuedCompletionStatus`.
  - `parseMessage`: currently only semantically handles `JOB_OBJECT_MSG_ACTIVE_PROCESS_ZERO` (`MsgAllProcessesExited`); known-but-unhandled messages map to `MsgUnimplemented`.
  - `attachIOCP`: binds a job to IOCP via `JobObjectAssociateCompletionPortInformation`.
- **Dependencies**:
  - `golang.org/x/sys/windows` for IOCP and job info calls.
  - `internal/winapi` for message constants/structs.
  - `internal/queue` for per-job message buffering.
  - `internal/log`, `logrus` for diagnostics.
- **Integration role**: Shared event backbone used by `Create/Open` (through `setupNotifications`) and `PollNotification`.
- **Risks**:
  - `pollIOCP` ignores `ctx.Done()` and never exits; goroutine lifetime is process-long.
  - Message parser intentionally drops details for most event codes (`MsgUnimplemented`), limiting observability.
  - Handle-keyed global map can be sensitive to handle reuse timing (stale events theoretically misattributed).
- **Study notes**: Notification model is “single global reader + per-job queue”; consumers should be prepared for unimplemented event types.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/jobobject/jobobject.go`
- **Purpose**: Core high-level `JobObject` lifecycle and operations (create/open/close/assign/terminate/query/silo features/IO tracking).
- **Important symbols/config**:
  - `JobObject` fields: `handle`, atomic `silo`, `mq`, `handleLock`.
  - `Options`: `Name`, `Notifications`, `UseNTVariant`, `Silo`, `EnableIOTracking`.
  - Errors: `ErrAlreadyClosed`, `ErrNotRegistered`, `ErrNotSilo`.
  - `Create`/`Open`: support Win32 and NT variants.
  - `setupNotifications`: lazily initializes global IOCP and queue registration.
  - Query methods: `Pids`, `QueryMemoryStats`, `QueryProcessorStats`, `QueryStorageStats`, `QueryPrivateWorkingSet`.
  - Silo ops: `PromoteToSilo`, `ApplyFileBinding`, `isJobSilo`.
- **Dependencies**:
  - `windows` and `internal/winapi` for syscall surface.
  - `internal/queue` and IOCP helpers for notifications.
  - Filesystem (`os`, `filepath`) for silo file binding setup.
- **Integration role**: Main API layer used by higher-level runtime/container code to manage process groups and limits in Windows environments.
- **Risks**:
  - `Assign` opens target process with `PROCESS_ALL_ACCESS` and inheritable handle (`true`), broader than usually necessary.
  - `QueryPrivateWorkingSet` is race-aware, but PID churn still makes values approximate.
  - `Close`/notification path relies on map cleanup ordering; stale IOCP messages can still occur and are only logged.
- **Study notes**:
  - `UseNTVariant` path uses NT object attributes/unicode strings; useful for low-level compatibility scenarios.
  - Silo promotion requires empty job + kill-on-close flag; enforced in code.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/jobobject/limits.go`
- **Purpose**: Resource limit management (memory/CPU/affinity/IO) for `JobObject`.
- **Important symbols/config**:
  - `SetResourceLimits` orchestrates composite limit application.
  - CPU mode enum: `WeightBased`, `RateBased`; bounds (`cpuLimitMin..Max`, `cpuWeightMin..Max`).
  - Memory max guard: `memoryLimitMax`.
  - Helpers around `QueryInformationJobObject`/`SetInformationJobObject`, IO rate APIs.
- **Dependencies**:
  - `internal/winapi` for job structs/constants + IO rate control APIs.
  - `windows` for standard job info classes/flags.
- **Integration role**: Policy/configuration layer translating runtime constraints into Win32 job-object controls.
- **Risks**:
  - `setCPURateControlInfo` uses `unsafe.Sizeof(cpuInfo)` where `cpuInfo` is a pointer; likely passes pointer size instead of struct size.
  - `SetIOLimit` calls `getIOLimit`, which errors if IO rate control isn’t already enabled; this can block first-time enable flow.
  - `set*` helpers take read lock (`RLock`) while mutating kernel state; safe for handle liveness but not a full semantic write lock.
- **Study notes**:
  - CPU limit semantics differ by mode: hard-cap percent*100 vs weight bucket.
  - Verify expected Windows API ownership/lifetime behavior for `QueryIoRateControlInformationJobObject` result buffers.

