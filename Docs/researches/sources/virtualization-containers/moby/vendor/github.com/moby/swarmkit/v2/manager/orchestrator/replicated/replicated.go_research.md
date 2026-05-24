# Research: sources/virtualization-containers/moby/vendor/github.com/moby/swarmkit/v2/manager/orchestrator/replicated/replicated.go

Source group: `group-033814-a40be337984f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `replicated.go`
- **Purpose**: Defines the replicated-service orchestrator core state and lifecycle (`NewReplicatedOrchestrator`, `Run`, `Stop`, `tick`), wiring task-level restart handling with service-level reconciliation.
- **Important symbols/config**:
  - `Orchestrator` fields: in-memory store, reconcile/restart work queues (`reconcileServices`, `restartTasks`), lifecycle channels (`stopChan`, `doneChan`), supervisors (`updater`, `restarts`), and cached `cluster`.
  - `Run(ctx)`: initializes tasks/services/cluster from a consistent read transaction, then enters watch-loop over store events.
  - `tick(ctx)`: intentionally orders `tickTasks()` before `tickServices()` to apply task-level corrections before service scaling/update decisions.
- **Dependencies**:
  - `store.MemoryStore` + watch queue/event stream.
  - `update.Supervisor` and `restart.Supervisor` (constructed together; updater depends on restart supervisor).
  - Swarmkit API/state event types (`EventCommit`, `EventUpdateCluster`).
- **Integration role**: Acts as the event-driven coordinator that receives cluster/service/task mutations and dispatches to `tasks.go` and `services.go` logic.
- **Risks / edge behavior**:
  - Single-threaded event loop mutates maps without locks; safe only if `Run` is sole mutator goroutine.
  - `Stop()` closes `stopChan`; calling `Stop` twice would panic (channel close).
  - On `api.EventUpdateCluster`, only local cached pointer is replaced; correctness depends on later operations consuming this updated snapshot.
- **Study notes**:
  - Initialization order matters: `initTasks` may enqueue restarts before first `tick`.
  - Reconciliation actually executes on `state.EventCommit`, not every incoming event, batching changes per commit boundary.

### `services.go`
- **Purpose**: Implements service-level replicated reconciliation: keep actual slot/task population aligned with `Replicated.Replicas`, while coordinating updates and cleanup.
- **Important symbols/config**:
  - `initCluster`, `initServices`: seed in-memory state (`cluster`, `reconcileServices`).
  - `handleServiceEvent`: enqueue reconcile on create/update; on delete, mark tasks `REMOVE` and clear restart history.
  - `reconcile(ctx, service)`: main scale/update decision tree for `specifiedSlots` vs current updatable slots.
  - Scale-down policy uses two-stage sorting:
    - `slotsByRunningState` (prefer removing non-running first),
    - `slotsByIndex` (prefer removing from nodes with more copies for balance).
  - Task mutation helpers: `addTasks`, `setTasksDesiredState`, `deleteTasksMap`, `deleteTask`.
- **Dependencies**:
  - `orchestrator` helpers (`IsReplicatedService`, `SetServiceTasksRemove`, `NewTask`, `Slot`).
  - `restart.Supervisor` via `updatableAndDeadSlots` results and `ClearServiceHistory`.
  - Batched writes through `store.Batch` and per-op tx updates.
- **Integration role**: Converts service spec intent into concrete task-store operations; delegates rolling/spec updates to `updater.Update(...)`.
- **Risks / edge behavior**:
  - Type assertion `service.Spec.GetMode().(*api.ServiceSpec_Replicated)` assumes replicated mode is guaranteed by caller path; misuse would panic.
  - `setTasksDesiredState` mutates task object captured from slot slices; depends on store update semantics and task object freshness.
  - Scale-down slice boundary `sortedSlots[:specifiedSlots]` relies on prior branch ensuring `specifiedSlots < numSlots`.
  - Comment typo (“provices”, “specificed”, “shouln't”) is harmless but signals doc quality issues.
- **Study notes**:
  - Dead-slot cleanup is opportunistic in all branches (`deleteTasksMap`), preventing stale non-updatable tasks from lingering.
  - Even when replica count is unchanged, updater still runs to enforce spec updates across tasks.

### `slot.go`
- **Purpose**: Provides slot classification/sorting utilities and slot extraction logic used by reconciliation.
- **Important symbols/config**:
  - `slotsByRunningState`: ordering function preferring slots with running tasks; tie-break by lower slot number.
  - `slotWithIndex` / `slotsByIndex`: sorts by per-node replica index to preserve better spread during scale-down.
  - `updatableAndDeadSlots(...)`: partitions service tasks into:
    - updatable slots (restart supervisor says tasks can be updated/restarted),
    - dead slots (no updatable tasks left).
  - `SlotTuple`: stable `(ServiceID, Slot)` identity for replicated tasks.
- **Dependencies**:
  - `restart.Supervisor.UpdatableTasksInSlot`.
  - Store query by service ID.
  - `orchestrator.Slot` and `SlotTuple` types.
- **Integration role**: Supplies the data model and ordering semantics driving `services.go` reconciliation choices.
- **Risks / edge behavior**:
  - `Less` in `slotsByRunningState` accesses `is[i][0]`; correctness assumes each slot is non-empty.
  - `slotsByIndex` treats `index < 0` (unknown/unassigned node cases) as lowest priority for retention logic.
- **Study notes**:
  - Tie-break favoring low slot numbers is explicitly intended to reduce disruption for stateful services where “master-like” tasks may be in low slots.

### `tasks.go`
- **Purpose**: Implements task/node event reactions: detect failed/invalid placements and queue restarts for replicated services.
- **Important symbols/config**:
  - `initTasks`: boot-time validation via `taskinit.CheckTasks(...)` with orchestrator callbacks.
  - `handleTaskEvent`: reacts to node/task create/update/delete; schedules restarts or service reconcile as needed.
  - `tickTasks`: drains `restartTasks` queue in a store batch and invokes `restarts.Restart(...)`.
  - `restartTasksByNodeID`, `handleNodeChange`: bulk restart scheduling when nodes disappear/become invalid.
  - `handleTaskChange` and `FixTask`: same core criteria (desired state still active + terminal task state or invalid node).
- **Dependencies**:
  - `taskinit` framework for startup consistency checks.
  - `orchestrator.InvalidNode`, `IsReplicatedService`.
  - `restart.Supervisor` for restart execution/cancellation.
- **Integration role**: Feeds task-level remediation into the orchestrator tick pipeline; complements service-level scaling logic.
- **Risks / edge behavior**:
  - Restart queue is a map keyed by task ID; deduplicates naturally but drops ordering.
  - `EventDeleteTask` triggers service reconcile only when deleted task had active desired state; avoids unnecessary churn but depends on event correctness.
  - `FixTask` ignores batch update errors from its internal `batch.Update` call (return value not checked by caller here).
- **Study notes**:
  - Clear separation: task path decides *which tasks need restart*; service path decides *how many slots/tasks should exist*.
  - Restart execution is guarded by re-reading current task/service from store, reducing stale-decision risk from earlier events.

