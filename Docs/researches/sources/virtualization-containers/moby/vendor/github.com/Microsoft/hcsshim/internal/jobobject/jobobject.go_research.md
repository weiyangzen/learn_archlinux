# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/jobobject/jobobject.go

Source group: `group-032913-08271510f12e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/jobobject/doc.go`
- **Purpose**: Package-level doc stating this package is a higher-level wrapper over Windows Job Object APIs, filling gaps not covered by `golang.org/x/sys/windows` via internal `winapi`.
- **Important symbols/config**: No code symbols; references Win32 Job Objects and split of responsibilities (`x/sys/windows` vs `internal/winapi`).
- **Dependencies**: Conceptual dependency on Microsoft Job Object API docs and `winapi` shims.
- **Integration role**: Orientation point for maintainers of `hcsshim` internals; explains why this package exists in vendor tree.
- **Risks**: Documentation link uses legacy docs host (`docs.microsoft.com`); may drift but low runtime impact.
- **Study notes**: Read this first, then map each method to either native `windows.*` calls or custom `winapi.*` wrappers.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/jobobject/iocp.go`
- **Purpose**: Centralized IOCP notification plumbing for all tracked job objects; translates raw job notifications into typed messages.
- **Important symbols/config**:
  - Globals: `ioInitOnce`, `initIOErr`, `ioCompletionPort`, `jobMap`.
  - Message types: `MsgAllProcessesExited`, `MsgUnimplemented`.
  - Functions: `pollIOCP`, `parseMessage`, `attachIOCP`.
  - Key notification handled: `JOB_OBJECT_MSG_ACTIVE_PROCESS_ZERO`.
- **Dependencies**:
  - `golang.org/x/sys/windows` (`GetQueuedCompletionStatus`, `SetInformationJobObject`, handles).
  - Internal: `queue.MessageQueue`, `winapi` notification constants/structs, `log`.
- **Integration role**:
  - Used by `setupNotifications` in `jobobject.go`.
  - One process-wide IOCP serves many jobs; `jobMap` routes events by completion key (= job handle).
- **Risks**:
  - `pollIOCP` loop is effectively non-stoppable (`INFINITE` wait, no context cancellation check).
  - Unknown/unsupported message codes are logged and dropped; consumers only get subset semantics.
  - If queue/job map lifecycle races occur, events may be logged as “job not present” or “closed queue.”
- **Study notes**:
  - `overlapped` value is only passed to parser and currently unused for known messages.
  - Message surface is intentionally narrow; expand `parseMessage` for richer lifecycle telemetry.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/jobobject/jobobject.go`
- **Purpose**: Main high-level API for creating/opening/managing Windows job objects, plus silo promotion, stats queries, notifications, and process assignment.
- **Important symbols/config**:
  - Core type: `JobObject { handle, silo atomic.Bool, mq, handleLock }`.
  - Config: `Options` (`Name`, `Notifications`, `UseNTVariant`, `Silo`, `EnableIOTracking`).
  - Limits model: `JobLimits`, `CPURateControlType` (`WeightBased`, `RateBased`).
  - Errors: `ErrAlreadyClosed`, `ErrNotRegistered`, `ErrNotSilo`.
  - Constructors: `Create`, `Open`; notification bootstrap: `setupNotifications`.
  - Lifecycle ops: `Assign`, `Terminate`, `Close`, `PollNotification`.
  - Silo/file-bind ops: `PromoteToSilo`, `ApplyFileBinding`, `isJobSilo`.
  - Stats ops: `Pids`, `QueryMemoryStats`, `QueryProcessorStats`, `QueryStorageStats`, `QueryPrivateWorkingSet`.
- **Dependencies**:
  - Win32/NT APIs through `windows` and `internal/winapi`.
  - Internal `queue` and IOCP machinery (`iocp.go` globals/functions).
  - Filesystem calls (`os.MkdirAll`, `filepath.Dir`) for bind setup.
- **Integration role**:
  - This is the operational façade used by higher container/runtime layers to enforce process/resource boundaries on Windows.
  - Notification support integrates with global IOCP to observe job lifecycle events asynchronously.
- **Risks**:
  - Global IOCP handle is never explicitly closed; likely process-lifetime resource by design.
  - `Assign` opens process with `PROCESS_ALL_ACCESS`; can fail under tighter token/ACL conditions.
  - `QueryPrivateWorkingSet` is race-prone by nature (PID reuse/exits), partially mitigated by `IsProcessInJob`.
  - `ApplyFileBinding` requires silo state and host filesystem prep; path/permission errors surface directly.
- **Study notes**:
  - `UseNTVariant` toggles between NT native and Win32 job open/create paths.
  - `PromoteToSilo` requires zero running processes and kill-on-close setup path in `Create(Silo=true)`.

---

### `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/jobobject/limits.go`
- **Purpose**: Resource control API for job objects (memory, CPU rate/weight, affinity, I/O rate), plus low-level query/set helpers.
- **Important symbols/config**:
  - `SetResourceLimits` orchestrates memory/CPU/IO setters from `JobLimits`.
  - CPU bounds: `cpuLimitMin=1`, `cpuLimitMax=10000`, `cpuWeightMin=1`, `cpuWeightMax=9`.
  - Memory guard: `memoryLimitMax`.
  - Helpers: `get/setExtendedInformation`, `get/setCPURateControlInformation`, `get/setIORateControlInfo`, `getIOLimit`, `isFlagSet`.
- **Dependencies**:
  - `windows.SetInformationJobObject` and job info classes.
  - `winapi` structs/flags for CPU and IO control (`JOBOBJECT_*_INFORMATION`, `QueryIoRateControlInformationJobObject`, `SetIoRateControlInformationJobObject`).
- **Integration role**:
  - Companion layer to `jobobject.go` that applies policy/quotas after job creation/open.
  - Exposes both high-level (`SetResourceLimits`) and granular setters/getters.
- **Risks**:
  - `setCPURateControlInfo` uses `uint32(unsafe.Sizeof(cpuInfo))` (pointer size) instead of struct size; likely incorrect buffer length on 64-bit and may cause API failure/misbehavior.
  - `getIOLimit` may depend on caller/wrapper memory ownership semantics from `QueryIoRateControlInformationJobObject`; potential leak risk if required free is not handled by wrapper.
  - IO getters error when IO control not enabled; callers must sequence setup (`SetIOLimit`/tracking) correctly.
- **Study notes**:
  - CPU mode flags are mutually meaningful (`WEIGHT_BASED` vs `HARD_CAP`); getter validates mode-specific flag presence.
  - Locks are used to protect handle validity during API calls; policy state is persisted in kernel job object, not Go struct fields.

