# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/update/updater.go

Source group: `group-033818-b8401c6035e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/update/updater.go`

### Purpose
Implements Swarm service rolling update/rollback orchestration at task-slot level.  
It manages lifecycle of in-flight updates, applies update policy (`parallelism`, `delay`, monitoring/failure actions), and writes `Service.UpdateStatus` transitions (`UPDATING`, `PAUSED`, `ROLLBACK_*`, `COMPLETED`).

### Important Symbols and Configuration
- `Supervisor`
  - Tracks one active `Updater` per service in `updates map[string]*Updater`.
  - `Update(...)` cancels prior updater for same service unless target spec is identical (`reflect.DeepEqual`).
  - `CancelAll()` stops all running updates.
- `Updater`
  - Core fields: `store`, `watchQueue`, `restarts`, `cluster`, `newService`, `updatedTasks`, `stopChan`, `doneChan`.
  - `Run(...)`:
    - Skips paused services.
    - Filters to dirty slots (`isSlotDirty` / `isTaskDirty`).
    - Starts update status (`startUpdate`) if needed.
    - Chooses `UpdateConfig` vs `Rollback` config based on `UpdateStatus.State`.
    - Spawns `parallelism` workers; `0` means unlimited (converted to `len(dirtySlots)`).
    - Watches failures via `state.Watch` and enforces `FailureAction` (`CONTINUE`, `PAUSE`, `ROLLBACK`) with `MaxFailureRatio` and monitor window.
    - Completes via `completeUpdate` if not stopped.
- Task transition helpers
  - `worker(...)`: per-slot reconciliation.
  - `updateTask(...)`: create replacement task, start ordering (`START_FIRST` vs default stop-first), wait for task state >= `RUNNING`.
  - `useExistingTask(...)`: reuse already clean task and remove extras.
  - `removeOldTasks(...)`: sets old tasks `DesiredState=SHUTDOWN` in batch tx.
- Service status helpers
  - `startUpdate`, `pauseUpdate`, `rollbackUpdate`, `completeUpdate`.

### Dependencies
- State/store/watch:
  - `store.MemoryStore`, `store.Batch`, `store.Update/View`, `state.Watch`, `watch.Queue`.
- Orchestrator logic:
  - `orchestrator.Slot`, `orchestrator.NewTask`, `orchestrator.IsTaskDirty`, `orchestrator.IsGlobalService`.
- Restart sequencing:
  - `restart.Supervisor.DelayStart(...)` coordinates safe replacement start timing.
- API/defaults:
  - `api.UpdateConfig`, `api.UpdateStatus`, `defaults.Service.Update/Rollback`, protobuf duration/timestamp helpers.
- Logging/events:
  - `log.G(ctx)`, `go-events`.

### Integration Role
This is the manager-side control loop that turns service spec changes into concrete task replacement behavior. It sits between service state (`store`), task restart gating (`restart.Supervisor`), and watch-driven failure detection, ensuring update policy is enforced consistently for replicated/global services.

### Risks and Edge Cases
- `Cancel()` closes `stopChan`; calling `Cancel` twice on same updater would panic (guarded indirectly by supervisor usage).
- `updateTask` has no timeout while waiting task progression; stalled tasks can block worker until cancellation.
- Failure ratio denominator is `len(dirtySlots)`, so sensitivity depends on slot set at start (not dynamic).
- `removeOldTasks` may partially succeed; returns last successful removed task and last error semantics can hide earlier failures.
- `reflect.DeepEqual` on full `service.Spec` may treat semantically equivalent specs as different if representation differs.
- Race-sensitive behavior is mostly mitigated with store transactions and watch-before-create pattern, but update/rollback interactions still depend on external state churn timing.

### Study Notes
- Read this together with orchestrator/restart and service reconciler to understand full ordering guarantees.
- Key policy knobs to trace end-to-end: `Parallelism`, `Delay`, `Monitor`, `MaxFailureRatio`, `FailureAction`, `UpdateOrder`.
- Status transitions are persisted in service object; rollback mutates `Spec` from `PreviousSpec` and clears previous pointers immediately.

