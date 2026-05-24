# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/global/reconciler.go

Source group: `group-033812-903e37bdc2e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/jobs/global/reconciler.go`

### Purpose
Implements reconciliation for **global job services** in SwarmKit: ensure one task per eligible node for the current job iteration, restart failed tasks, retire old-iteration tasks, and shut down tasks on invalid nodes. It also provides task-init hooks (`IsRelatedService`, `FixTask`, `SlotTuple`).

### Important symbols / configuration
- `type restartSupervisor`: narrowed interface (`Restart(...)`) to decouple from full restart supervisor and simplify tests.
- `type Reconciler`: holds `store *store.MemoryStore` and `restart restartSupervisor`.
- `NewReconciler(...)`: dependency injection point.
- `ReconcileService(id string) error`:
  - Reads `service`, `tasks`, `nodes`, optional single `cluster`.
  - Parses placement constraints from `service.Spec.Task.Placement.Constraints`.
  - Builds:
    - `candidateNodes`: nodes matching constraints + active + ready + not invalid.
    - `invalidNodes`: constraint-matching but orchestrator-invalid nodes.
    - `nodeToTask`: current-iteration tasks desired `<= Completed`.
    - `restartTasks`: failed tasks (`Status.State > Completed`) in current iteration.
    - `removeTasks`: tasks from older job iterations.
  - Batch mutations:
    - create missing tasks for candidate nodes (`DesiredState=Completed`, set `JobIteration`).
    - restart failed tasks via `restart.Restart(context.Background(), ...)`.
    - mark old iteration tasks `DesiredState=Remove`.
    - mark tasks on invalid nodes `DesiredState=Shutdown` (with an additional state check).
- `FixTask(...)`: on init pass, shuts down tasks whose node became invalid.
- `SlotTuple(...)`: `(ServiceID, NodeID)` identity tuple for task-init dedupe/indexing.

### Dependencies
- `api` types/states (`Service`, `Task`, `Cluster`, task/node enums).
- `store` transactional read/write API (`View`, `Batch`, `Find*`, `Get*`, `CreateTask`, `UpdateTask`).
- `constraint` parser + matcher.
- `orchestrator` helpers (`NewTask`, `InvalidNode`, `IsGlobalJob`, `SlotTuple`).

### Integration role
This reconciler is the **global-job control loop unit** used by higher-level orchestrator/task-init flows. It relies on cluster/node/service/task state in `MemoryStore` and delegates restart policy details to `restartSupervisor`.

### Risks / edge cases
- Panics on multiple cluster objects (`len(clusters) > 1`): strict invariant, crash-on-corruption behavior.
- Uses `context.Background()` for restarts (TODO noted): no cancellation propagation.
- Constraint parse errors are ignored by assumption of prior validation; bad persisted data could bypass that assumption.
- `invalidNodes` only collects nodes that also satisfy constraints; non-matching nodes are left to other enforcers (intentional but cross-component coupling).
- Invalid-node shutdown condition uses `if t.DesiredState > Completed || t.Status.State <= Running`; comment suggests a narrower condition (“still desired running and still running”), so logic/comment mismatch is worth verifying.

### Study notes
- Core algorithm is linear-pass + map indexing (`nodeToTask`) to avoid quadratic node/task matching.
- Job-iteration handling is central: current iteration preserved/restarted, old iterations explicitly drained.
- `FixTask` is intentionally minimal; full convergence is deferred to subsequent service-level reconciliation.

