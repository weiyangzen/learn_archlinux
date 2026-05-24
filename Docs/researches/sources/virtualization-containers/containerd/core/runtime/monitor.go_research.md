# Research: sources/virtualization-containers/containerd/core/runtime/monitor.go

Source group: `group-028404-c23ea9850522`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/runtime/events.go`

- **Purpose**: Defines canonical task event topic strings and maps concrete event message types to those topics.
- **Important symbols/configuration**:
  - Topic constants like `TaskCreateEventTopic`, `TaskExitEventTopic`, `TaskCheckpointedEventTopic`.
  - `GetTopic(e any) string`: type-switch on `*events.Task*` protobuf event structs.
  - Fallback `TaskUnknownTopic = "/tasks/?"`.
- **Dependencies**:
  - `github.com/containerd/containerd/api/events` for event struct types.
  - `github.com/containerd/log` for warning on unknown event type.
- **Integration role**: Centralizes event-topic routing so publishers/consumers can rely on stable topic naming for task lifecycle events.
- **Risks**:
  - New event types not added to switch silently degrade to unknown topic (warning only).
  - Uses runtime type matching; wrong wrapper type means missed mapping.
- **Study notes**:
  - Track this file when upgrading event schemas.
  - Good place to audit event taxonomy completeness.

---

## `sources/virtualization-containers/containerd/core/runtime/monitor.go`

- **Purpose**: Defines monitoring interface for tasks and provides composition helpers (`noop` and `multi` monitors).
- **Important symbols/configuration**:
  - `TaskMonitor` interface: `Monitor(task, labels)` and `Stop(task)`.
  - `NewMultiTaskMonitor(...)`: fan-out to multiple monitors.
  - `NewNoopMonitor()`: no-op implementation.
  - `multiTaskMonitor` fails fast on first monitor error.
- **Dependencies**: Internal `Task` interface from same package; no external imports.
- **Integration role**: Pluggable metrics/observability hook point around task lifecycle.
- **Risks**:
  - In `multiTaskMonitor`, partial success is possible (some monitors already called before error).
  - No rollback semantics for failed fan-out.
- **Study notes**:
  - Check call sites for required error handling strategy (best-effort vs strict).
  - Labels are optional; monitoring backends must handle `nil`.

---

## `sources/virtualization-containers/containerd/core/runtime/nsmap.go`

- **Purpose**: Generic namespace-scoped in-memory registry (`NSMap[T]`) for objects with `ID() string`.
- **Important symbols/configuration**:
  - `type object interface { ID() string }`.
  - `NSMap[T object]` stores `map[namespace]map[id]T` with `sync.RWMutex`.
  - Core ops: `Get`, `GetAll(noNS bool)`, `Add`, `AddWithNamespace`, `Delete`, `IsEmpty`.
  - Namespace extracted via `namespaces.NamespaceRequired(ctx)`.
- **Dependencies**:
  - `context`, `sync`, `fmt`.
  - `github.com/containerd/containerd/v2/pkg/namespaces`.
  - `github.com/containerd/errdefs` (`ErrNotFound`, `ErrAlreadyExists`).
- **Integration role**: Shared utility for task/process managers that must isolate runtime objects by containerd namespace.
- **Risks**:
  - `Delete` is silent on missing namespace/context errors (can mask logic bugs).
  - Empty namespace maps are retained after deletions (minor memory growth).
  - `GetAll(noNS=true)` bypasses namespace boundaries; callers must guard usage.
- **Study notes**:
  - Behavior is concurrency-safe via RWMutex.
  - Error semantics are containerd-standard (`errdefs`) for API consistency.

---

## `sources/virtualization-containers/containerd/core/runtime/runtime.go`

- **Purpose**: Defines platform runtime abstraction and core task creation/deletion payloads.
- **Important symbols/configuration**:
  - `IO` (stdin/stdout/stderr paths + `Terminal`).
  - `CreateOpts` includes OCI spec (`typeurl.Any`), `Rootfs` mounts, checkpoint/restore flags, runtime/task options, runtime name, sandbox/task API metadata.
  - `Exit` (`Pid`, `Status`, `Timestamp`).
  - `PlatformRuntime` interface: `ID`, `Create`, `Get`, `Tasks(all)`, `Delete`.
- **Dependencies**:
  - `context`, `time`.
  - `github.com/containerd/containerd/v2/core/mount`.
  - `github.com/containerd/typeurl/v2`.
- **Integration role**: Top-level contract between containerd core and runtime backend implementations.
- **Risks**:
  - Many optional fields in `CreateOpts` increase validation burden for implementations.
  - `Runtime` allows absolute binary paths; requires strict trust/validation at higher layers.
- **Study notes**:
  - `CreateOpts` is a key cross-boundary data model; changes have broad compatibility impact.

---

## `sources/virtualization-containers/containerd/core/runtime/task.go`

- **Purpose**: Defines task/process lifecycle contracts and shared runtime state models.
- **Important symbols/configuration**:
  - `Process` interface: state, signal, IO control, start, wait.
  - `ExecProcess` extends `Process` with `Delete`.
  - `Task` extends `Process` with container-level operations (`PID`, `Pause/Resume`, `Exec`, `Pids`, `Checkpoint`, `Update`, `Process`, `Stats`).
  - `Status` enum: `Created`, `Running`, `Stopped`, `Deleted`, `Paused`, `Pausing`.
  - Data structs: `TaskInfo`, `ExecOpts`, `ConsoleSize`, `State`, `ProcessInfo`.
- **Dependencies**:
  - `context`, `time`.
  - `github.com/containerd/containerd/v2/pkg/protobuf/types` (`types.Any`).
- **Integration role**: Primary runtime-facing interface layer consumed by task managers, APIs, and monitoring/event systems.
- **Risks**:
  - Status transitions are implied by interface, not enforced; implementers can diverge.
  - `ProcessInfo.Info any` is platform-flexible but weakly typed for consumers.
  - `Checkpoint`/`Update` payloads use opaque protobuf `Any`, so schema compatibility must be handled externally.
- **Study notes**:
  - Distinction between task process deletion and exec process deletion is deliberate lifecycle control.
  - `State` comments encode validity rules (e.g., exit fields valid only when stopped).

---

## `sources/virtualization-containers/containerd/core/runtime/typeurl.go`

- **Purpose**: Registers TypeURL mappings for common OCI/runtime-spec types at package init.
- **Important symbols/configuration**:
  - `init()` with prefix `types.containerd.io`.
  - Uses OCI major version (`specs.VersionMajor`) as part of registration path.
  - Registers:
    - `specs.Spec`
    - `specs.Process`
    - `specs.LinuxResources`
    - `specs.WindowsResources`
    - `features.Features`
- **Dependencies**:
  - `strconv`.
  - `github.com/containerd/typeurl/v2`.
  - `github.com/opencontainers/runtime-spec/specs-go`.
  - `github.com/opencontainers/runtime-spec/specs-go/features`.
- **Integration role**: Enables consistent marshaling/unmarshaling of runtime-spec objects through containerd’s typeurl-based `Any` handling.
- **Risks**:
  - Init-time global registration can conflict if duplicate/different registrations occur elsewhere.
  - Versioning keyed by OCI major only; minor-version semantic differences may still matter.
- **Study notes**:
  - This file underpins `CreateOpts.Spec`/runtime options serialization paths.
  - Check this when adding new external types passed through `typeurl.Any`.

