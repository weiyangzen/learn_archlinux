# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/replicated/reconciler.go

Source group: `group-033813-ea215c890ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/replicated/reconciler.go`

### Purpose
Implements reconciliation for **replicated jobs** in SwarmKit: for one service ID, it decides whether to create new job tasks, restart failed/terminal tasks, and mark stale-iteration tasks for removal. It is synchronous/blocking to keep behavior testable.

### Important Symbols and Configuration
- `type restartSupervisor interface`  
  Narrowed dependency (`Restart(...)`) for cleaner unit fakes.
- `type Reconciler struct { store *store.MemoryStore; restart restartSupervisor }`
- `NewReconciler(...)`
- `ReconcileService(id string) error` (core logic)
- `IsRelatedService(*api.Service) bool`  
  Delegates to `orchestrator.IsReplicatedJob`.
- `FixTask(...)`  
  No-op for replicated jobs (full-service reconciliation handles recovery).
- `SlotTuple(*api.Task)`  
  Returns `{ServiceID, Slot}` for task-init indexing.

Key job knobs pulled from service spec:
- `service.Spec.GetReplicatedJob().MaxConcurrent`
- `service.Spec.GetReplicatedJob().TotalCompletions`
- `service.JobStatus.JobIteration.Index` (current iteration filter)

### Dependencies
- SwarmKit API types: `api.Service`, `api.Task`, `api.Cluster`, task/job state enums.
- Store layer: `store.MemoryStore`, `View`, `Batch`, `CreateTask`, `UpdateTask`, `FindTasks`, `FindClusters`.
- Orchestrator helpers: `orchestrator.NewTask`, `orchestrator.IsReplicatedJob`, `orchestrator.SlotTuple`.
- Restart path: injected `restartSupervisor.Restart`.

### Integration Role
This reconciler sits in the manager orchestrator flow for replicated jobs and also satisfies task-init handler contracts. It coordinates three outcomes in one pass:
1. Create new tasks up to concurrency and completion limits.
2. Restart tasks in terminal failure-ish states (via restart supervisor).
3. Mark prior-iteration tasks as `DesiredState=Remove`.

### Risks / Edge Cases
- Unsigned arithmetic (`uint64`) for task math can underflow; code has a guard, but not all pathological count combinations are guaranteed caught before computing creation count.
- `viewErr` is reassigned; an earlier `FindTasks` error could be overwritten by `FindClusters`.
- Panic if more than one cluster object exists (`panic(...)`), which is intentionally fail-fast but process-fatal.
- `context.Background()` is used for restart calls (`TODO` notes missing propagated context/cancellation).
- If cluster is missing (`nil`), downstream behavior depends on `NewTask`/`Restart` tolerance.

### Study Notes
- Iteration-aware reconciliation is central: only tasks with matching `JobIteration.Index` count toward progress.
- Slot uniqueness is explicitly enforced via a `slots` map; each completion target corresponds to a unique slot.
- “Running” count includes non-completed tasks whose desired state is not beyond `Completed`, plus terminal tasks queued for restart. This avoids over-creating while restart is pending.

