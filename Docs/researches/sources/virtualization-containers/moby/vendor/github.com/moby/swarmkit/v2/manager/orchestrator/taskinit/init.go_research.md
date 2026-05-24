# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/taskinit/init.go

Source group: `group-033816-7b4d3aa65238`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/taskinit/init.go`

**Purpose**
- Startup reconciliation pass for SwarmKit task state before orchestrators resume.
- Repairs inconsistent task records left by a prior leader and rebuilds restart history context used by restart supervision logic.

**Important symbols and configuration**
- `InitHandler` interface:
  - `IsRelatedService(*api.Service) bool`: scope filter for service types this init pass should touch.
  - `FixTask(...)`: per-task repair hook (agent/orchestrator state cleanup).
  - `SlotTuple(*api.Task) orchestrator.SlotTuple`: grouping key for per-instance restart-history reconstruction.
- `CheckTasks(...) error`:
  - Main reconciliation routine.
  - Deletes tasks whose `ServiceID` points to missing services.
  - Calls `FixTask` for relevant tasks.
  - Re-triggers startup for tasks stuck in `DesiredState == READY` and not terminal.
  - Applies restart delay from `t.Spec.Restart.Delay` or falls back to `defaults.Service.Task.Restart.Delay`.
  - Uses `startSupervisor.DelayStart(...)` or `StartNow(...)`.
  - Reconstructs restart history by grouping tasks by slot tuple, filtering to latest `SpecVersion`, sorting by creation time, and recording all but first as restarts.
- `tasksByCreationTimestamp`:
  - Sort helper on `Meta.CreatedAt` (`Seconds`, then `Nanos`), with nil timestamp handling.

**Dependencies**
- Store/state: `store.MemoryStore`, `store.Batch`, `store.FindTasks`, `store.GetService`, `store.DeleteTask`, `store.GetTask`.
- Swarm API/defaults: `api.Task`, task states, restart config defaults.
- Restart subsystem: `restart.SupervisorInterface` (`DelayStart`, `StartNow`, `RecordRestartHistory`).
- Protobuf time/duration conversion: `gogotypes.DurationFromProto`, `TimestampFromProto`.
- Logging: `log.G(ctx)`.

**Integration role**
- Runs at manager/orchestrator startup as a correctness gate.
- Bridges persisted store state with active restart supervisor scheduling.
- Ensures delayed-ready tasks are not stranded if event-driven transitions were missed.
- Rehydrates restart history so restart policies behave consistently after leadership changes.

**Risks and edge cases**
- Uses `readTx` while mutating via batch updates; comments already note service lookup approach as questionable (`TODO`), indicating potential transactional consistency concerns.
- Timestamp conversion failures degrade to log+fallback behavior; malformed protobuf timestamps can skip intended delay semantics.
- Restart delay calculation uses `time.Until(restartTime)` and clamps if smaller than configured delay; wall-clock skew/time jumps may affect behavior.
- `DelayStart` update path silently ignores race where task state changes between reads (intentional defensive check, but can mask missed starts).
- Sorting treats nil `CreatedAt` as earliest, which can affect restart-history ordering if metadata is incomplete.

**Study notes**
- Read this alongside restart supervisor implementation to confirm semantics of `DelayStart(..., true)` and `RecordRestartHistory`.
- Verify how `FixTask` is implemented by different orchestrators (`replicated`, `global`, jobs) to understand what inconsistencies are repaired here.
- Follow task state machine around `READY` and terminal states to validate the `t.Status.State > COMPLETED` guard.
- `TODO` markers suggest technical debt hotspots worth tracking in leader failover correctness reviews.

