# Research: sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/task/service.go

Source group: `group-028317-ba43d4db40c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/cmd/containerd-shim-runc-v2/task/service.go`

### Purpose
Implements the Linux `taskAPI.TTRPCTaskService` for `containerd-shim-runc-v2`, acting as the shim-side control plane for container lifecycle and exec lifecycle operations (create/start/exec/kill/wait/stats/delete/etc.), plus event publication and OOM/exit handling.

### Important Symbols / Configuration
- `NewTaskService(...)`:
  - Initializes OOM watchers (`oom/v1` for cgroup v1, `internal/oom` for v2), reaper subscription, event queue, internal maps, platform, and background goroutines (`processExits`, `forward`).
  - Registers shutdown callback to remove shim socket if address file exists.
- `service` struct key state:
  - `containers map[string]*runc.Container`: active containers by ID.
  - `events chan any`: buffered async event pipeline.
  - `running map[int][]containerProcess`: PID to tracked started processes.
  - `runningExecs map[*runc.Container]int`: per-container running exec count.
  - `containerInitExit map[*runc.Container]runc.Exit`: stash init exit to enforce ordering.
  - `exitSubscribers`: temporary per-start subscribers for early-exit races.
  - Locks split by concern:
    - `mu`: container map access.
    - `lifecycleMu`: process/exit/running-exec lifecycle invariants.
- `preStart(...)`:
  - Core race-mitigation helper for “process exits before start handling is fully registered”.
  - Returns `handleStarted` + mandatory `cleanup` closure (comment explicitly warns of severe leaks if omitted).
- `processExits()`:
  - Consumes reaper exit stream and routes exits to tracked process/init handling.
  - Updates `containerInitExit` for init PIDs.
- `handleInitExit(...)`:
  - Enforces invariant: container init exit event should be published last for that container.
  - Optionally kills remaining processes (`ShouldKillAllOnExit`) and waits for exec count to drop to zero.
- `handleProcessExit(...)`:
  - Marks process exited, emits `TaskExit`, decrements exec counters, stops cgroup v2 OOM watcher for init exit.
- `forward(...)`:
  - Drains internal event channel to publisher; on shutdown, flushes remaining queued events before return.
- Build/runtime constraints:
  - `//go:build linux`.
  - Cgroup mode branches (`cgroups.Unified` vs v1) and userns-specific logging behavior while toggling v2 controllers.

### Dependencies
- Runtime/process plumbing:
  - `cmd/containerd-shim-runc-v2/runc`, `.../process`, `go-runc`, `pkg/sys/reaper`.
- APIs/events/types:
  - `api/runtime/task/v3`, `api/events`, `core/runtime` topics, protobuf/typeurl encoding.
- Resource monitoring:
  - `cgroups/v3` with `cgroup1` and `cgroup2`, OOM watcher packages (`pkg/oom/v1`, `internal/oom`).
- Shim infra:
  - `pkg/shim`, `pkg/shutdown`, `ttrpc`, `errdefs`/`errgrpc`, namespace handling.

### Integration Role
- This is the shim’s concrete task RPC endpoint used by containerd for OCI runtime interactions.
- Bridges task API calls to `runc.Container` methods and translates runtime state into containerd events (`TaskCreate`, `TaskStart`, `TaskExecStarted`, `TaskExit`, `TaskDelete`, `TaskOOM`, etc.).
- Integrates with reaper and OOM subsystems to maintain accurate lifecycle/event sequencing beyond direct RPC request boundaries.

### Risks / Edge Cases
- PID reuse race is acknowledged in code comments; without pidfd support, exit attribution can be ambiguous in rare timing windows.
- Correctness depends heavily on lock discipline and always invoking `cleanup` from `preStart`.
- Event ordering guarantees are nuanced:
  - Init exit publication intentionally delayed until exec exits are handled.
  - Async event queue can fill (buffer 128); `send` then blocks unless shutdown path is active.
- `runningExecs` consistency is manually maintained across success/failure paths; regressions here could deadlock init-exit wait logic.
- OOM watcher setup is best-effort with logging on failures, so OOM event visibility may degrade under some cgroup/userns conditions.

### Study Notes
- Read this file together with `runc.Container` and `process.Init` implementations to confirm lifecycle assumptions (`Start`, `Delete`, `SetExited`, `KillAll`, `ExecdProcesses`).
- Pay special attention to interactions among:
  - `Start` + `preStart` + `processExits`.
  - `handleInitExit` + `runningExecs` + `execCountSubscribers`.
- For research continuity, track where `runtime.GetTopic(e)` maps each event type and how containerd consumes ordering guarantees downstream.

